"""
TechFlow Customer Success Agent - Tools
OpenAI Agents SDK function tools
"""

from typing import List, Dict, Optional
from pydantic import BaseModel, Field
import json
import sys
import os

# Add parent directory to path to import database module
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
from database.db_connection import AgentQueries


# ============================================================================
# INPUT MODELS
# ============================================================================

class SearchKnowledgeBaseInput(BaseModel):
    query: str = Field(description="Search query for knowledge base")
    category: Optional[str] = Field(default=None, description="Filter by category")
    limit: int = Field(default=3, description="Number of results to return")


class CreateTicketInput(BaseModel):
    customer_email: str = Field(description="Customer email address")
    subject: str = Field(description="Ticket subject")
    description: str = Field(description="Detailed description of the issue")
    priority: str = Field(description="Priority: low, medium, high, critical")
    category: str = Field(description="Category: how-to, technical, billing, sales, etc")
    channel: str = Field(description="Channel: email, whatsapp, webform")


class GetCustomerHistoryInput(BaseModel):
    customer_email: str = Field(description="Customer email address")
    limit: int = Field(default=5, description="Number of recent tickets to return")


class EscalateToHumanInput(BaseModel):
    ticket_number: str = Field(description="Ticket number to escalate")
    reason: str = Field(description="Reason for escalation")
    escalate_to: str = Field(description="Team to escalate to: billing, sales, engineering, security, support")
    priority: str = Field(description="Escalation priority: high, critical")


class SendResponseInput(BaseModel):
    ticket_number: str = Field(description="Ticket number")
    message: str = Field(description="Response message to send")
    channel: str = Field(description="Channel: email, whatsapp, webform")


# ============================================================================
# TOOL FUNCTIONS
# ============================================================================

def search_knowledge_base(query: str, category: Optional[str] = None, limit: int = 3) -> str:
    """
    Search the knowledge base for relevant information using PostgreSQL database.
    """
    try:
        results = AgentQueries.search_knowledge_base(query, category, limit)

        if not results:
            return json.dumps({"found": False, "message": "No relevant documentation found"})

        # Format results for agent
        formatted_results = []
        for result in results:
            formatted_results.append({
                "title": result["title"],
                "content": result["content"],
                "category": result["category"],
                "relevance": "high" if query.lower() in result["title"].lower() else "medium"
            })

        return json.dumps({
            "found": True,
            "results": formatted_results,
            "count": len(formatted_results)
        })
    except Exception as e:
        return json.dumps({
            "found": False,
            "error": str(e),
            "message": "Error searching knowledge base"
        })


def create_ticket(customer_email: str, subject: str, description: str,
                 priority: str, category: str, channel: str) -> str:
    """Create a support ticket in PostgreSQL database."""
    try:
        result = AgentQueries.create_ticket(
            customer_email=customer_email,
            subject=subject,
            description=description,
            priority=priority,
            category=category,
            channel=channel
        )

        return json.dumps({
            "success": True,
            "ticket_number": result["ticket_number"],
            "customer_email": customer_email,
            "subject": subject,
            "priority": priority,
            "category": category,
            "channel": channel,
            "status": "new"
        })
    except Exception as e:
        return json.dumps({
            "success": False,
            "error": str(e),
            "message": "Error creating ticket"
        })


def get_customer_history(customer_email: str, limit: int = 5) -> str:
    """Get customer ticket history from PostgreSQL database."""
    try:
        history = AgentQueries.get_customer_history(customer_email, limit)

        if not history:
            return json.dumps({
                "customer_email": customer_email,
                "total_tickets": 0,
                "recent_tickets": [],
                "message": "No previous ticket history found"
            })

        # Format history for agent
        formatted_history = []
        for conv in history:
            formatted_history.append({
                "ticket_number": conv.get("ticket_number", "N/A"),
                "subject": conv["subject"],
                "status": conv["status"],
                "priority": conv["priority"],
                "category": conv["category"],
                "channel": conv["primary_channel"],
                "created_at": str(conv["created_at"]),
                "message_count": conv["message_count"]
            })

        return json.dumps({
            "customer_email": customer_email,
            "total_tickets": len(formatted_history),
            "recent_tickets": formatted_history,
            "message": f"Found {len(formatted_history)} previous conversations"
        })
    except Exception as e:
        return json.dumps({
            "customer_email": customer_email,
            "total_tickets": 0,
            "recent_tickets": [],
            "error": str(e),
            "message": "Error retrieving customer history"
        })


def escalate_to_human(ticket_number: str, reason: str,
                     escalate_to: str, priority: str) -> str:
    """Escalate ticket to human support using PostgreSQL database."""
    try:
        result = AgentQueries.escalate_to_human(
            ticket_number=ticket_number,
            reason=reason,
            escalate_to=escalate_to,
            priority=priority
        )

        if result.get("status") == "error":
            return json.dumps({
                "success": False,
                "error": result.get("message"),
                "ticket_number": ticket_number
            })

        team_emails = {
            "billing": "billing@techflow.com",
            "sales": "sales@techflow.com",
            "engineering": "engineering@techflow.com",
            "security": "security@techflow.com",
            "support": "support@techflow.com"
        }

        return json.dumps({
            "success": True,
            "ticket_number": ticket_number,
            "escalation_number": result["escalation_number"],
            "escalated_to": escalate_to,
            "team_email": team_emails.get(escalate_to, "support@techflow.com"),
            "priority": priority,
            "reason": reason,
            "status": "escalated"
        })
    except Exception as e:
        return json.dumps({
            "success": False,
            "error": str(e),
            "message": "Error escalating ticket"
        })


def send_response(ticket_number: str, message: str, channel: str) -> str:
    """Send response to customer (currently logs to database)."""
    # Note: In production, this would actually send via email/WhatsApp/etc.
    # For now, we just log that the response was prepared
    try:
        return json.dumps({
            "success": True,
            "ticket_number": ticket_number,
            "channel": channel,
            "message_length": len(message),
            "status": "prepared",
            "note": "Response prepared (actual sending requires channel integration)"
        })
    except Exception as e:
        return json.dumps({
            "success": False,
            "error": str(e),
            "message": "Error preparing response"
        })
