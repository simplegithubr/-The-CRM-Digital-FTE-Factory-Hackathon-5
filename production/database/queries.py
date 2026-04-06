"""
Customer Success FTE - Database Queries
Production database access functions
"""

import asyncpg
from typing import Optional, List, Dict, Any
from datetime import datetime, date
from uuid import UUID
import os


class DatabaseClient:
    """PostgreSQL database client with connection pooling"""

    def __init__(self):
        self.pool: Optional[asyncpg.Pool] = None

    async def connect(self):
        """Initialize connection pool"""
        self.pool = await asyncpg.create_pool(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", "5432")),
            database=os.getenv("POSTGRES_DB", "fte_db"),
            user=os.getenv("POSTGRES_USER", "postgres"),
            password=os.getenv("POSTGRES_PASSWORD"),
            min_size=5,
            max_size=20,
            command_timeout=60
        )

    async def close(self):
        """Close connection pool"""
        if self.pool:
            await self.pool.close()

    async def execute(self, query: str, *args) -> str:
        """Execute a query that doesn't return rows"""
        async with self.pool.acquire() as conn:
            return await conn.execute(query, *args)

    async def fetch_one(self, query: str, *args) -> Optional[Dict]:
        """Fetch single row"""
        async with self.pool.acquire() as conn:
            row = await conn.fetchrow(query, *args)
            return dict(row) if row else None

    async def fetch_all(self, query: str, *args) -> List[Dict]:
        """Fetch multiple rows"""
        async with self.pool.acquire() as conn:
            rows = await conn.fetch(query, *args)
            return [dict(row) for row in rows]


class CustomerQueries:
    """Customer-related database queries"""

    def __init__(self, db: DatabaseClient):
        self.db = db

    async def get_or_create_customer(
        self,
        email: str,
        name: str,
        phone: Optional[str] = None,
        company: Optional[str] = None
    ) -> UUID:
        """Get existing customer or create new one"""

        # Try to find by email
        customer = await self.db.fetch_one(
            "SELECT customer_id FROM customers WHERE primary_email = $1",
            email
        )

        if customer:
            return customer["customer_id"]

        # Create new customer
        customer = await self.db.fetch_one(
            """
            INSERT INTO customers (primary_email, name, company)
            VALUES ($1, $2, $3)
            RETURNING customer_id
            """,
            email, name, company
        )

        customer_id = customer["customer_id"]

        # Add email identifier
        await self.db.execute(
            """
            INSERT INTO customer_identifiers
            (customer_id, identifier_type, identifier_value, verified, primary_identifier)
            VALUES ($1, 'email', $2, TRUE, TRUE)
            """,
            customer_id, email
        )

        # Add phone identifier if provided
        if phone:
            await self.db.execute(
                """
                INSERT INTO customer_identifiers
                (customer_id, identifier_type, identifier_value, verified)
                VALUES ($1, 'phone', $2, TRUE)
                """,
                customer_id, phone
            )

        return customer_id

    async def find_customer_by_identifier(
        self,
        identifier_type: str,
        identifier_value: str
    ) -> Optional[UUID]:
        """Find customer by any identifier (email, phone, whatsapp)"""

        result = await self.db.fetch_one(
            """
            SELECT customer_id
            FROM customer_identifiers
            WHERE identifier_type = $1 AND identifier_value = $2
            """,
            identifier_type, identifier_value
        )

        return result["customer_id"] if result else None

    async def get_customer_info(self, customer_id: UUID) -> Optional[Dict]:
        """Get customer information"""

        return await self.db.fetch_one(
            """
            SELECT customer_id, primary_email, name, company,
                   vip_status, timezone, language, created_at
            FROM customers
            WHERE customer_id = $1
            """,
            customer_id
        )


class ConversationQueries:
    """Conversation-related database queries"""

    def __init__(self, db: DatabaseClient):
        self.db = db

    async def create_conversation(
        self,
        customer_id: UUID,
        channel: str,
        priority: str = "medium",
        category: Optional[str] = None
    ) -> UUID:
        """Create new conversation"""

        result = await self.db.fetch_one(
            """
            INSERT INTO conversations
            (customer_id, channel, priority, category, status)
            VALUES ($1, $2, $3, $4, 'open')
            RETURNING conversation_id
            """,
            customer_id, channel, priority, category
        )

        return result["conversation_id"]

    async def get_active_conversation(
        self,
        customer_id: UUID,
        channel: Optional[str] = None
    ) -> Optional[Dict]:
        """Get customer's active conversation (optionally filtered by channel)"""

        if channel:
            query = """
                SELECT conversation_id, channel, status, priority,
                       category, sentiment_score, created_at
                FROM conversations
                WHERE customer_id = $1 AND channel = $2 AND status = 'open'
                ORDER BY created_at DESC
                LIMIT 1
            """
            return await self.db.fetch_one(query, customer_id, channel)
        else:
            query = """
                SELECT conversation_id, channel, status, priority,
                       category, sentiment_score, created_at
                FROM conversations
                WHERE customer_id = $1 AND status = 'open'
                ORDER BY created_at DESC
                LIMIT 1
            """
            return await self.db.fetch_one(query, customer_id)

    async def update_conversation_sentiment(
        self,
        conversation_id: UUID,
        sentiment_score: float
    ):
        """Update conversation sentiment"""

        await self.db.execute(
            """
            UPDATE conversations
            SET sentiment_score = $1, updated_at = NOW()
            WHERE conversation_id = $2
            """,
            sentiment_score, conversation_id
        )

    async def escalate_conversation(
        self,
        conversation_id: UUID,
        reason: str
    ):
        """Mark conversation as escalated"""

        await self.db.execute(
            """
            UPDATE conversations
            SET status = 'escalated',
                escalation_reason = $1,
                escalated_at = NOW(),
                updated_at = NOW()
            WHERE conversation_id = $2
            """,
            reason, conversation_id
        )

    async def resolve_conversation(self, conversation_id: UUID):
        """Mark conversation as resolved"""

        await self.db.execute(
            """
            UPDATE conversations
            SET status = 'resolved',
                resolved_at = NOW(),
                updated_at = NOW()
            WHERE conversation_id = $1
            """,
            conversation_id
        )

    async def get_customer_history(
        self,
        customer_id: UUID,
        limit: int = 10
    ) -> List[Dict]:
        """Get customer's conversation history across all channels"""

        return await self.db.fetch_all(
            """
            SELECT
                c.conversation_id,
                c.channel,
                c.status,
                c.priority,
                c.category,
                c.sentiment_score,
                c.created_at,
                c.resolved_at,
                t.ticket_number,
                COUNT(m.message_id) as message_count
            FROM conversations c
            LEFT JOIN tickets t ON c.conversation_id = t.conversation_id
            LEFT JOIN messages m ON c.conversation_id = m.conversation_id
            WHERE c.customer_id = $1
            GROUP BY c.conversation_id, c.channel, c.status, c.priority,
                     c.category, c.sentiment_score, c.created_at,
                     c.resolved_at, t.ticket_number
            ORDER BY c.created_at DESC
            LIMIT $2
            """,
            customer_id, limit
        )


class MessageQueries:
    """Message-related database queries"""

    def __init__(self, db: DatabaseClient):
        self.db = db

    async def add_message(
        self,
        conversation_id: UUID,
        role: str,
        content: str,
        channel: str,
        sentiment: Optional[str] = None,
        sentiment_score: Optional[float] = None,
        external_message_id: Optional[str] = None
    ) -> UUID:
        """Add message to conversation"""

        result = await self.db.fetch_one(
            """
            INSERT INTO messages
            (conversation_id, role, content, channel, sentiment,
             sentiment_score, external_message_id)
            VALUES ($1, $2, $3, $4, $5, $6, $7)
            RETURNING message_id
            """,
            conversation_id, role, content, channel,
            sentiment, sentiment_score, external_message_id
        )

        return result["message_id"]

    async def get_conversation_messages(
        self,
        conversation_id: UUID,
        limit: int = 50
    ) -> List[Dict]:
        """Get all messages in a conversation"""

        return await self.db.fetch_all(
            """
            SELECT message_id, role, content, channel, sentiment,
                   sentiment_score, created_at, external_message_id
            FROM messages
            WHERE conversation_id = $1
            ORDER BY created_at ASC
            LIMIT $2
            """,
            conversation_id, limit
        )


class TicketQueries:
    """Ticket-related database queries"""

    def __init__(self, db: DatabaseClient):
        self.db = db

    async def create_ticket(
        self,
        conversation_id: UUID,
        customer_id: UUID,
        subject: str,
        description: str,
        channel: str,
        priority: str = "medium",
        category: Optional[str] = None
    ) -> Dict:
        """Create support ticket"""

        result = await self.db.fetch_one(
            """
            INSERT INTO tickets
            (conversation_id, customer_id, subject, description,
             channel, priority, category, status)
            VALUES ($1, $2, $3, $4, $5, $6, $7, 'open')
            RETURNING ticket_id, ticket_number
            """,
            conversation_id, customer_id, subject, description,
            channel, priority, category
        )

        return result

    async def get_ticket_by_number(self, ticket_number: str) -> Optional[Dict]:
        """Get ticket by ticket number"""

        return await self.db.fetch_one(
            """
            SELECT t.*, c.primary_email, c.name as customer_name
            FROM tickets t
            JOIN customers c ON t.customer_id = c.customer_id
            WHERE t.ticket_number = $1
            """,
            ticket_number
        )

    async def update_ticket_status(
        self,
        ticket_id: UUID,
        status: str,
        resolution_notes: Optional[str] = None
    ):
        """Update ticket status"""

        if status == "resolved":
            await self.db.execute(
                """
                UPDATE tickets
                SET status = $1,
                    resolution_notes = $2,
                    resolved_at = NOW(),
                    updated_at = NOW()
                WHERE ticket_id = $3
                """,
                status, resolution_notes, ticket_id
            )
        else:
            await self.db.execute(
                """
                UPDATE tickets
                SET status = $1,
                    updated_at = NOW()
                WHERE ticket_id = $2
                """,
                status, ticket_id
            )


class KnowledgeBaseQueries:
    """Knowledge base queries with vector search"""

    def __init__(self, db: DatabaseClient):
        self.db = db

    async def search_by_embedding(
        self,
        query_embedding: List[float],
        limit: int = 5,
        similarity_threshold: float = 0.7
    ) -> List[Dict]:
        """Semantic search using vector similarity"""

        return await self.db.fetch_all(
            """
            SELECT doc_id, title, content, category,
                   1 - (embedding <=> $1::vector) as similarity
            FROM knowledge_base
            WHERE active = TRUE
              AND 1 - (embedding <=> $1::vector) > $2
            ORDER BY embedding <=> $1::vector
            LIMIT $3
            """,
            query_embedding, similarity_threshold, limit
        )

    async def search_by_keywords(
        self,
        keywords: List[str],
        limit: int = 5
    ) -> List[Dict]:
        """Keyword-based search (fallback)"""

        return await self.db.fetch_all(
            """
            SELECT doc_id, title, content, category
            FROM knowledge_base
            WHERE active = TRUE
              AND (
                  title ILIKE ANY($1)
                  OR content ILIKE ANY($1)
                  OR keywords && $2
              )
            ORDER BY
                CASE
                    WHEN title ILIKE ANY($1) THEN 1
                    WHEN keywords && $2 THEN 2
                    ELSE 3
                END
            LIMIT $3
            """,
            [f"%{kw}%" for kw in keywords],
            keywords,
            limit
        )

    async def add_document(
        self,
        title: str,
        content: str,
        category: str,
        embedding: List[float],
        keywords: Optional[List[str]] = None
    ) -> UUID:
        """Add new knowledge base document"""

        result = await self.db.fetch_one(
            """
            INSERT INTO knowledge_base
            (title, content, category, embedding, keywords, active)
            VALUES ($1, $2, $3, $4::vector, $5, TRUE)
            RETURNING doc_id
            """,
            title, content, category, embedding, keywords or []
        )

        return result["doc_id"]


class EscalationQueries:
    """Escalation tracking queries"""

    def __init__(self, db: DatabaseClient):
        self.db = db

    async def create_escalation(
        self,
        ticket_id: UUID,
        conversation_id: UUID,
        reason: str,
        urgency: str = "normal"
    ) -> UUID:
        """Create escalation record"""

        result = await self.db.fetch_one(
            """
            INSERT INTO escalations
            (ticket_id, conversation_id, reason, urgency, status)
            VALUES ($1, $2, $3, $4, 'pending')
            RETURNING escalation_id
            """,
            ticket_id, conversation_id, reason, urgency
        )

        return result["escalation_id"]

    async def get_pending_escalations(self, limit: int = 50) -> List[Dict]:
        """Get pending escalations"""

        return await self.db.fetch_all(
            """
            SELECT
                e.escalation_id,
                e.reason,
                e.urgency,
                e.created_at,
                t.ticket_number,
                c.primary_email,
                c.name as customer_name,
                conv.channel
            FROM escalations e
            JOIN tickets t ON e.ticket_id = t.ticket_id
            JOIN customers c ON t.customer_id = c.customer_id
            JOIN conversations conv ON e.conversation_id = conv.conversation_id
            WHERE e.status = 'pending'
            ORDER BY
                CASE e.urgency
                    WHEN 'critical' THEN 1
                    WHEN 'high' THEN 2
                    ELSE 3
                END,
                e.created_at ASC
            LIMIT $1
            """,
            limit
        )


class MetricsQueries:
    """Metrics and analytics queries"""

    def __init__(self, db: DatabaseClient):
        self.db = db

    async def record_daily_metrics(
        self,
        metric_date: date,
        channel: str,
        total_conversations: int,
        resolved_by_agent: int,
        escalated_to_human: int,
        avg_response_time: float,
        avg_sentiment: float
    ):
        """Record daily metrics"""

        await self.db.execute(
            """
            INSERT INTO agent_metrics
            (metric_date, channel, total_conversations, resolved_by_agent,
             escalated_to_human, avg_response_time_seconds, avg_sentiment_score)
            VALUES ($1, $2, $3, $4, $5, $6, $7)
            ON CONFLICT (metric_date, channel)
            DO UPDATE SET
                total_conversations = EXCLUDED.total_conversations,
                resolved_by_agent = EXCLUDED.resolved_by_agent,
                escalated_to_human = EXCLUDED.escalated_to_human,
                avg_response_time_seconds = EXCLUDED.avg_response_time_seconds,
                avg_sentiment_score = EXCLUDED.avg_sentiment_score
            """,
            metric_date, channel, total_conversations, resolved_by_agent,
            escalated_to_human, avg_response_time, avg_sentiment
        )

    async def get_channel_metrics(
        self,
        start_date: date,
        end_date: date
    ) -> List[Dict]:
        """Get metrics by channel for date range"""

        return await self.db.fetch_all(
            """
            SELECT
                channel,
                SUM(total_conversations) as total_conversations,
                SUM(resolved_by_agent) as resolved_by_agent,
                SUM(escalated_to_human) as escalated_to_human,
                ROUND(AVG(avg_sentiment_score), 2) as avg_sentiment,
                ROUND(100.0 * SUM(resolved_by_agent) /
                      NULLIF(SUM(total_conversations), 0), 2) as resolution_rate
            FROM agent_metrics
            WHERE metric_date BETWEEN $1 AND $2
            GROUP BY channel
            """,
            start_date, end_date
        )
