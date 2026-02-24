from agents import function_tool
from pydantic import BaseModel
from typing import Optional
from enum import Enum
from loguru import logger
import openai, os

from database.queries import (
    search_knowledge_base_text, create_ticket_record,
    update_ticket_status, create_escalation, record_metric,
)


class Channel(str, Enum):
    EMAIL = "email"
    WHATSAPP = "whatsapp"
    WEB_FORM = "web_form"


class Priority(str, Enum):
    URGENT = "urgent"
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


class KnowledgeSearchInput(BaseModel):
    query: str
    max_results: int = 5
    category: Optional[str] = None


class TicketInput(BaseModel):
    customer_id: str
    conversation_id: str
    issue: str
    priority: Priority = Priority.MEDIUM
    category: Optional[str] = None
    channel: Channel
    subject: Optional[str] = None


class EscalationInput(BaseModel):
    ticket_id: str
    conversation_id: str
    customer_id: str
    reason: str
    urgency: Priority = Priority.MEDIUM
    notes: Optional[str] = None


class ResponseInput(BaseModel):
    ticket_id: str
    message: str
    channel: Channel
    customer_email: Optional[str] = None
    customer_phone: Optional[str] = None
    thread_id: Optional[str] = None


def format_search_results(results: list) -> str:
    if not results:
        return "No relevant documentation found for this query."
    formatted = []
    for i, r in enumerate(results, 1):
        formatted.append(f"[Result {i}] {r['title']}\nCategory: {r.get('category', 'general')}\n{r['content'][:600]}")
    return "\n\n---\n\n".join(formatted)


@function_tool
async def search_knowledge_base(input: KnowledgeSearchInput) -> str:
    """Search TechCorp product documentation. Use when customer asks about features, how-to, API, integrations."""
    try:
        results = await search_knowledge_base_text(input.query, input.max_results)
        await record_metric("knowledge_search", 1.0)
        return format_search_results(results) if results else "No relevant documentation found. Consider escalating to human support."
    except Exception as e:
        logger.error(f"Knowledge search failed: {e}")
        return "Knowledge base temporarily unavailable. Please escalate to a human agent."


@function_tool
async def create_ticket(input: TicketInput) -> str:
    """Create a support ticket. ALWAYS call this FIRST at start of every conversation."""
    try:
        ticket_id = await create_ticket_record(
            conversation_id=input.conversation_id, customer_id=input.customer_id,
            source_channel=input.channel.value, subject=input.subject or input.issue[:100],
            category=input.category, priority=input.priority.value
        )
        await record_metric("tickets_created", 1.0, channel=input.channel.value)
        return f"Ticket created successfully. Ticket ID: {ticket_id}"
    except Exception as e:
        logger.error(f"Ticket creation failed: {e}")
        return f"Ticket creation failed: {str(e)}. Continue helping the customer."


@function_tool
async def get_customer_history(customer_id: str) -> str:
    """Get customer interaction history across ALL channels. Call after create_ticket."""
    try:
        from database.queries import get_db_pool
        pool = await get_db_pool()
        async with pool.acquire() as conn:
            history = await conn.fetch("""
                SELECT c.initial_channel, c.started_at, c.sentiment_score,
                       m.content, m.role, m.channel AS message_channel, m.created_at
                FROM conversations c JOIN messages m ON m.conversation_id = c.id
                WHERE c.customer_id = $1 ORDER BY m.created_at DESC LIMIT 15
            """, customer_id)
        if not history:
            return "No previous interactions found. This appears to be a new customer."
        lines = [f"Previous interactions for customer {customer_id}:\n"]
        for row in history:
            lines.append(f"[{row['message_channel'].upper()}] [{row['created_at'].strftime('%Y-%m-%d')}] "
                         f"Role: {row['role']} | {row['content'][:200]}")
        return "\n\n".join(lines)
    except Exception as e:
        logger.error(f"Get customer history failed: {e}")
        return "Unable to retrieve customer history. Proceed as new interaction."


@function_tool
async def escalate_to_human(input: EscalationInput) -> str:
    """Escalate to human support. Use for pricing, legal, refunds, angry customers, or unknown answers."""
    try:
        await update_ticket_status(input.ticket_id, "escalated", f"Reason: {input.reason}. {input.notes or ''}")
        esc_id = await create_escalation(
            ticket_id=input.ticket_id, conversation_id=input.conversation_id,
            customer_id=input.customer_id, reason=input.reason,
            urgency=input.urgency.value, notes=input.notes
        )
        await record_metric("escalations", 1.0, dimensions={"reason": input.reason})
        return f"Escalation successful. Reference: {esc_id}. Reason: {input.reason}. Human agent will follow up."
    except Exception as e:
        logger.error(f"Escalation failed: {e}")
        return f"Escalation recorded for ticket {input.ticket_id}."


@function_tool
async def send_response(input: ResponseInput) -> str:
    """Send final response to customer via their channel. ALWAYS use this to deliver replies."""
    try:
        from agent.formatters import format_for_channel
        formatted = format_for_channel(input.message, input.channel.value, input.ticket_id)
        if os.getenv("ENVIRONMENT") == "development":
            logger.info(f"\n{'='*60}\nOUTBOUND [{input.channel.value.upper()}] Ticket:{input.ticket_id}\n{formatted}\n{'='*60}")
            await record_metric("responses_sent", 1.0, channel=input.channel.value)
            return f"Response sent via {input.channel.value} (dev mode). Ticket: {input.ticket_id}"
        if input.channel == Channel.EMAIL:
            from channels.gmail_handler import GmailHandler
            result = await GmailHandler().send_reply(input.customer_email, "Support Response", formatted, input.thread_id)
        elif input.channel == Channel.WHATSAPP:
            from channels.whatsapp_handler import WhatsAppHandler
            result = await WhatsAppHandler().send_message(input.customer_phone, formatted)
        else:
            result = {"delivery_status": "stored"}
        await record_metric("responses_sent", 1.0, channel=input.channel.value)
        return f"Response sent via {input.channel.value}. Status: {result.get('delivery_status')}. Ticket: {input.ticket_id}"
    except Exception as e:
        logger.error(f"send_response failed: {e}")
        return f"Response delivery attempted for ticket {input.ticket_id}."


ALL_TOOLS = [search_knowledge_base, create_ticket, get_customer_history, escalate_to_human, send_response]
