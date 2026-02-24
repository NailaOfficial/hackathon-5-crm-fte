import asyncpg
import os
from typing import Optional
from loguru import logger

_pool: Optional[asyncpg.Pool] = None


async def get_db_pool() -> asyncpg.Pool:
    global _pool
    if _pool is None:
        _pool = await asyncpg.create_pool(
            dsn=os.getenv("DATABASE_URL", "postgresql://fte_user:fte_password_dev@localhost:5432/fte_db"),
            min_size=2, max_size=10, command_timeout=60
        )
        logger.info("Database pool created.")
    return _pool


async def close_db_pool():
    global _pool
    if _pool:
        await _pool.close()
        _pool = None


async def find_customer_by_email(email: str) -> Optional[dict]:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("SELECT id, email, phone, name FROM customers WHERE email = $1", email)
        return dict(row) if row else None


async def find_customer_by_phone(phone: str) -> Optional[dict]:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            SELECT c.id, c.email, c.phone, c.name FROM customers c
            JOIN customer_identifiers ci ON ci.customer_id = c.id
            WHERE ci.identifier_type = 'whatsapp' AND ci.identifier_value = $1
        """, phone)
        return dict(row) if row else None


async def create_customer(email: str = None, phone: str = None, name: str = None) -> str:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        customer_id = await conn.fetchval(
            "INSERT INTO customers (email, phone, name) VALUES ($1, $2, $3) RETURNING id",
            email, phone, name or ""
        )
        if phone:
            await conn.execute("""
                INSERT INTO customer_identifiers (customer_id, identifier_type, identifier_value)
                VALUES ($1, 'whatsapp', $2) ON CONFLICT DO NOTHING
            """, customer_id, phone)
        return str(customer_id)


async def get_active_conversation(customer_id: str, hours: int = 24) -> Optional[dict]:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            SELECT id, customer_id, initial_channel, status FROM conversations
            WHERE customer_id = $1 AND status = 'active'
              AND started_at > NOW() - ($2 || ' hours')::interval
            ORDER BY started_at DESC LIMIT 1
        """, customer_id, str(hours))
        return dict(row) if row else None


async def create_conversation(customer_id: str, channel: str) -> str:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        conv_id = await conn.fetchval(
            "INSERT INTO conversations (customer_id, initial_channel, status) VALUES ($1, $2, 'active') RETURNING id",
            customer_id, channel
        )
        return str(conv_id)


async def update_conversation_sentiment(conversation_id: str, sentiment_score: float):
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        await conn.execute("UPDATE conversations SET sentiment_score = $1 WHERE id = $2", sentiment_score, conversation_id)


async def store_message(conversation_id, channel, direction, role, content,
                        channel_message_id=None, tokens_used=None, latency_ms=None, tool_calls=None):
    import json
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        msg_id = await conn.fetchval("""
            INSERT INTO messages (conversation_id, channel, direction, role, content,
                channel_message_id, tokens_used, latency_ms, tool_calls)
            VALUES ($1,$2,$3,$4,$5,$6,$7,$8,$9) RETURNING id
        """, conversation_id, channel, direction, role, content,
            channel_message_id, tokens_used, latency_ms, json.dumps(tool_calls or []))
        return str(msg_id)


async def get_conversation_messages(conversation_id: str, limit: int = 20) -> list:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("""
            SELECT role, content, channel, created_at FROM messages
            WHERE conversation_id = $1 ORDER BY created_at ASC LIMIT $2
        """, conversation_id, limit)
        return [dict(r) for r in rows]


async def update_message_delivery_status(channel_message_id: str, status: str):
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            "UPDATE messages SET delivery_status = $1 WHERE channel_message_id = $2",
            status, channel_message_id
        )


async def create_ticket_record(conversation_id, customer_id, source_channel,
                               subject=None, category=None, priority="medium") -> str:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        ticket_id = await conn.fetchval("""
            INSERT INTO tickets (conversation_id, customer_id, source_channel, subject, category, priority, status)
            VALUES ($1,$2,$3,$4,$5,$6,'open') RETURNING id
        """, conversation_id, customer_id, source_channel, subject, category, priority)
        return str(ticket_id)


async def get_ticket_by_id(ticket_id: str) -> Optional[dict]:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        row = await conn.fetchrow("""
            SELECT t.*, c.email AS customer_email, c.phone AS customer_phone, c.name AS customer_name
            FROM tickets t LEFT JOIN customers c ON c.id = t.customer_id WHERE t.id = $1
        """, ticket_id)
        return dict(row) if row else None


async def update_ticket_status(ticket_id: str, status: str, notes: str = None):
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        await conn.execute("""
            UPDATE tickets SET status = $1,
                resolution_notes = COALESCE($2, resolution_notes),
                resolved_at = CASE WHEN $1 = 'resolved' THEN NOW() ELSE resolved_at END
            WHERE id = $3
        """, status, notes, ticket_id)


async def search_knowledge_base_text(query: str, limit: int = 5) -> list:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("""
            SELECT title, content, category,
                   ts_rank(to_tsvector('english', content || ' ' || title),
                           plainto_tsquery('english', $1)) AS rank
            FROM knowledge_base
            WHERE to_tsvector('english', content || ' ' || title) @@ plainto_tsquery('english', $1)
            ORDER BY rank DESC LIMIT $2
        """, query, limit)
        return [dict(r) for r in rows]


async def create_escalation(ticket_id, conversation_id, customer_id, reason, urgency="normal", notes=None) -> str:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        esc_id = await conn.fetchval("""
            INSERT INTO escalations (ticket_id, conversation_id, customer_id, reason, urgency, notes, status)
            VALUES ($1,$2,$3,$4,$5,$6,'pending') RETURNING id
        """, ticket_id, conversation_id, customer_id, reason, urgency, notes)
        return str(esc_id)


async def record_metric(metric_name: str, metric_value: float, channel: str = None, dimensions: dict = None):
    import json
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        await conn.execute(
            "INSERT INTO agent_metrics (metric_name, metric_value, channel, dimensions) VALUES ($1,$2,$3,$4)",
            metric_name, metric_value, channel, json.dumps(dimensions or {})
        )


async def get_channel_metrics_24h() -> list:
    pool = await get_db_pool()
    async with pool.acquire() as conn:
        rows = await conn.fetch("""
            SELECT c.initial_channel AS channel,
                   COUNT(DISTINCT c.id) AS total_conversations,
                   COUNT(DISTINCT t.id) AS total_tickets,
                   AVG(c.sentiment_score) AS avg_sentiment,
                   COUNT(DISTINCT e.id) AS escalations,
                   AVG(m.latency_ms) AS avg_latency_ms
            FROM conversations c
            LEFT JOIN tickets t ON t.conversation_id = c.id
            LEFT JOIN escalations e ON e.conversation_id = c.id
            LEFT JOIN messages m ON m.conversation_id = c.id AND m.role = 'agent'
            WHERE c.started_at > NOW() - INTERVAL '24 hours'
            GROUP BY c.initial_channel
        """)
        return [dict(r) for r in rows]
