import json
import os
from datetime import datetime
from typing import Callable
from loguru import logger

KAFKA_BOOTSTRAP_SERVERS = os.getenv("KAFKA_BOOTSTRAP_SERVERS", "localhost:9092")

TOPICS = {
    "tickets_incoming": "fte.tickets.incoming",
    "email_inbound": "fte.channels.email.inbound",
    "whatsapp_inbound": "fte.channels.whatsapp.inbound",
    "webform_inbound": "fte.channels.webform.inbound",
    "email_outbound": "fte.channels.email.outbound",
    "whatsapp_outbound": "fte.channels.whatsapp.outbound",
    "escalations": "fte.escalations",
    "metrics": "fte.metrics",
    "dlq": "fte.dlq",
}


class FTEKafkaProducer:
    def __init__(self):
        self._producer = None
        self._mock_mode = False

    async def start(self):
        try:
            from aiokafka import AIOKafkaProducer
            self._producer = AIOKafkaProducer(
                bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
                value_serializer=lambda v: json.dumps(v).encode("utf-8"),
            )
            await self._producer.start()
            logger.info(f"Kafka producer started: {KAFKA_BOOTSTRAP_SERVERS}")
        except Exception as e:
            logger.warning(f"Kafka not available ({e}). Using mock mode.")
            self._mock_mode = True

    async def stop(self):
        if self._producer:
            await self._producer.stop()
            self._producer = None

    async def publish(self, topic: str, event: dict, key: str = None):
        event["timestamp"] = datetime.utcnow().isoformat()
        if self._mock_mode or not self._producer:
            logger.info(f"[KAFKA MOCK] Topic: {topic} | {str(event)[:150]}")
            return
        try:
            await self._producer.send_and_wait(topic, event)
        except Exception as e:
            logger.error(f"Kafka publish failed for {topic}: {e}")


class FTEKafkaConsumer:
    def __init__(self, topics: list, group_id: str):
        self.topics = topics
        self.group_id = group_id
        self._consumer = None
        self._mock_mode = False

    async def start(self):
        try:
            from aiokafka import AIOKafkaConsumer
            self._consumer = AIOKafkaConsumer(
                *self.topics,
                bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
                group_id=self.group_id,
                value_deserializer=lambda v: json.loads(v.decode("utf-8")),
                auto_offset_reset="earliest",
            )
            await self._consumer.start()
            logger.info(f"Kafka consumer started: topics={self.topics}")
        except Exception as e:
            logger.warning(f"Kafka consumer failed ({e}). Mock mode active.")
            self._mock_mode = True

    async def stop(self):
        if self._consumer:
            await self._consumer.stop()

    async def consume(self, handler: Callable):
        if self._mock_mode or not self._consumer:
            logger.warning("Kafka in mock mode. Waiting for direct messages.")
            import asyncio
            while True:
                await asyncio.sleep(60)
            return
        async for msg in self._consumer:
            try:
                await handler(msg.topic, msg.value)
            except Exception as e:
                logger.error(f"Error handling message: {e}")
