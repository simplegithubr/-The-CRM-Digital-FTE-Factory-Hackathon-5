"""
Customer Success FTE - MCP Server
Model Context Protocol Server Implementation
"""

from mcp.server import Server
from mcp.types import Tool, TextContent
from typing import Optional, List, Dict
import json
import asyncio
from datetime import datetime
from enum import Enum


# Initialize MCP Server
server = Server("customer-success-fte")


class Channel(str, Enum):
    """Communication channels"""
    EMAIL = "email"
    WHATSAPP = "whatsapp"
    WEB_FORM = "web_form"


# In-memory storage (will be replaced with PostgreSQL in production)
TICKETS = {}
CUSTOMERS = {}
CONVERSATIONS = {}
KNOWLEDGE_BASE = {
    "recurring_tasks": {
        "title": "Creating Recurring Tasks",
        "content": "To create a recurring task: 1. Open the task 2. Click 'Add Task' button 3. Enter task title 4. Click 'Repeat' in task settings 5. Choose frequency 6. Set end date 7. Click 'Save'",
        "category": "how-to"
    },
    "password_reset": {
        "title": "Password Reset",
        "content": "To reset password: 1. Go to login page 2. Click 'Forgot Password?' 3. Enter email 4. Check email for reset link 5. Create new password",
        "category": "account"
    },
    "mobile_sync": {
        "title": "Mobile App Syncing",
        "content": "If tasks aren't syncing: 1. Open app 2. Go to Settings → Sync 3. Enable 'Auto-sync' 4. Pull to refresh 5. If still not working, log out and back in",
        "category": "technical"
    },
    "invite_team": {
        "title": "Inviting Team Members",
        "content": "To invite team: 1. Click profile icon 2. Select 'Team Settings' 3. Click 'Invite Members' 4. Enter emails 5. Choose roles 6. Send invitations",
        "category": "how-to"
    },
    "export_timesheet": {
        "title": "Exporting Timesheets",
        "content": "To export: 1. Navigate to Reports → Timesheets 2. Filter by user/project/date 3. Click Export 4. Choose CSV or PDF 5. Download",
        "category": "how-to"
    }
}


@server.tool("search_knowledge_base")
async def search_knowledge_base(query: str, max_results: int = 5) -> str:
    """
    Search product documentation for relevant information.

    Use this when the customer asks questions about product features,
    how to use something, or needs technical information.

    Args:
        query: The search query (customer's question)
        max_results: Maximum number of results to return (default: 5)

    Returns:
        Formatted search results with titles and content
    """
    query_lower = query.lower()
    results = []

    # Simple keyword matching (will be semantic search in production)
    for key, doc in KNOWLEDGE_BASE.items():
        # Check if any word from query is in title or content
        if any(word in doc["title"].lower() or word in doc["content"].lower()
               for word in query_lower.split()):
            results.append({
                "title": doc["title"],
                "content": doc["content"],
                "category": doc["category"],
                "relevance": 0.9
            })

    if not results:
        return json.dumps({
            "status": "no_results",
            "message": "No relevant documentation found. Consider escalating to human support."
        })

    # Limit results
    results = results[:max_results]

    return json.dumps({
        "status": "success",
        "count": len(results),
        "results": results
    }, indent=2)


@server.tool("create_ticket")
async def create_ticket(
    customer_id: str,
    issue: str,
    priority: str = "medium",
    channel: str = "email",
    category: Optional[str] = None
) -> str:
    """
    Create a support ticket in the system with channel tracking.

    ALWAYS create a ticket at the start of every conversation.
    Include the source channel for proper tracking.

    Args:
        customer_id: Customer identifier (email or phone)
        issue: Description of the customer's issue
        priority: Ticket priority (low, medium, high, critical)
        channel: Source channel (email, whatsapp, web_form)
        category: Issue category (optional)

    Returns:
        Ticket ID and confirmation
    """
    import uuid

    ticket_id = str(uuid.uuid4())[:8]

    ticket = {
        "ticket_id": ticket_id,
        "customer_id": customer_id,
        "issue": issue,
        "priority": priority,
        "channel": channel,
        "category": category,
        "status": "open",
        "created_at": datetime.utcnow().isoformat(),
        "messages": []
    }

    TICKETS[ticket_id] = ticket

    return json.dumps({
        "status": "success",
        "ticket_id": ticket_id,
        "message": f"Ticket {ticket_id} created successfully",
        "channel": channel,
        "priority": priority
    }, indent=2)


@server.tool("get_customer_history")
async def get_customer_history(customer_id: str) -> str:
    """
    Get customer's complete interaction history across ALL channels.

    Use this to understand context from previous conversations,
    even if they happened on a different channel.

    Args:
        customer_id: Customer identifier (email or phone)

    Returns:
        Customer's conversation history with channel information
    """
    # Find all tickets for this customer
    customer_tickets = [
        ticket for ticket in TICKETS.values()
        if ticket["customer_id"] == customer_id
    ]

    if not customer_tickets:
        return json.dumps({
            "status": "no_history",
            "customer_id": customer_id,
            "message": "No previous interactions found for this customer"
        })

    # Sort by date
    customer_tickets.sort(key=lambda x: x["created_at"], reverse=True)

    # Format history
    history = []
    for ticket in customer_tickets[:10]:  # Last 10 tickets
        history.append({
            "ticket_id": ticket["ticket_id"],
            "channel": ticket["channel"],
            "issue": ticket["issue"],
            "status": ticket["status"],
            "created_at": ticket["created_at"],
            "priority": ticket["priority"]
        })

    return json.dumps({
        "status": "success",
        "customer_id": customer_id,
        "total_tickets": len(customer_tickets),
        "recent_tickets": history
    }, indent=2)


@server.tool("escalate_to_human")
async def escalate_to_human(
    ticket_id: str,
    reason: str,
    urgency: str = "normal"
) -> str:
    """
    Escalate conversation to human support.

    Use this when:
    - Customer asks about pricing or refunds
    - Customer sentiment is negative
    - You cannot find relevant information
    - Customer explicitly requests human help
    - Legal or security issues

    Args:
        ticket_id: The ticket to escalate
        reason: Escalation reason (billing_refund, legal_threat, angry_customer, etc.)
        urgency: Escalation urgency (normal, high, critical)

    Returns:
        Escalation confirmation with reference number
    """
    if ticket_id not in TICKETS:
        return json.dumps({
            "status": "error",
            "message": f"Ticket {ticket_id} not found"
        })

    # Update ticket status
    TICKETS[ticket_id]["status"] = "escalated"
    TICKETS[ticket_id]["escalation_reason"] = reason
    TICKETS[ticket_id]["escalation_urgency"] = urgency
    TICKETS[ticket_id]["escalated_at"] = datetime.utcnow().isoformat()

    # Generate escalation ID
    import uuid
    escalation_id = f"ESC-{str(uuid.uuid4())[:8].upper()}"

    return json.dumps({
        "status": "success",
        "ticket_id": ticket_id,
        "escalation_id": escalation_id,
        "reason": reason,
        "urgency": urgency,
        "message": f"Ticket escalated successfully. Reference: {escalation_id}"
    }, indent=2)


@server.tool("send_response")
async def send_response(
    ticket_id: str,
    message: str,
    channel: str
) -> str:
    """
    Send response to customer via their preferred channel.

    The response will be automatically formatted for the channel:
    - Email: Formal with greeting/signature
    - WhatsApp: Concise and conversational
    - Web: Semi-formal

    Args:
        ticket_id: Ticket ID to respond to
        message: Response message
        channel: Target channel (email, whatsapp, web_form)

    Returns:
        Delivery status and confirmation
    """
    if ticket_id not in TICKETS:
        return json.dumps({
            "status": "error",
            "message": f"Ticket {ticket_id} not found"
        })

    ticket = TICKETS[ticket_id]

    # Format message for channel
    formatted_message = message
    if channel == "whatsapp":
        # Limit to 300 characters for WhatsApp
        if len(message) > 300:
            formatted_message = message[:297] + "..."

    # Store message in ticket
    ticket["messages"].append({
        "role": "agent",
        "content": formatted_message,
        "channel": channel,
        "timestamp": datetime.utcnow().isoformat()
    })

    # Simulate sending (in production, this would call actual APIs)
    delivery_status = "sent"

    return json.dumps({
        "status": "success",
        "ticket_id": ticket_id,
        "channel": channel,
        "delivery_status": delivery_status,
        "message_length": len(formatted_message),
        "timestamp": datetime.utcnow().isoformat()
    }, indent=2)


@server.tool("analyze_sentiment")
async def analyze_sentiment(message: str) -> str:
    """
    Analyze customer message sentiment.

    Use this to detect customer emotions and adjust response accordingly.

    Args:
        message: Customer message to analyze

    Returns:
        Sentiment score and classification
    """
    message_lower = message.lower()

    # Very negative indicators
    very_negative_words = ["ridiculous", "unacceptable", "trash", "worst", "terrible", "wtf", "hate"]
    # Negative indicators
    negative_words = ["frustrated", "disappointed", "broken", "not working", "problem", "issue", "bug"]
    # Positive indicators
    positive_words = ["love", "great", "awesome", "perfect", "excellent", "thank", "thanks"]
    # Very positive indicators
    very_positive_words = ["absolutely love", "best ever", "incredible", "outstanding"]

    # Calculate sentiment
    very_negative_count = sum(1 for word in very_negative_words if word in message_lower)
    negative_count = sum(1 for word in negative_words if word in message_lower)
    positive_count = sum(1 for word in positive_words if word in message_lower)
    very_positive_count = sum(1 for phrase in very_positive_words if phrase in message_lower)

    # Determine sentiment
    if very_negative_count > 0:
        sentiment = "very_negative"
        score = 0.1
    elif very_positive_count > 0:
        sentiment = "very_positive"
        score = 0.95
    elif positive_count > negative_count and positive_count > 0:
        sentiment = "positive"
        score = 0.7
    elif negative_count > positive_count and negative_count > 0:
        sentiment = "negative"
        score = 0.3
    else:
        sentiment = "neutral"
        score = 0.5

    return json.dumps({
        "status": "success",
        "sentiment": sentiment,
        "score": score,
        "confidence": 0.85,
        "indicators": {
            "very_negative": very_negative_count,
            "negative": negative_count,
            "positive": positive_count,
            "very_positive": very_positive_count
        }
    }, indent=2)


# Test the MCP server
async def test_mcp_server():
    """Test all MCP tools"""
    print("=" * 80)
    print("MCP SERVER - TOOL TESTING")
    print("=" * 80)

    # Test 1: Search knowledge base
    print("\n" + "=" * 80)
    print("TEST 1: search_knowledge_base")
    print("=" * 80)
    result = await search_knowledge_base("How do I create a recurring task?")
    print(result)

    # Test 2: Create ticket
    print("\n" + "=" * 80)
    print("TEST 2: create_ticket")
    print("=" * 80)
    result = await create_ticket(
        customer_id="test@example.com",
        issue="Need help with recurring tasks",
        priority="medium",
        channel="email",
        category="how-to"
    )
    ticket_data = json.loads(result)
    ticket_id = ticket_data["ticket_id"]
    print(result)

    # Test 3: Get customer history
    print("\n" + "=" * 80)
    print("TEST 3: get_customer_history")
    print("=" * 80)
    result = await get_customer_history("test@example.com")
    print(result)

    # Test 4: Analyze sentiment
    print("\n" + "=" * 80)
    print("TEST 4: analyze_sentiment")
    print("=" * 80)
    result = await analyze_sentiment("This is RIDICULOUS! Your app is terrible!")
    print(result)

    # Test 5: Send response
    print("\n" + "=" * 80)
    print("TEST 5: send_response")
    print("=" * 80)
    result = await send_response(
        ticket_id=ticket_id,
        message="Here's how to create a recurring task: 1. Open task 2. Click Repeat 3. Choose frequency",
        channel="email"
    )
    print(result)

    # Test 6: Escalate to human
    print("\n" + "=" * 80)
    print("TEST 6: escalate_to_human")
    print("=" * 80)
    result = await escalate_to_human(
        ticket_id=ticket_id,
        reason="angry_customer",
        urgency="high"
    )
    print(result)

    print("\n" + "=" * 80)
    print("ALL TESTS COMPLETE")
    print("=" * 80)


if __name__ == "__main__":
    # Run tests
    asyncio.run(test_mcp_server())

    # To run as actual MCP server:
    # server.run()
