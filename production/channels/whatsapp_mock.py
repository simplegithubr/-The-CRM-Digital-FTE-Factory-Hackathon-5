"""
Mock WhatsApp Handler for Demo/Testing
Simulates WhatsApp functionality without real Twilio credentials
"""

from typing import Dict
from datetime import datetime


class MockWhatsAppHandler:
    """Mock WhatsApp handler for demo purposes"""

    def __init__(self):
        self.sent_messages = []
        print("[WhatsApp Mock] Handler initialized (DEMO MODE)")

    def send_message(self, to: str, body: str) -> Dict:
        """
        Simulate sending WhatsApp message

        Args:
            to: Recipient phone number
            body: Message text

        Returns:
            Dict with simulated status
        """
        # Ensure 'to' number has whatsapp: prefix
        if not to.startswith('whatsapp:'):
            to = f'whatsapp:{to}'

        # WhatsApp has 1600 character limit
        if len(body) > 1600:
            body = body[:1597] + "..."

        # Simulate message sending
        message_sid = f"SM{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"

        message_data = {
            'status': 'sent',
            'message_sid': message_sid,
            'to': to,
            'body': body,
            'timestamp': datetime.utcnow().isoformat(),
            'mock': True
        }

        self.sent_messages.append(message_data)

        print(f"[WhatsApp Mock] Message 'sent' to {to}")
        print(f"[WhatsApp Mock] Body: {body[:100]}...")
        print(f"[WhatsApp Mock] SID: {message_sid}")

        return message_data

    def validate_webhook(self, url: str, params: Dict, signature: str) -> bool:
        """
        Mock webhook validation (always returns True in demo mode)
        """
        print("[WhatsApp Mock] Webhook validation (always valid in demo)")
        return True

    def parse_incoming_message(self, webhook_data: Dict) -> Dict:
        """
        Parse incoming WhatsApp message from webhook data

        Args:
            webhook_data: POST data from webhook

        Returns:
            Parsed message data
        """
        try:
            message_sid = webhook_data.get('MessageSid', f"SM{datetime.utcnow().strftime('%Y%m%d%H%M%S')}")
            from_number = webhook_data.get('From', '').replace('whatsapp:', '')
            to_number = webhook_data.get('To', '').replace('whatsapp:', '')
            body = webhook_data.get('Body', '')
            profile_name = webhook_data.get('ProfileName', 'Demo User')

            return {
                'message_sid': message_sid,
                'from': from_number,
                'to': to_number,
                'body': body,
                'profile_name': profile_name,
                'num_media': 0,
                'timestamp': datetime.utcnow().isoformat(),
                'channel': 'whatsapp',
                'mock': True
            }

        except Exception as e:
            print(f"[WhatsApp Mock] Error parsing message: {e}")
            return {'error': str(e)}

    def format_response_for_whatsapp(self, text: str) -> str:
        """
        Format response text for WhatsApp (concise, under 300 chars preferred)
        """
        if len(text) <= 300:
            return text

        # If longer, try to truncate at sentence boundary
        sentences = text.split('. ')
        result = ""

        for sentence in sentences:
            if len(result) + len(sentence) + 2 <= 300:
                result += sentence + ". "
            else:
                break

        if result:
            return result.strip()
        else:
            return text[:297] + "..."

    def get_sent_messages(self) -> list:
        """Get all sent messages (for testing)"""
        return self.sent_messages


# Test
if __name__ == "__main__":
    print("Testing Mock WhatsApp handler...")

    handler = MockWhatsAppHandler()

    # Test sending
    result = handler.send_message(
        to="+1234567890",
        body="Hello! This is a test message from the mock WhatsApp handler."
    )

    print(f"\nResult: {result}")
    print(f"\nAll sent messages: {handler.get_sent_messages()}")
