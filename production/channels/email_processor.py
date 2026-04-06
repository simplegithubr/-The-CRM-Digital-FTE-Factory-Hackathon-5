"""
Email Processor - Background worker to process incoming emails
"""

import sys
import os
import time
import json
from datetime import datetime

# Add paths
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(os.path.join(os.path.dirname(__file__), '../agent'))

from gmail_handler import GmailHandler
from agent.customer_success_agent_openrouter import CustomerSuccessAgent
from agent.tools import create_ticket
from dotenv import load_dotenv

load_dotenv()

class EmailProcessor:
    """Process incoming emails and respond via AI agent"""

    def __init__(self, gmail_handler: GmailHandler, agent: CustomerSuccessAgent):
        self.gmail = gmail_handler
        self.agent = agent
        self.processed_messages = set()  # Track processed message IDs

    def process_incoming_emails(self):
        """Check for new emails and process them"""
        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Checking for new emails...")

        # Get unread messages
        messages = self.gmail.get_recent_messages(max_results=10, query='is:unread')

        if not messages:
            print("[EMAIL] No new messages")
            return

        print(f"[EMAIL] Found {len(messages)} unread message(s)")

        for msg in messages:
            message_id = msg['id']

            # Skip if already processed
            if message_id in self.processed_messages:
                continue

            # Parse email
            parsed = self.gmail.parse_email_message(message_id)

            if 'error' in parsed:
                print(f"[ERROR] Failed to parse message {message_id}: {parsed['error']}")
                continue

            print(f"\n[EMAIL] Processing email from {parsed['from']}")
            print(f"        Subject: {parsed['subject']}")

            # Create ticket in database
            try:
                ticket_result = create_ticket(
                    customer_email=parsed['from'],
                    subject=parsed['subject'],
                    description=parsed['body'],
                    priority='medium',
                    category='general',
                    channel='email'
                )
                ticket_data = json.loads(ticket_result)
                ticket_number = ticket_data.get('ticket_number', 'UNKNOWN')
                print(f"[DATABASE] Ticket created: {ticket_number}")
            except Exception as e:
                print(f"[ERROR] Failed to create ticket: {e}")
                ticket_number = "UNKNOWN"

            # Process with AI agent
            try:
                agent_result = self.agent.handle_customer_query(
                    customer_email=parsed['from'],
                    customer_name=parsed['from'].split('@')[0].title(),
                    message=parsed['body'],
                    channel='email',
                    subject=parsed['subject']
                )

                agent_response = agent_result.get('response', '')
                print(f"[AGENT] Generated response ({len(agent_response)} chars)")

                # Send reply
                reply_subject = parsed['subject']
                if not reply_subject.lower().startswith('re:'):
                    reply_subject = f"Re: {reply_subject}"

                reply_body = f"""Hi,

Thank you for contacting TechFlow Support!

Ticket Number: {ticket_number}

{agent_response}

If you need further assistance, please reply to this email with your ticket number.

Best regards,
TechFlow Support Team
"""

                reply_result = self.gmail.reply_to_message(
                    message_id=parsed['message_id'],
                    thread_id=parsed['thread_id'],
                    to=parsed['from'],
                    subject=reply_subject,
                    body=reply_body
                )

                if reply_result['status'] == 'sent':
                    print(f"[EMAIL] Reply sent to {parsed['from']}")

                    # Mark as read
                    self.gmail.mark_as_read(message_id)
                    print(f"[EMAIL] Marked as read")

                    # Track as processed
                    self.processed_messages.add(message_id)
                else:
                    print(f"[ERROR] Failed to send reply: {reply_result.get('error')}")

            except Exception as e:
                print(f"[ERROR] Agent processing failed: {e}")
                import traceback
                traceback.print_exc()

    def run(self, interval: int = 30):
        """Run email processor in loop"""
        print("="*60)
        print("Email Processor Started")
        print("="*60)
        print(f"Checking for emails every {interval} seconds")
        print("Press Ctrl+C to stop")
        print("="*60)

        try:
            while True:
                try:
                    self.process_incoming_emails()
                except Exception as e:
                    print(f"[ERROR] Processing error: {e}")

                time.sleep(interval)

        except KeyboardInterrupt:
            print("\n[INFO] Email processor stopped")


if __name__ == "__main__":
    # Initialize Gmail handler
    GMAIL_CREDENTIALS = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
    GMAIL_TOKEN = "E:/hk_5/production/channels/token.pickle"

    gmail_handler = GmailHandler(GMAIL_CREDENTIALS, GMAIL_TOKEN)
    print("[OK] Gmail handler initialized")

    # Initialize agent
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    agent = CustomerSuccessAgent(api_key=OPENROUTER_API_KEY)
    print("[OK] Agent initialized")

    # Create and run processor
    processor = EmailProcessor(gmail_handler, agent)
    processor.run(interval=30)  # Check every 30 seconds
