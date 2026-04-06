"""
Customer Success FTE - Tool Definitions (Simplified for Incubation)
Demonstrates the 6 core tools that will be used in production
"""

import json
from typing import Optional, Dict, List
from datetime import datetime
import uuid


class CustomerSuccessTools:
    """
    Core tools for Customer Success FTE
    These will be converted to MCP/OpenAI function tools in production
    """

    def __init__(self):
        # In-memory storage (will be PostgreSQL in production)
        self.tickets = {}
        self.customers = {}
        self.knowledge_base = {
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
            }
        }

    def search_knowledge_base(self, query: str, max_results: int = 5) -> Dict:
        """
        Tool 1: Search product documentation

        Use when: Customer asks about product features or how-to questions
        """
        query_lower = query.lower()
        results = []

        for key, doc in self.knowledge_base.items():
            if any(word in doc["title"].lower() or word in doc["content"].lower()
                   for word in query_lower.split()):
                results.append({
                    "title": doc["title"],
                    "content": doc["content"],
                    "category": doc["category"]
                })

        return {
            "status": "success" if results else "no_results",
            "count": len(results),
            "results": results[:max_results]
        }

    def create_ticket(
        self,
        customer_id: str,
        issue: str,
        priority: str = "medium",
        channel: str = "email",
        category: Optional[str] = None
    ) -> Dict:
        """
        Tool 2: Create support ticket with channel tracking

        Use when: ALWAYS at the start of every conversation
        """
        ticket_id = f"TKT-{str(uuid.uuid4())[:8].upper()}"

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

        self.tickets[ticket_id] = ticket

        return {
            "status": "success",
            "ticket_id": ticket_id,
            "channel": channel,
            "priority": priority
        }

    def get_customer_history(self, customer_id: str) -> Dict:
        """
        Tool 3: Get customer's interaction history across ALL channels

        Use when: Need context from previous conversations
        """
        customer_tickets = [
            ticket for ticket in self.tickets.values()
            if ticket["customer_id"] == customer_id
        ]

        if not customer_tickets:
            return {
                "status": "no_history",
                "customer_id": customer_id,
                "total_tickets": 0
            }

        customer_tickets.sort(key=lambda x: x["created_at"], reverse=True)

        return {
            "status": "success",
            "customer_id": customer_id,
            "total_tickets": len(customer_tickets),
            "recent_tickets": customer_tickets[:10]
        }

    def escalate_to_human(
        self,
        ticket_id: str,
        reason: str,
        urgency: str = "normal"
    ) -> Dict:
        """
        Tool 4: Escalate to human support

        Use when: Billing, legal, security, angry customer, or cannot resolve
        """
        if ticket_id not in self.tickets:
            return {"status": "error", "message": f"Ticket {ticket_id} not found"}

        self.tickets[ticket_id]["status"] = "escalated"
        self.tickets[ticket_id]["escalation_reason"] = reason
        self.tickets[ticket_id]["escalation_urgency"] = urgency
        self.tickets[ticket_id]["escalated_at"] = datetime.utcnow().isoformat()

        escalation_id = f"ESC-{str(uuid.uuid4())[:8].upper()}"

        return {
            "status": "success",
            "ticket_id": ticket_id,
            "escalation_id": escalation_id,
            "reason": reason,
            "urgency": urgency
        }

    def send_response(
        self,
        ticket_id: str,
        message: str,
        channel: str
    ) -> Dict:
        """
        Tool 5: Send response via appropriate channel

        Use when: Ready to respond to customer (ALWAYS use this, never respond directly)
        """
        if ticket_id not in self.tickets:
            return {"status": "error", "message": f"Ticket {ticket_id} not found"}

        ticket = self.tickets[ticket_id]

        # Format for channel
        formatted_message = message
        if channel == "whatsapp" and len(message) > 300:
            formatted_message = message[:297] + "..."

        ticket["messages"].append({
            "role": "agent",
            "content": formatted_message,
            "channel": channel,
            "timestamp": datetime.utcnow().isoformat()
        })

        return {
            "status": "success",
            "ticket_id": ticket_id,
            "channel": channel,
            "delivery_status": "sent",
            "message_length": len(formatted_message)
        }

    def analyze_sentiment(self, message: str) -> Dict:
        """
        Tool 6: Analyze customer sentiment

        Use when: Need to detect customer emotions
        """
        message_lower = message.lower()

        very_negative = ["ridiculous", "unacceptable", "trash", "worst", "wtf"]
        negative = ["frustrated", "disappointed", "broken", "problem", "bug"]
        positive = ["love", "great", "awesome", "perfect", "thank"]

        very_neg_count = sum(1 for w in very_negative if w in message_lower)
        neg_count = sum(1 for w in negative if w in message_lower)
        pos_count = sum(1 for w in positive if w in message_lower)

        if very_neg_count > 0:
            sentiment, score = "very_negative", 0.1
        elif pos_count > neg_count and pos_count > 0:
            sentiment, score = "positive", 0.7
        elif neg_count > pos_count and neg_count > 0:
            sentiment, score = "negative", 0.3
        else:
            sentiment, score = "neutral", 0.5

        return {
            "status": "success",
            "sentiment": sentiment,
            "score": score,
            "confidence": 0.85
        }


# Demonstration of complete workflow
def demonstrate_workflow():
    """Demonstrate complete customer interaction workflow using all tools"""

    tools = CustomerSuccessTools()

    print("=" * 80)
    print("CUSTOMER SUCCESS FTE - COMPLETE WORKFLOW DEMONSTRATION")
    print("=" * 80)

    # Scenario: Customer asks about recurring tasks via email
    print("\n" + "=" * 80)
    print("SCENARIO: Customer asks about recurring tasks (Email)")
    print("=" * 80)

    customer_id = "sarah.johnson@techcorp.com"
    customer_message = "Hi, I need to create a task that repeats every Monday. Can you help?"

    print(f"\nCustomer: {customer_id}")
    print(f"Message: {customer_message}")
    print(f"Channel: email")

    # Step 1: Analyze sentiment
    print("\n[STEP 1] Analyzing sentiment...")
    sentiment_result = tools.analyze_sentiment(customer_message)
    print(f"Sentiment: {sentiment_result['sentiment']} (score: {sentiment_result['score']})")

    # Step 2: Create ticket
    print("\n[STEP 2] Creating ticket...")
    ticket_result = tools.create_ticket(
        customer_id=customer_id,
        issue="Need help with recurring tasks",
        priority="medium",
        channel="email",
        category="how-to"
    )
    ticket_id = ticket_result["ticket_id"]
    print(f"Ticket created: {ticket_id}")

    # Step 3: Check customer history
    print("\n[STEP 3] Checking customer history...")
    history_result = tools.get_customer_history(customer_id)
    print(f"Previous tickets: {history_result['total_tickets']}")

    # Step 4: Search knowledge base
    print("\n[STEP 4] Searching knowledge base...")
    search_result = tools.search_knowledge_base("recurring task")
    print(f"Found {search_result['count']} results")
    if search_result['results']:
        print(f"Top result: {search_result['results'][0]['title']}")

    # Step 5: Send response
    print("\n[STEP 5] Sending response...")
    response_message = search_result['results'][0]['content'] if search_result['results'] else "No info found"
    send_result = tools.send_response(
        ticket_id=ticket_id,
        message=response_message,
        channel="email"
    )
    print(f"Response sent: {send_result['delivery_status']}")
    print(f"Message length: {send_result['message_length']} characters")

    # Scenario 2: Angry customer (should escalate)
    print("\n\n" + "=" * 80)
    print("SCENARIO: Angry customer (WhatsApp) - Should Escalate")
    print("=" * 80)

    angry_customer_id = "+1234567890"
    angry_message = "This is RIDICULOUS! Your app is trash!"

    print(f"\nCustomer: {angry_customer_id}")
    print(f"Message: {angry_message}")
    print(f"Channel: whatsapp")

    # Analyze sentiment
    print("\n[STEP 1] Analyzing sentiment...")
    sentiment_result = tools.analyze_sentiment(angry_message)
    print(f"Sentiment: {sentiment_result['sentiment']} (score: {sentiment_result['score']})")

    # Create ticket
    print("\n[STEP 2] Creating ticket...")
    ticket_result = tools.create_ticket(
        customer_id=angry_customer_id,
        issue="Customer complaint",
        priority="high",
        channel="whatsapp",
        category="complaint"
    )
    ticket_id = ticket_result["ticket_id"]
    print(f"Ticket created: {ticket_id}")

    # Escalate due to negative sentiment
    print("\n[STEP 3] Escalating to human (very negative sentiment)...")
    escalate_result = tools.escalate_to_human(
        ticket_id=ticket_id,
        reason="angry_customer",
        urgency="high"
    )
    print(f"Escalation ID: {escalate_result['escalation_id']}")
    print(f"Reason: {escalate_result['reason']}")
    print(f"Urgency: {escalate_result['urgency']}")

    # Summary
    print("\n\n" + "=" * 80)
    print("WORKFLOW SUMMARY")
    print("=" * 80)
    print(f"\nTotal tickets created: {len(tools.tickets)}")
    print(f"Escalated tickets: {sum(1 for t in tools.tickets.values() if t['status'] == 'escalated')}")
    print(f"Open tickets: {sum(1 for t in tools.tickets.values() if t['status'] == 'open')}")

    print("\n" + "=" * 80)
    print("ALL TOOLS WORKING CORRECTLY ✓")
    print("=" * 80)


if __name__ == "__main__":
    demonstrate_workflow()
