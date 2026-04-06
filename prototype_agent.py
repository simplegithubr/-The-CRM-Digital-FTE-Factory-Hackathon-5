"""
Customer Success FTE - Prototype
Incubation Phase - Core Interaction Loop
"""

import json
from typing import Dict, List, Optional
from dataclasses import dataclass
from enum import Enum


class Channel(Enum):
    """Communication channels"""
    EMAIL = "email"
    WHATSAPP = "whatsapp"
    WEB_FORM = "web_form"


class Sentiment(Enum):
    """Customer sentiment levels"""
    VERY_POSITIVE = "very_positive"
    POSITIVE = "positive"
    NEUTRAL = "neutral"
    NEGATIVE = "negative"
    VERY_NEGATIVE = "very_negative"


@dataclass
class CustomerMessage:
    """Incoming customer message"""
    channel: Channel
    customer_id: str
    customer_name: str
    message: str
    subject: Optional[str] = None
    priority: str = "medium"


@dataclass
class AgentResponse:
    """Agent's response to customer"""
    message: str
    should_escalate: bool
    escalation_reason: Optional[str] = None
    sentiment: Sentiment = Sentiment.NEUTRAL
    sources_used: List[str] = None


class KnowledgeBase:
    """Simple knowledge base for product documentation"""

    def __init__(self):
        # Load product docs (simplified for prototype)
        self.docs = {
            "recurring_tasks": {
                "title": "Creating Recurring Tasks",
                "content": """To create a recurring task:
1. Open the task
2. Click 'Add Task' button
3. Enter task title
4. Click 'Repeat' in task settings
5. Choose frequency: Daily, Weekly, Monthly, Custom
6. Set end date or number of occurrences
7. Click 'Save'

Keyboard shortcut: Press 'T' to quickly add a task."""
            },
            "password_reset": {
                "title": "Password Reset",
                "content": """To reset your password:
1. Go to login page
2. Click 'Forgot Password?'
3. Enter your email address
4. Check email for reset link (expires in 1 hour)
5. Click link and create new password
6. Password must be at least 8 characters

If you don't receive the email, check spam folder."""
            },
            "mobile_sync": {
                "title": "Mobile App Syncing",
                "content": """If tasks aren't syncing:
1. Open TechFlow app on your phone
2. Go to Settings → Sync
3. Make sure 'Auto-sync' is enabled
4. Pull down to refresh
5. If still not working, log out and log back in

Note: Sync may take a few seconds. Check your internet connection."""
            },
            "invite_team": {
                "title": "Inviting Team Members",
                "content": """To invite team members:
1. Click your profile icon
2. Select 'Team Settings'
3. Click 'Invite Members'
4. Enter email addresses (comma-separated for multiple)
5. Choose their role (Admin, Member, Viewer)
6. Click 'Send Invitations'

They'll receive an email with a link to join."""
            },
            "export_timesheet": {
                "title": "Exporting Timesheet Data",
                "content": """To export timesheets:
1. Navigate to 'Reports' → 'Timesheets'
2. Filter by user, project, or date range
3. Click 'Export' button
4. Choose format: CSV or PDF
5. Click 'Download'

CSV files can be opened in Excel. PDF is formatted for printing."""
            },
            "slack_integration": {
                "title": "Slack Integration",
                "content": """To set up Slack integration:
1. Go to Settings → Integrations
2. Click 'Connect Slack'
3. Authorize TechFlow app
4. Choose Slack channel for notifications

If not working:
- Disconnect and reconnect
- Check Slack app permissions
- Verify channel is not archived"""
            },
            "api_rate_limit": {
                "title": "API Rate Limits",
                "content": """API rate limits:
- Standard: 1000 requests per hour
- Enterprise: Custom limits available

Rate limit headers included in responses:
- X-RateLimit-Limit
- X-RateLimit-Remaining
- X-RateLimit-Reset

Contact sales for higher limits."""
            },
            "keyboard_shortcuts": {
                "title": "Keyboard Shortcuts",
                "content": """Common keyboard shortcuts:
- T: Create new task
- P: Create new project
- S: Search
- ?: Show all shortcuts
- Esc: Close modal
- Ctrl/Cmd + Enter: Save and close
- Ctrl/Cmd + K: Quick command palette"""
            },
            "offline_mode": {
                "title": "Offline Mode",
                "content": """TechFlow mobile app supports offline mode:
- Changes are saved locally
- Auto-sync when connection restored
- Conflict resolution if needed

Desktop version requires internet connection."""
            },
            "notification_settings": {
                "title": "Notification Settings",
                "content": """To adjust notifications:
1. Settings → Notifications
2. Choose notification types:
   - Tasks assigned to you
   - Task comments
   - Project updates
   - @mentions
3. Select delivery method: Email, Push, or Both
4. Save changes

You can also set per-task notifications."""
            }
        }

    def search(self, query: str) -> List[Dict]:
        """Simple keyword search (will be replaced with semantic search in production)"""
        query_lower = query.lower()
        results = []

        # Simple keyword matching
        keywords_map = {
            "recurring": ["recurring_tasks"],
            "repeat": ["recurring_tasks"],
            "password": ["password_reset"],
            "forgot": ["password_reset"],
            "reset": ["password_reset"],
            "sync": ["mobile_sync"],
            "syncing": ["mobile_sync"],
            "mobile": ["mobile_sync"],
            "invite": ["invite_team"],
            "team": ["invite_team"],
            "members": ["invite_team"],
            "export": ["export_timesheet"],
            "timesheet": ["export_timesheet"],
            "slack": ["slack_integration"],
            "integration": ["slack_integration"],
            "api": ["api_rate_limit"],
            "rate limit": ["api_rate_limit"],
            "shortcuts": ["keyboard_shortcuts"],
            "keyboard": ["keyboard_shortcuts"],
            "offline": ["offline_mode"],
            "notification": ["notification_settings"],
            "notifications": ["notification_settings"]
        }

        # Find matching docs
        matched_keys = set()
        for keyword, doc_keys in keywords_map.items():
            if keyword in query_lower:
                matched_keys.update(doc_keys)

        # Return matched docs
        for key in matched_keys:
            if key in self.docs:
                results.append({
                    "title": self.docs[key]["title"],
                    "content": self.docs[key]["content"],
                    "relevance": 0.9  # Simplified relevance score
                })

        return results[:3]  # Return top 3 results


class SentimentAnalyzer:
    """Simple sentiment analysis"""

    @staticmethod
    def analyze(message: str) -> Sentiment:
        """Analyze message sentiment"""
        message_lower = message.lower()

        # Very negative indicators
        very_negative_words = [
            "ridiculous", "unacceptable", "trash", "worst", "terrible",
            "wtf", "hate", "awful", "useless", "garbage", "lawyer"
        ]

        # Negative indicators
        negative_words = [
            "frustrated", "disappointed", "broken", "not working",
            "problem", "issue", "bug", "error", "failed", "wrong"
        ]

        # Positive indicators
        positive_words = [
            "love", "great", "awesome", "perfect", "excellent",
            "thank", "thanks", "helpful", "amazing", "fantastic"
        ]

        # Very positive indicators
        very_positive_words = [
            "absolutely love", "best ever", "incredible", "outstanding"
        ]

        # Check for very negative
        if any(word in message_lower for word in very_negative_words):
            return Sentiment.VERY_NEGATIVE

        # Check for very positive
        if any(phrase in message_lower for phrase in very_positive_words):
            return Sentiment.VERY_POSITIVE

        # Count positive and negative words
        positive_count = sum(1 for word in positive_words if word in message_lower)
        negative_count = sum(1 for word in negative_words if word in message_lower)

        if positive_count > negative_count and positive_count > 0:
            return Sentiment.POSITIVE
        elif negative_count > positive_count and negative_count > 0:
            return Sentiment.NEGATIVE
        else:
            return Sentiment.NEUTRAL


class EscalationDecider:
    """Decides when to escalate to human"""

    @staticmethod
    def should_escalate(message: CustomerMessage, sentiment: Sentiment) -> tuple[bool, Optional[str]]:
        """Check if message should be escalated"""
        message_lower = message.message.lower()

        # Explicit human requests
        human_keywords = ["human", "agent", "representative", "manager", "person"]
        if any(keyword in message_lower for keyword in human_keywords):
            return True, "explicit_request"

        # Billing and refunds
        billing_keywords = ["refund", "charged twice", "billing", "cancel subscription",
                           "payment failed", "invoice"]
        if any(keyword in message_lower for keyword in billing_keywords):
            return True, "billing_refund"

        # Legal threats
        legal_keywords = ["lawyer", "legal", "sue", "gdpr", "attorney", "counsel"]
        if any(keyword in message_lower for keyword in legal_keywords):
            return True, "legal_threat"

        # Security issues
        security_keywords = ["hacked", "unauthorized", "breach", "compromised", "suspicious login"]
        if any(keyword in message_lower for keyword in security_keywords):
            return True, "security_breach"

        # Data loss
        data_loss_keywords = ["data is gone", "disappeared", "lost all", "data vanished"]
        if any(keyword in message_lower for keyword in data_loss_keywords):
            return True, "data_loss"

        # Pricing inquiries
        pricing_keywords = ["how much", "pricing", "price", "cost", "discount"]
        if any(keyword in message_lower for keyword in pricing_keywords):
            return True, "pricing_inquiry"

        # VIP/Enterprise
        if "enterprise" in message_lower or "500" in message.message:
            return True, "vip_customer"

        # Very negative sentiment
        if sentiment == Sentiment.VERY_NEGATIVE:
            return True, "angry_customer"

        return False, None


class ResponseFormatter:
    """Formats responses based on channel"""

    @staticmethod
    def format_for_channel(response: str, channel: Channel, customer_name: str = None) -> str:
        """Format response appropriately for channel"""

        if channel == Channel.EMAIL:
            # Email: Formal with greeting and signature
            greeting = f"Hi {customer_name}," if customer_name else "Hi there,"
            signature = "\n\nBest regards,\nTechFlow Support Team"
            return f"{greeting}\n\n{response}{signature}"

        elif channel == Channel.WHATSAPP:
            # WhatsApp: Concise, no formal greeting
            # Limit to ~50 words
            words = response.split()
            if len(words) > 50:
                response = " ".join(words[:50]) + "..."
            return response

        elif channel == Channel.WEB_FORM:
            # Web Form: Semi-formal
            greeting = "Hi there,"
            closing = "\n\nFeel free to reply if you have any questions!"
            return f"{greeting}\n\n{response}{closing}"

        return response


class CustomerSuccessAgent:
    """Main agent that handles customer inquiries"""

    def __init__(self):
        self.knowledge_base = KnowledgeBase()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.escalation_decider = EscalationDecider()
        self.response_formatter = ResponseFormatter()

    def handle_message(self, customer_message: CustomerMessage) -> AgentResponse:
        """Process customer message and generate response"""

        # Step 1: Analyze sentiment
        sentiment = self.sentiment_analyzer.analyze(customer_message.message)
        print(f"[DEBUG] Sentiment: {sentiment.value}")

        # Step 2: Check if escalation needed
        should_escalate, escalation_reason = self.escalation_decider.should_escalate(
            customer_message, sentiment
        )

        if should_escalate:
            print(f"[DEBUG] Escalating: {escalation_reason}")
            escalation_message = self._generate_escalation_message(
                customer_message.channel, escalation_reason
            )
            formatted = self.response_formatter.format_for_channel(
                escalation_message,
                customer_message.channel,
                customer_message.customer_name
            )
            return AgentResponse(
                message=formatted,
                should_escalate=True,
                escalation_reason=escalation_reason,
                sentiment=sentiment
            )

        # Step 3: Search knowledge base
        search_results = self.knowledge_base.search(customer_message.message)
        print(f"[DEBUG] Found {len(search_results)} knowledge base results")

        if not search_results:
            # No results found - escalate
            print("[DEBUG] No knowledge base results, escalating")
            no_results_message = "I couldn't find specific information about that in our documentation. Let me connect you with our support team who can help you better."
            formatted = self.response_formatter.format_for_channel(
                no_results_message,
                customer_message.channel,
                customer_message.customer_name
            )
            return AgentResponse(
                message=formatted,
                should_escalate=True,
                escalation_reason="cannot_resolve",
                sentiment=sentiment
            )

        # Step 4: Generate response from knowledge base
        response_text = self._generate_response_from_kb(
            search_results,
            customer_message.channel
        )

        # Step 5: Format for channel
        formatted_response = self.response_formatter.format_for_channel(
            response_text,
            customer_message.channel,
            customer_message.customer_name
        )

        return AgentResponse(
            message=formatted_response,
            should_escalate=False,
            sentiment=sentiment,
            sources_used=[r["title"] for r in search_results]
        )

    def _generate_response_from_kb(self, results: List[Dict], channel: Channel) -> str:
        """Generate response from knowledge base results"""
        if not results:
            return "I couldn't find information about that."

        # Use the top result
        top_result = results[0]

        if channel == Channel.WHATSAPP:
            # WhatsApp: Very concise
            content = top_result["content"]
            # Extract just the steps if present
            if ":" in content:
                steps = content.split("\n")
                numbered_steps = [s for s in steps if s.strip() and s.strip()[0].isdigit()]
                if numbered_steps:
                    return "\n".join(numbered_steps[:4])  # Max 4 steps
            return content[:200]  # Fallback: first 200 chars

        elif channel == Channel.EMAIL:
            # Email: Detailed
            intro = f"Thanks for reaching out about {top_result['title'].lower()}.\n\n"
            return intro + top_result["content"]

        else:  # WEB_FORM
            # Web Form: Balanced
            return top_result["content"]

    def _generate_escalation_message(self, channel: Channel, reason: str) -> str:
        """Generate appropriate escalation message"""

        reason_messages = {
            "explicit_request": "I'm connecting you with a human support specialist who can assist you.",
            "billing_refund": "I'm escalating your billing inquiry to our billing team. They'll reach out within 2 hours.",
            "legal_threat": "I'm escalating this to our legal team for proper handling.",
            "security_breach": "This is a security issue. I'm escalating to our security team immediately.",
            "data_loss": "This is a critical issue. I'm escalating to our technical team for immediate investigation.",
            "pricing_inquiry": "I'm connecting you with our sales team who can discuss pricing options.",
            "vip_customer": "I'm connecting you with our enterprise team who can assist with your needs.",
            "angry_customer": "I understand your frustration. Let me connect you with a senior support specialist.",
            "cannot_resolve": "I'm connecting you with our support team who can help you better."
        }

        message = reason_messages.get(reason, "I'm escalating this to our support team.")

        if channel == Channel.WHATSAPP:
            return message  # Keep it short
        else:
            return message + "\n\nYour ticket reference will be provided shortly."


# Test the prototype
if __name__ == "__main__":
    agent = CustomerSuccessAgent()

    # Test cases from sample tickets
    test_messages = [
        # Test 1: Simple how-to (Email)
        CustomerMessage(
            channel=Channel.EMAIL,
            customer_id="sarah.johnson@techcorp.com",
            customer_name="Sarah Johnson",
            message="Hi, I need to create a task that repeats every Monday for our weekly team meeting. I can't figure out how to set this up. Can you help?",
            subject="How do I create a recurring task?"
        ),

        # Test 2: Password reset (WhatsApp)
        CustomerMessage(
            channel=Channel.WHATSAPP,
            customer_id="+14155551234",
            customer_name="Mike Chen",
            message="forgot password help"
        ),

        # Test 3: Billing issue - should escalate (Web Form)
        CustomerMessage(
            channel=Channel.WEB_FORM,
            customer_id="alex.rivera@startup.io",
            customer_name="Alex Rivera",
            message="I was charged twice this month for my Professional plan. I need a refund.",
            subject="Billing issue - charged twice"
        ),

        # Test 4: Angry customer - should escalate (Email)
        CustomerMessage(
            channel=Channel.EMAIL,
            customer_id="maria.garcia@nonprofit.org",
            customer_name="Maria Garcia",
            message="This is the THIRD time I'm contacting you about the same bug. This is completely unacceptable!",
            subject="This is RIDICULOUS"
        ),

        # Test 5: Positive feedback (WhatsApp)
        CustomerMessage(
            channel=Channel.WHATSAPP,
            customer_id="+61412345678",
            customer_name="Emma Thompson",
            message="love the new update! 😍 gantt charts are amazing"
        ),
    ]

    print("=" * 80)
    print("CUSTOMER SUCCESS FTE - PROTOTYPE TEST")
    print("=" * 80)

    for i, msg in enumerate(test_messages, 1):
        print(f"\n{'='*80}")
        print(f"TEST {i}: {msg.channel.value.upper()}")
        print(f"{'='*80}")
        print(f"Customer: {msg.customer_name}")
        # Handle emojis in message display
        try:
            print(f"Message: {msg.message[:100]}...")
        except UnicodeEncodeError:
            print(f"Message: {msg.message.encode('ascii', 'ignore').decode()[:100]}...")
        print(f"\n{'-'*80}")

        response = agent.handle_message(msg)

        print(f"Sentiment: {response.sentiment.value}")
        print(f"Should Escalate: {response.should_escalate}")
        if response.should_escalate:
            print(f"Escalation Reason: {response.escalation_reason}")
        if response.sources_used:
            print(f"Sources Used: {', '.join(response.sources_used)}")
        print(f"\n{'-'*80}")
        print("RESPONSE:")
        print(f"{'-'*80}")
        print(response.message)
        print(f"{'='*80}\n")
