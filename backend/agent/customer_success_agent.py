# =============================================================================
# agent/customer_success_agent.py - AI Agent Runner
# =============================================================================
import os
from loguru import logger
from agent.prompts import CUSTOMER_SUCCESS_SYSTEM_PROMPT

async def run_agent(customer_id, conversation_id, channel, content, subject=None, conversation_history=None):
    openai_key = os.getenv("OPENAI_API_KEY", "")
    if not openai_key or "your" in openai_key:
        logger.warning("OpenAI key not set — using fallback")
        return _fallback(content)

    # Try OpenAI Agents SDK
    try:
        from agents import Agent, Runner
        agent = Agent(
            name="TechCorp Customer Success FTE",
            model=os.getenv("OPENAI_MODEL", "gpt-4o"),
            instructions=CUSTOMER_SUCCESS_SYSTEM_PROMPT,
        )
        ctx = (f"[Ticket: {conversation_id[:8].upper()} | Channel: {channel} | Subject: {subject or 'Support'}]\n\n{content}")
        messages = conversation_history or []
        messages.append({"role": "user", "content": ctx})
        result = await Runner.run(starting_agent=agent, input=messages)
        output = result.final_output if hasattr(result, "final_output") else str(result)
        logger.info(f"Agent OK for {conversation_id[:8]}")
        return {"output": output, "escalated": False, "success": True}
    except ImportError:
        logger.warning("Agents SDK not found — trying direct OpenAI")
    except Exception as e:
        logger.error(f"Agents SDK error: {e}")

    # Fallback: Direct OpenAI API
    try:
        from openai import AsyncOpenAI
        client = AsyncOpenAI(api_key=openai_key)
        response = await client.chat.completions.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o"),
            messages=[
                {"role": "system", "content": CUSTOMER_SUCCESS_SYSTEM_PROMPT},
                {"role": "user", "content": f"Ticket #{conversation_id[:8].upper()} | {channel}\n\nSubject: {subject}\n\n{content}"},
            ],
            max_tokens=600, temperature=0.7,
        )
        output = response.choices[0].message.content
        logger.info(f"Direct OpenAI OK for {conversation_id[:8]}")
        return {"output": output, "escalated": False, "success": True}
    except Exception as e:
        logger.error(f"OpenAI failed: {e}")
        return _fallback(content)

def _fallback(content):
    m = content.lower()
    if any(w in m for w in ["bill","payment","invoice","refund","charge"]):
        out = "Thank you for your billing inquiry. Our billing team will review your account within 24 hours. For urgent billing: WhatsApp +1 (415) 555-0100"
    elif any(w in m for w in ["error","bug","crash","not working","login","password"]):
        out = "Thank you for reporting this issue. Please try: 1) Clear browser cache 2) Try different browser 3) Check internet. If issue persists, our team will follow up shortly."
    elif any(w in m for w in ["feature","suggest","improve","add"]):
        out = "Thank you for your feature suggestion! Your idea has been forwarded to our product team for consideration."
    elif any(w in m for w in ["feedback","review","experience"]):
        out = "Thank you for sharing your feedback! Your experience helps us improve TechCorp every day."
    else:
        out = "Thank you for contacting TechCorp Support! Our team will respond shortly. For immediate help: WhatsApp +1 (415) 555-0100 | Email: support@techcorp.io"
    return {"output": out, "escalated": False, "success": True, "mode": "fallback"}
