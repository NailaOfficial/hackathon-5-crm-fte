import asyncio
from datetime import datetime
from loguru import logger
from kafka_client import FTEKafkaConsumer, FTEKafkaProducer, TOPICS
from agent.customer_success_agent import run_agent
from agent.formatters import estimate_sentiment
from database.queries import (
    find_customer_by_email, find_customer_by_phone, create_customer,
    get_active_conversation, create_conversation, store_message,
    get_conversation_messages, update_conversation_sentiment, record_metric,
)


class UnifiedMessageProcessor:
    def __init__(self):
        self.producer = FTEKafkaProducer()

    async def start(self):
        await self.producer.start()
        consumer = FTEKafkaConsumer(topics=[TOPICS["tickets_incoming"]], group_id="fte-message-processor")
        await consumer.start()
        logger.info("=" * 60)
        logger.info("Customer Success FTE - Message Processor Started")
        logger.info("=" * 60)
        await consumer.consume(self.process_message)

    async def process_message(self, topic: str, message: dict):
        start_time = datetime.utcnow()
        channel = message.get("channel", "web_form")
        logger.info(f"Processing {channel}: {str(message.get('content', ''))[:80]}")
        try:
            customer_id = await self.resolve_customer(message)
            conversation_id = await self.get_or_create_conversation(customer_id, channel)
            await store_message(conversation_id, channel, "inbound", "customer",
                                message.get("content", ""), message.get("channel_message_id"))
            sentiment = estimate_sentiment(message.get("content", ""))
            await update_conversation_sentiment(conversation_id, sentiment)
            history = await get_conversation_messages(conversation_id, limit=10)
            openai_history = [{"role": "assistant" if m["role"] == "agent" else "user",
                               "content": m["content"]} for m in history[:-1]]
            agent_result = await run_agent(
                customer_id=customer_id, conversation_id=conversation_id,
                channel=channel, content=message.get("content", ""),
                subject=message.get("subject", "Support Request"),
                conversation_history=openai_history if openai_history else None,
            )
            latency_ms = int((datetime.utcnow() - start_time).total_seconds() * 1000)
            await store_message(conversation_id, channel, "outbound", "agent",
                                agent_result.get("output", ""), latency_ms=latency_ms,
                                tool_calls=agent_result.get("tool_calls", []))
            await record_metric("response_latency_ms", latency_ms, channel=channel)
            await record_metric("messages_processed", 1.0, channel=channel)
            if agent_result.get("escalated"):
                await record_metric("escalations", 1.0, channel=channel)
            logger.info(f"Processed {channel} in {latency_ms}ms | Escalated: {agent_result.get('escalated', False)}")
        except Exception as e:
            logger.error(f"Error processing message: {e}")
            await self.handle_error(message, e)

    async def resolve_customer(self, message: dict) -> str:
        if email := message.get("customer_email"):
            customer = await find_customer_by_email(email)
            if customer:
                return str(customer["id"])
            return await create_customer(email=email, name=message.get("customer_name", ""))
        if phone := message.get("customer_phone"):
            customer = await find_customer_by_phone(phone)
            if customer:
                return str(customer["id"])
            return await create_customer(phone=phone, name=message.get("customer_name", ""))
        return await create_customer(name="Anonymous Customer")

    async def get_or_create_conversation(self, customer_id: str, channel: str) -> str:
        existing = await get_active_conversation(customer_id, hours=24)
        if existing:
            return str(existing["id"])
        return await create_conversation(customer_id, channel)

    async def handle_error(self, message: dict, error: Exception):
        channel = message.get("channel", "web_form")
        apology = "I am having technical difficulty. A human agent will follow up shortly."
        try:
            if channel == "email" and message.get("customer_email"):
                from channels.gmail_handler import GmailHandler
                await GmailHandler().send_reply(message["customer_email"], "Support Request", apology)
            elif channel == "whatsapp" and message.get("customer_phone"):
                from channels.whatsapp_handler import WhatsAppHandler
                await WhatsAppHandler().send_message(message["customer_phone"], apology[:500])
        except Exception as e:
            logger.error(f"Error response failed: {e}")
        try:
            await self.producer.publish(TOPICS["dlq"], {"event_type": "processing_error",
                                                         "original_message": message,
                                                         "error": str(error)})
        except Exception:
            pass


async def main():
    processor = UnifiedMessageProcessor()
    await processor.start()


if __name__ == "__main__":
    asyncio.run(main())
