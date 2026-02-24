# =============================================================================
# channels/web_form_handler.py - Web Form Handler
# =============================================================================
import uuid
from datetime import datetime
from typing import Optional
from fastapi import APIRouter, BackgroundTasks
from pydantic import BaseModel, EmailStr, field_validator
from loguru import logger

router = APIRouter(prefix="/support", tags=["Support Form"])

class SupportFormSubmission(BaseModel):
    name: str
    email: EmailStr
    subject: str
    category: str
    message: str
    priority: Optional[str] = "medium"
    phone: Optional[str] = None

    @field_validator("name")
    @classmethod
    def name_ok(cls, v):
        if not v or len(v.strip()) < 2: raise ValueError("Name min 2 chars")
        return v.strip()

    @field_validator("subject")
    @classmethod
    def subject_ok(cls, v):
        if not v or len(v.strip()) < 5: raise ValueError("Subject min 5 chars")
        return v.strip()

    @field_validator("message")
    @classmethod
    def message_ok(cls, v):
        if not v or len(v.strip()) < 10: raise ValueError("Message min 10 chars")
        return v.strip()

    @field_validator("priority")
    @classmethod
    def priority_ok(cls, v):
        if v and v.lower() not in ["low","medium","high","urgent"]: return "medium"
        return v or "medium"

class SupportFormResponse(BaseModel):
    ticket_id: str
    message: str
    estimated_response_time: str
    status: str = "received"

async def process_ticket_background(ticket_id: str, message_data: dict):
    from channels.gmail_handler import GmailHandler
    gmail = GmailHandler()
    customer_email = message_data.get("customer_email")
    customer_name = message_data.get("customer_name", "Customer")
    category = message_data.get("category", "general")
    subject = message_data.get("subject", "Support Request")

    # Step 1: Send confirmation email immediately
    if customer_email:
        logger.info(f"Sending confirmation to {customer_email}")
        gmail.send_confirmation_email(
            to_email=customer_email,
            customer_name=customer_name,
            ticket_id=ticket_id,
            category=category,
            subject=subject,
        )

    # Step 2: Try Kafka, else run AI directly
    kafka_ok = False
    try:
        from kafka_client import FTEKafkaProducer, TOPICS
        producer = FTEKafkaProducer()
        await producer.start()
        await producer.publish(TOPICS["tickets_incoming"], message_data)
        await producer.stop()
        kafka_ok = True
        logger.info(f"Ticket {ticket_id[:8]} sent to Kafka")
    except Exception as e:
        logger.warning(f"Kafka unavailable: {e} — running AI directly")

    if not kafka_ok:
        try:
            from agent.customer_success_agent import run_agent
            result = await run_agent(
                customer_id=customer_email or ticket_id,
                conversation_id=ticket_id,
                channel="web_form",
                content=message_data["content"],
                subject=subject,
            )
            ai_response = result.get("output", "")
            if ai_response and customer_email:
                gmail.send_ai_response_email(
                    to_email=customer_email,
                    customer_name=customer_name,
                    ticket_id=ticket_id,
                    subject=subject,
                    ai_response=ai_response,
                    category=category,
                )
                logger.info(f"AI response sent to {customer_email}")
        except Exception as e:
            logger.error(f"AI processing failed: {e}")
            if customer_email:
                fallback = ("Thank you for your request. Our team will respond within 24 hours. "
                           "For urgent help: WhatsApp +1 (415) 555-0100")
                gmail.send_ai_response_email(
                    to_email=customer_email, customer_name=customer_name,
                    ticket_id=ticket_id, subject=subject,
                    ai_response=fallback, category=category,
                )

@router.post("/submit", response_model=SupportFormResponse, status_code=201)
async def submit_support_form(submission: SupportFormSubmission, background_tasks: BackgroundTasks):
    ticket_id = f"TC-{str(uuid.uuid4()).replace('-','')[:6].upper()}"
    message_data = {
        "channel": "web_form",
        "channel_message_id": ticket_id,
        "customer_email": str(submission.email),
        "customer_name": submission.name,
        "subject": submission.subject,
        "content": submission.message,
        "category": submission.category,
        "priority": submission.priority,
        "phone": submission.phone,
        "received_at": datetime.utcnow().isoformat(),
    }
    logger.info(f"New ticket: {ticket_id[:8].upper()} | {submission.category} | {submission.email}")
    background_tasks.add_task(process_ticket_background, ticket_id, message_data)
    times = {"urgent":"within 30 minutes","high":"within 1 hour","medium":"within 5 minutes","low":"within 5 minutes"}
    return SupportFormResponse(
        ticket_id=ticket_id,
        message=f"Thank you {submission.name}! Ticket #{ticket_id[:8].upper()} created. Check {submission.email} for confirmation.",
        estimated_response_time=times.get(submission.priority, "within 5 minutes"),
        status="received",
    )

@router.get("/ticket/{ticket_id}")
async def get_ticket_status(ticket_id: str):
    try:
        from database.queries import get_ticket_by_id
        ticket = await get_ticket_by_id(ticket_id)
        if ticket:
            return {"ticket_id": ticket_id, "status": ticket.get("status","processing")}
    except Exception:
        pass
    return {"ticket_id": ticket_id, "status": "processing", "message": "Your ticket is being processed."}

@router.get("/categories")
async def get_categories():
    return {"categories": [
        {"value":"general","label":"General Question","icon":"💬"},
        {"value":"technical","label":"Technical Support","icon":"🔧"},
        {"value":"billing","label":"Billing & Payments","icon":"💳"},
        {"value":"bug_report","label":"Report a Bug","icon":"🐛"},
        {"value":"feature","label":"Feature Request","icon":"✨"},
        {"value":"feedback","label":"Feedback","icon":"⭐"},
    ]}
