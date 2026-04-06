"""
Database Connection Module
Handles PostgreSQL connections for Customer Success Agent
"""

import os
import psycopg2
from psycopg2.extras import RealDictCursor
from typing import List, Dict, Any, Optional
import json


class DatabaseConnection:
    """PostgreSQL database connection manager"""

    def __init__(self):
        self.host = os.getenv("POSTGRES_HOST", "localhost")
        self.port = os.getenv("POSTGRES_PORT", "5432")
        self.database = os.getenv("POSTGRES_DB", "fte_db")
        self.user = os.getenv("POSTGRES_USER", "postgres")
        self.password = os.getenv("POSTGRES_PASSWORD", "postgres")

    def get_connection(self):
        """Create and return a database connection"""
        return psycopg2.connect(
            host=self.host,
            port=self.port,
            database=self.database,
            user=self.user,
            password=self.password,
            cursor_factory=RealDictCursor
        )

    def execute_query(self, query: str, params: tuple = None) -> List[Dict[str, Any]]:
        """Execute a SELECT query and return results"""
        conn = self.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                results = cursor.fetchall()
                return [dict(row) for row in results]
        finally:
            conn.close()

    def execute_insert(self, query: str, params: tuple = None) -> Optional[str]:
        """Execute an INSERT query and return the inserted ID"""
        conn = self.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                conn.commit()
                if cursor.rowcount > 0:
                    # Try to get the returned ID if RETURNING clause was used
                    try:
                        result = cursor.fetchone()
                        if result:
                            return str(result.get('id', ''))
                    except:
                        pass
                return None
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()

    def execute_update(self, query: str, params: tuple = None) -> int:
        """Execute an UPDATE query and return number of rows affected"""
        conn = self.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(query, params)
                conn.commit()
                return cursor.rowcount
        except Exception as e:
            conn.rollback()
            raise e
        finally:
            conn.close()


# Database queries for agent tools
class AgentQueries:
    """SQL queries for agent tools"""

    @staticmethod
    def search_knowledge_base(query: str, category: Optional[str] = None, limit: int = 3) -> List[Dict[str, Any]]:
        """Search knowledge base using text search"""
        db = DatabaseConnection()

        if category:
            sql = """
                SELECT id, title, content, category, tags
                FROM knowledge_base
                WHERE is_active = true
                AND category = %s
                AND (
                    title ILIKE %s
                    OR content ILIKE %s
                    OR %s = ANY(tags)
                )
                ORDER BY
                    CASE
                        WHEN title ILIKE %s THEN 1
                        WHEN content ILIKE %s THEN 2
                        ELSE 3
                    END
                LIMIT %s
            """
            search_pattern = f"%{query}%"
            params = (category, search_pattern, search_pattern, query, search_pattern, search_pattern, limit)
        else:
            sql = """
                SELECT id, title, content, category, tags
                FROM knowledge_base
                WHERE is_active = true
                AND (
                    title ILIKE %s
                    OR content ILIKE %s
                    OR %s = ANY(tags)
                )
                ORDER BY
                    CASE
                        WHEN title ILIKE %s THEN 1
                        WHEN content ILIKE %s THEN 2
                        ELSE 3
                    END
                LIMIT %s
            """
            search_pattern = f"%{query}%"
            params = (search_pattern, search_pattern, query, search_pattern, search_pattern, limit)

        return db.execute_query(sql, params)

    @staticmethod
    def create_ticket(customer_email: str, subject: str, description: str,
                     priority: str, category: str, channel: str) -> Dict[str, Any]:
        """Create a support ticket"""
        db = DatabaseConnection()

        # First, get or create customer
        customer = db.execute_query(
            "SELECT id FROM customers WHERE primary_email = %s",
            (customer_email,)
        )

        if not customer:
            # Create new customer
            customer_id = db.execute_insert(
                """
                INSERT INTO customers (primary_email, name, plan_type, status)
                VALUES (%s, %s, 'free', 'active')
                RETURNING id
                """,
                (customer_email, customer_email.split('@')[0].title())
            )
        else:
            customer_id = str(customer[0]['id'])

        # Create conversation
        conversation_id = db.execute_insert(
            """
            INSERT INTO conversations (customer_id, subject, status, priority, category, primary_channel)
            VALUES (%s, %s, 'open', %s, %s, %s)
            RETURNING id
            """,
            (customer_id, subject, priority, category, channel)
        )

        # Generate ticket number and create ticket
        conn = db.get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(
                    """
                    INSERT INTO tickets (ticket_number, conversation_id, customer_id, subject, description,
                                       status, priority, category, channel)
                    VALUES (generate_ticket_number(), %s, %s, %s, %s, 'new', %s, %s, %s)
                    RETURNING ticket_number, id
                    """,
                    (conversation_id, customer_id, subject, description, priority, category, channel)
                )
                ticket_result = cursor.fetchone()
                conn.commit()
        finally:
            conn.close()

        return {
            "ticket_number": ticket_result['ticket_number'],
            "ticket_id": str(ticket_result['id']),
            "status": "created"
        }

    @staticmethod
    def get_customer_history(customer_email: str, limit: int = 5) -> List[Dict[str, Any]]:
        """Get customer conversation history"""
        db = DatabaseConnection()

        sql = """
            SELECT
                c.id as conversation_id,
                c.subject,
                c.status,
                c.priority,
                c.category,
                c.primary_channel,
                c.created_at,
                t.ticket_number,
                COUNT(m.id) as message_count
            FROM customers cu
            JOIN conversations c ON cu.id = c.customer_id
            LEFT JOIN tickets t ON c.id = t.conversation_id
            LEFT JOIN messages m ON c.id = m.conversation_id
            WHERE cu.primary_email = %s
            GROUP BY c.id, c.subject, c.status, c.priority, c.category, c.primary_channel,
                     c.created_at, t.ticket_number
            ORDER BY c.created_at DESC
            LIMIT %s
        """

        return db.execute_query(sql, (customer_email, limit))

    @staticmethod
    def escalate_to_human(ticket_number: str, reason: str, escalate_to: str, priority: str) -> Dict[str, Any]:
        """Escalate ticket to human agent"""
        db = DatabaseConnection()

        # Get ticket ID
        ticket = db.execute_query(
            "SELECT id FROM tickets WHERE ticket_number = %s",
            (ticket_number,)
        )

        if not ticket:
            return {"status": "error", "message": "Ticket not found"}

        ticket_id = str(ticket[0]['id'])

        # Create escalation
        escalation = db.execute_query(
            """
            INSERT INTO escalations (ticket_id, escalation_number, reason, escalate_to, priority, status)
            VALUES (%s, generate_escalation_number(), %s, %s, %s, 'pending')
            RETURNING escalation_number
            """,
            (ticket_id, reason, escalate_to, priority)
        )

        # Update ticket status
        db.execute_update(
            "UPDATE tickets SET escalated = true, status = 'escalated' WHERE id = %s",
            (ticket_id,)
        )

        return {
            "status": "escalated",
            "escalation_number": escalation[0]['escalation_number'],
            "escalate_to": escalate_to,
            "priority": priority
        }

    @staticmethod
    def insert_message(conversation_id: str, sender_type: str, channel: str,
                      content: str, direction: str) -> str:
        """Insert a message into conversation"""
        db = DatabaseConnection()

        message_id = db.execute_insert(
            """
            INSERT INTO messages (conversation_id, sender_type, channel, content, direction)
            VALUES (%s, %s, %s, %s, %s)
            RETURNING id
            """,
            (conversation_id, sender_type, channel, content, direction)
        )

        return message_id


# Test connection
if __name__ == "__main__":
    print("Testing database connection...")
    db = DatabaseConnection()

    try:
        # Test query
        results = db.execute_query("SELECT COUNT(*) as count FROM knowledge_base")
        print(f"[OK] Connected! Knowledge base has {results[0]['count']} articles")

        # Test search
        search_results = AgentQueries.search_knowledge_base("recurring tasks")
        print(f"[OK] Search test: Found {len(search_results)} articles")
        if search_results:
            print(f"     Top result: {search_results[0]['title']}")

        # Test customer history
        history = AgentQueries.get_customer_history("sarah@example.com")
        print(f"[OK] Customer history test: Found {len(history)} conversations")

        print("\n[SUCCESS] All database tests passed!")

    except Exception as e:
        print(f"[ERROR] Database connection failed: {e}")
