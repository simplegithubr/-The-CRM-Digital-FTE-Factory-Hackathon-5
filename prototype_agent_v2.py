"""
Customer Success FTE - Enhanced Prototype with Memory
Incubation Phase - Adding State Management
"""

import json
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from enum import Enum
from datetime import datetime
import uuid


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
class Message:
    """A single message in a conversation"""
    role: str  # 'customer' or 'agent'
    content: str
    channel: Channel
    timestamp: str
    sentiment: Optional[Sentiment] = None


@dataclass
class Conversation:
    """Conversation state with memory"""
    conversation_id: str
    customer_id: str
    customer_name: str
    channel: Channel
    messages: List[Message] = field(default_factory=list)
    topics_discussed: List[str] = field(default_factory=list)
    sentiment_history: List[Sentiment] = field(default_factory=list)
    resolution_status: str = "open"  # open, resolved, escalated
    escalation_reason: Optional[str] = None
    created_at: str = field(default_factory=lambda: datetime.utcnow().isoformat())


class ConversationMemory:
    """Manages conversation state across interactions"""

    def __init__(self):
        self.conversations: Dict[str, Conversation] = {}
        self.customer_conversations: Dict[str, List[str]] = {}  # customer_id -> [conversation_ids]

    def get_or_create_conversation(
        self,
        customer_id: str,
        customer_name: str,
        channel: Channel
    ) -> Conversation:
        """Get existing conversation or create new one"""

        # Check if customer has active conversations
        if customer_id in self.customer_conversations:
            # Get most recent conversation
            conv_ids = self.customer_conversations[customer_id]
            if conv_ids:
                latest_conv_id = conv_ids[-1]
                conv = self.conversations.get(latest_conv_id)
                if conv and conv.resolution_status == "open":
                    return conv

        # Create new conversation
        conv_id = str(uuid.uuid4())
        conversation = Conversation(
            conversation_id=conv_id,
            customer_id=customer_id,
            customer_name=customer_name,
            channel=channel
        )

        self.conversations[conv_id] = conversation

        if customer_id not in self.customer_conversations:
            self.customer_conversations[customer_id] = []
        self.customer_conversations[customer_id].append(conv_id)

        return conversation

    def add_message(
        self,
        conversation_id: str,
        role: str,
        content: str,
        channel: Channel,
        sentiment: Optional[Sentiment] = None
    ):
        """Add message to conversation"""
        if conversation_id in self.conversations:
            msg = Message(
                role=role,
                content=content,
                channel=channel,
                timestamp=datetime.utcnow().isoformat(),
                sentiment=sentiment
            )
            self.conversations[conversation_id].messages.append(msg)

            if sentiment:
                self.conversations[conversation_id].sentiment_history.append(sentiment)

    def get_customer_history(self, customer_id: str) -> List[Conversation]:
        """Get all conversations for a customer"""
        if customer_id not in self.customer_conversations:
            return []

        conv_ids = self.customer_conversations[customer_id]
        return [self.conversations[conv_id] for conv_id in conv_ids if conv_id in self.conversations]

    def update_conversation_status(
        self,
        conversation_id: str,
        status: str,
        escalation_reason: Optional[str] = None
    ):
        """Update conversation resolution status"""
        if conversation_id in self.conversations:
            self.conversations[conversation_id].resolution_status = status
            if escalation_reason:
                self.conversations[conversation_id].escalation_reason = escalation_reason


class EnhancedSentimentAnalyzer:
    """Enhanced sentiment analysis with feedback detection"""

    @staticmethod
    def analyze(message: str) -> tuple[Sentiment, bool]:
        """Analyze message sentiment and detect if it's feedback"""
        message_lower = message.lower()

        # Check if it's feedback (not a question)
        is_feedback = False
        feedback_indicators = [
            "love", "thank", "thanks", "great", "awesome", "perfect",
            "excellent", "appreciate", "helpful", "amazing"
        ]

        # If message has feedback words but no question marks or "how", "what", "can", "do"
        has_feedback_words = any(word in message_lower for word in feedback_indicators)
        has_question_words = any(word in message_lower for word in ["how", "what", "can", "do", "is", "are", "?"])

        if has_feedback_words and not has_question_words:
            is_feedback = True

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
            return Sentiment.VERY_NEGATIVE, is_feedback

        # Check for very positive
        if any(phrase in message_lower for phrase in very_positive_words):
            return Sentiment.VERY_POSITIVE, is_feedback

        # Count positive and negative words
        positive_count = sum(1 for word in positive_words if word in message_lower)
        negative_count = sum(1 for word in negative_words if word in message_lower)

        if positive_count > negative_count and positive_count > 0:
            return Sentiment.POSITIVE, is_feedback
        elif negative_count > positive_count and negative_count > 0:
            return Sentiment.NEGATIVE, is_feedback
        else:
            return Sentiment.NEUTRAL, is_feedback


class EnhancedCustomerSuccessAgent:
    """Enhanced agent with conversation memory"""

    def __init__(self):
        from prototype_agent import KnowledgeBase, EscalationDecider, ResponseFormatter
        self.knowledge_base = KnowledgeBase()
        self.sentiment_analyzer = EnhancedSentimentAnalyzer()
        self.escalation_decider = EscalationDecider()
        self.response_formatter = ResponseFormatter()
        self.memory = ConversationMemory()

    def handle_message(
        self,
        customer_id: str,
        customer_name: str,
        message: str,
        channel: Channel,
        subject: Optional[str] = None
    ) -> Dict:
        """Process customer message with conversation memory"""

        # Get or create conversation
        conversation = self.memory.get_or_create_conversation(
            customer_id, customer_name, channel
        )

        print(f"[DEBUG] Conversation ID: {conversation.conversation_id}")
        print(f"[DEBUG] Previous messages: {len(conversation.messages)}")

        # Analyze sentiment and detect feedback
        sentiment, is_feedback = self.sentiment_analyzer.analyze(message)
        print(f"[DEBUG] Sentiment: {sentiment.value}, Is Feedback: {is_feedback}")

        # Add customer message to conversation
        self.memory.add_message(
            conversation.conversation_id,
            role="customer",
            content=message,
            channel=channel,
            sentiment=sentiment
        )

        # Handle positive feedback
        if is_feedback and sentiment in [Sentiment.POSITIVE, Sentiment.VERY_POSITIVE]:
            print("[DEBUG] Detected positive feedback - acknowledging")
            response_text = self._generate_feedback_response(sentiment, channel)
            formatted = self.response_formatter.format_for_channel(
                response_text, channel, customer_name
            )

            # Add agent response to conversation
            self.memory.add_message(
                conversation.conversation_id,
                role="agent",
                content=formatted,
                channel=channel
            )

            # Mark as resolved
            self.memory.update_conversation_status(conversation.conversation_id, "resolved")

            return {
                "conversation_id": conversation.conversation_id,
                "message": formatted,
                "should_escalate": False,
                "sentiment": sentiment.value,
                "resolution_status": "resolved"
            }

        # Check for escalation
        from prototype_agent import CustomerMessage
        temp_msg = CustomerMessage(
            channel=channel,
            customer_id=customer_id,
            customer_name=customer_name,
            message=message,
            subject=subject
        )

        should_escalate, escalation_reason = self.escalation_decider.should_escalate(
            temp_msg, sentiment
        )

        if should_escalate:
            print(f"[DEBUG] Escalating: {escalation_reason}")
            escalation_message = self._generate_escalation_message(channel, escalation_reason)
            formatted = self.response_formatter.format_for_channel(
                escalation_message, channel, customer_name
            )

            # Add to conversation and update status
            self.memory.add_message(
                conversation.conversation_id,
                role="agent",
                content=formatted,
                channel=channel
            )
            self.memory.update_conversation_status(
                conversation.conversation_id, "escalated", escalation_reason
            )

            return {
                "conversation_id": conversation.conversation_id,
                "message": formatted,
                "should_escalate": True,
                "escalation_reason": escalation_reason,
                "sentiment": sentiment.value,
                "resolution_status": "escalated"
            }

        # Search knowledge base
        search_results = self.knowledge_base.search(message)
        print(f"[DEBUG] Found {len(search_results)} knowledge base results")

        if not search_results:
            print("[DEBUG] No knowledge base results, escalating")
            no_results_message = "I couldn't find specific information about that. Let me connect you with our support team."
            formatted = self.response_formatter.format_for_channel(
                no_results_message, channel, customer_name
            )

            self.memory.add_message(
                conversation.conversation_id,
                role="agent",
                content=formatted,
                channel=channel
            )
            self.memory.update_conversation_status(
                conversation.conversation_id, "escalated", "cannot_resolve"
            )

            return {
                "conversation_id": conversation.conversation_id,
                "message": formatted,
                "should_escalate": True,
                "escalation_reason": "cannot_resolve",
                "sentiment": sentiment.value,
                "resolution_status": "escalated"
            }

        # Generate response
        response_text = self._generate_response_from_kb(search_results, channel)
        formatted = self.response_formatter.format_for_channel(
            response_text, channel, customer_name
        )

        # Add to conversation
        self.memory.add_message(
            conversation.conversation_id,
            role="agent",
            content=formatted,
            channel=channel
        )

        # Track topics
        for result in search_results:
            if result["title"] not in conversation.topics_discussed:
                conversation.topics_discussed.append(result["title"])

        return {
            "conversation_id": conversation.conversation_id,
            "message": formatted,
            "should_escalate": False,
            "sentiment": sentiment.value,
            "sources_used": [r["title"] for r in search_results],
            "resolution_status": "open"
        }

    def _generate_response_from_kb(self, results: List[Dict], channel: Channel) -> str:
        """Generate response from knowledge base results"""
        if not results:
            return "I couldn't find information about that."

        top_result = results[0]

        if channel == Channel.WHATSAPP:
            content = top_result["content"]
            if ":" in content:
                steps = content.split("\n")
                numbered_steps = [s for s in steps if s.strip() and s.strip()[0].isdigit()]
                if numbered_steps:
                    return "\n".join(numbered_steps[:4])
            return content[:200]

        elif channel == Channel.EMAIL:
            intro = f"Thanks for reaching out about {top_result['title'].lower()}.\n\n"
            return intro + top_result["content"]

        else:  # WEB_FORM
            return top_result["content"]

    def _generate_escalation_message(self, channel: Channel, reason: str) -> str:
        """Generate escalation message"""
        reason_messages = {
            "explicit_request": "I'm connecting you with a human support specialist.",
            "billing_refund": "I'm escalating your billing inquiry to our billing team. They'll reach out within 2 hours.",
            "legal_threat": "I'm escalating this to our legal team.",
            "security_breach": "This is a security issue. Escalating to our security team immediately.",
            "data_loss": "This is critical. Escalating to our technical team for immediate investigation.",
            "pricing_inquiry": "I'm connecting you with our sales team who can discuss pricing.",
            "vip_customer": "I'm connecting you with our enterprise team.",
            "angry_customer": "I understand your frustration. Connecting you with a senior specialist.",
            "cannot_resolve": "I'm connecting you with our support team who can help better."
        }

        message = reason_messages.get(reason, "I'm escalating this to our support team.")

        if channel == Channel.WHATSAPP:
            return message
        else:
            return message + "\n\nYour ticket reference will be provided shortly."

    def _generate_feedback_response(self, sentiment: Sentiment, channel: Channel) -> str:
        """Generate response for positive feedback"""
        if channel == Channel.WHATSAPP:
            return "Thank you! So glad you're enjoying it! Let us know if you need anything."
        elif sentiment == Sentiment.VERY_POSITIVE:
            return "Thank you so much for the wonderful feedback! We're thrilled you're loving TechFlow. Your support means a lot to our team. Please don't hesitate to reach out if you need anything!"
        else:
            return "Thank you for the positive feedback! We're glad you're enjoying TechFlow. Let us know if you need any help!"


# Test with conversation memory
if __name__ == "__main__":
    agent = EnhancedCustomerSuccessAgent()

    print("=" * 80)
    print("ENHANCED CUSTOMER SUCCESS FTE - WITH MEMORY")
    print("=" * 80)

    # Test conversation continuity
    customer_id = "test@example.com"
    customer_name = "Test User"

    # Message 1: Initial question
    print("\n" + "=" * 80)
    print("MESSAGE 1: Initial Question")
    print("=" * 80)
    response1 = agent.handle_message(
        customer_id=customer_id,
        customer_name=customer_name,
        message="How do I create a recurring task?",
        channel=Channel.EMAIL
    )
    print(f"Conversation ID: {response1['conversation_id']}")
    print(f"Response:\n{response1['message']}\n")

    # Message 2: Follow-up in same conversation
    print("\n" + "=" * 80)
    print("MESSAGE 2: Follow-up Question")
    print("=" * 80)
    response2 = agent.handle_message(
        customer_id=customer_id,
        customer_name=customer_name,
        message="Thanks! Can I also invite team members?",
        channel=Channel.EMAIL
    )
    print(f"Conversation ID: {response2['conversation_id']}")
    print(f"Same conversation: {response1['conversation_id'] == response2['conversation_id']}")
    print(f"Response:\n{response2['message']}\n")

    # Message 3: Positive feedback (WhatsApp)
    print("\n" + "=" * 80)
    print("MESSAGE 3: Positive Feedback (WhatsApp)")
    print("=" * 80)
    response3 = agent.handle_message(
        customer_id="+1234567890",
        customer_name="Happy Customer",
        message="love the new update! 😍 gantt charts are amazing",
        channel=Channel.WHATSAPP
    )
    print(f"Should Escalate: {response3['should_escalate']}")
    print(f"Resolution Status: {response3['resolution_status']}")
    print(f"Response:\n{response3['message']}\n")

    # Check customer history
    print("\n" + "=" * 80)
    print("CUSTOMER HISTORY")
    print("=" * 80)
    history = agent.memory.get_customer_history(customer_id)
    print(f"Total conversations: {len(history)}")
    for conv in history:
        print(f"\nConversation {conv.conversation_id}:")
        print(f"  Channel: {conv.channel.value}")
        print(f"  Messages: {len(conv.messages)}")
        print(f"  Topics: {', '.join(conv.topics_discussed)}")
        print(f"  Status: {conv.resolution_status}")
