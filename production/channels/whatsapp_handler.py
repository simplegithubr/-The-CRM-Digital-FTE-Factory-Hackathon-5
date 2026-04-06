"""
WhatsApp Integration Handler
Handles Twilio WhatsApp API for sending and receiving messages
"""

import os
from twilio.rest import Client
from twilio.request_validator import RequestValidator
from typing import Dict, Optional
from datetime import datetime

class WhatsAppHandler:
    """Twilio WhatsApp API handler for sending and receiving messages"""

    def __init__(self, account_sid: str, auth_token: str, whatsapp_number: str):
        self.account_sid = account_sid
        self.auth_token = auth_token
        self.whatsapp_number = whatsapp_number
        self.client = Client(account_sid, auth_token)
        self.validator = RequestValidator(auth_token)
        print("[WhatsApp] Handler initialized")

    def send_message(self, to: str, body: str) -> Dict:
        """
        Send WhatsApp message via Twilio

        Args:
            to: Recipient phone number (format: +1234567890)
            body: Message text (max 1600 characters for WhatsApp)

        Returns:
            Dict with status and message details
        """
        try:
            # Ensure 'to' number has whatsapp: prefix
            if not to.startswith('whatsapp:'):
                to = f'whatsapp:{to}'

            # Ensure 'from' number has whatsapp: prefix
            from_number = self.whatsapp_number
            if not from_number.startswith('whatsapp:'):
                from_number = f'whatsapp:{from_number}'

            # WhatsApp has 1600 character limit
            if len(body) > 1600:
                body = body[:1597] + "..."

            message = self.client.messages.create(
                body=body,
                from_=from_number,
                to=to
            )

            print(f"[WhatsApp] Message sent to {to}, SID: {message.sid}")

            return {
                'status': 'sent',
                'message_sid': message.sid,
                'to': to,
                'body': body
            }

        except Exception as e:
            print(f"[WhatsApp] Error sending message: {e}")
            return {
                'status': 'error',
                'error': str(e)
            }

    def validate_webhook(self, url: str, params: Dict, signature: str) -> bool:
        """
        Validate Twilio webhook signature

        Args:
            url: Full webhook URL
            params: POST parameters from webhook
            signature: X-Twilio-Signature header value

        Returns:
            True if signature is valid, False otherwise
        """
        return self.validator.validate(url, params, signature)

    def parse_incoming_message(self, webhook_data: Dict) -> Dict:
        """
        Parse incoming WhatsApp message from Twilio webhook

        Args:
            webhook_data: POST data from Twilio webhook

        Returns:
            Parsed message data
        """
        try:
            # Extract message details
            message_sid = webhook_data.get('MessageSid', '')
            from_number = webhook_data.get('From', '').replace('whatsapp:', '').strip()
            to_number = webhook_data.get('To', '').replace('whatsapp:', '').strip()

            # Ensure phone number has + prefix for E.164 format
            if from_number and not from_number.startswith('+'):
                from_number = '+' + from_number
            if to_number and not to_number.startswith('+'):
                to_number = '+' + to_number

            body = webhook_data.get('Body', '')
            num_media = int(webhook_data.get('NumMedia', 0))

            # Profile information
            profile_name = webhook_data.get('ProfileName', '')

            return {
                'message_sid': message_sid,
                'from': from_number,
                'to': to_number,
                'body': body,
                'profile_name': profile_name,
                'num_media': num_media,
                'timestamp': datetime.utcnow().isoformat(),
                'channel': 'whatsapp'
            }

        except Exception as e:
            print(f"[WhatsApp] Error parsing message: {e}")
            return {
                'error': str(e)
            }

    def format_response_for_whatsapp(self, text: str) -> str:
        """
        Format response text for WhatsApp (concise, under 300 chars preferred)

        Args:
            text: Original response text

        Returns:
            Formatted text suitable for WhatsApp
        """
        # WhatsApp responses should be concise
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
            # If even first sentence is too long, hard truncate
            return text[:297] + "..."


# Test connection
if __name__ == "__main__":
    from dotenv import load_dotenv
    load_dotenv()

    print("Testing WhatsApp handler...")

    TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
    TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
    TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")

    if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER]):
        print("[ERROR] Missing Twilio credentials in .env file")
        print("Required:")
        print("  TWILIO_ACCOUNT_SID")
        print("  TWILIO_AUTH_TOKEN")
        print("  TWILIO_WHATSAPP_NUMBER")
    else:
        handler = WhatsAppHandler(
            account_sid=TWILIO_ACCOUNT_SID,
            auth_token=TWILIO_AUTH_TOKEN,
            whatsapp_number=TWILIO_WHATSAPP_NUMBER
        )
        print("[OK] WhatsApp handler initialized successfully!")
