"""
Complete Gmail Integration Test
Tests the full email flow: receive -> process -> reply
"""

import sys
import os
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))
sys.path.append(os.path.join(os.path.dirname(__file__), '../agent'))

from gmail_handler import GmailHandler
from agent.customer_success_agent_openrouter import CustomerSuccessAgent
from agent.tools import create_ticket
from dotenv import load_dotenv
import json

load_dotenv()

print("="*60)
print("Complete Gmail Integration Test")
print("="*60)
print()

try:
    # Initialize Gmail handler
    credentials_path = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
    token_path = "E:/hk_5/production/channels/token.pickle"
    gmail = GmailHandler(credentials_path, token_path)
    print("[OK] Gmail handler initialized")

    # Initialize agent
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    agent = CustomerSuccessAgent(api_key=OPENROUTER_API_KEY)
    print("[OK] Agent initialized")
    print()

    # Get authenticated email
    profile = gmail.service.users().getProfile(userId='me').execute()
    my_email = profile.get('emailAddress')
    print(f"Authenticated as: {my_email}")
    print()

    # Get recent unread messages
    print("Fetching unread messages...")
    messages = gmail.get_recent_messages(max_results=3, query='is:unread')

    if not messages:
        print("[INFO] No unread messages to process")
        print()
        print("To test the complete flow:")
        print(f"1. Send an email to {my_email} with a support question")
        print("2. Run this script again")
        print("3. Check your inbox for the automated reply")
    else:
        print(f"[OK] Found {len(messages)} unread message(s)")
        print()

        # Process first message only (for testing)
        msg = messages[0]
        parsed = gmail.parse_email_message(msg['id'])

        if 'error' not in parsed:
            print(f"Processing email from: {parsed['from']}")
            print(f"Subject: {parsed['subject']}")
            print(f"Body preview: {parsed['body'][:100]}...")
            print()

            # Create ticket
            print("[DATABASE] Creating ticket...")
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
            print()

            # Process with agent
            print("[AGENT] Processing with AI agent...")
            agent_result = agent.handle_customer_query(
                customer_email=parsed['from'],
                customer_name=parsed['from'].split('@')[0].title(),
                message=parsed['body'],
                channel='email',
                subject=parsed['subject']
            )

            agent_response = agent_result.get('response', '')
            print(f"[AGENT] Response generated ({len(agent_response)} chars)")
            print()

            # Send reply
            print("[EMAIL] Sending reply...")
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

            reply_result = gmail.reply_to_message(
                message_id=parsed['message_id'],
                thread_id=parsed['thread_id'],
                to=parsed['from'],
                subject=reply_subject,
                body=reply_body
            )

            if reply_result['status'] == 'sent':
                print(f"[EMAIL] Reply sent successfully!")
                print(f"[EMAIL] Message ID: {reply_result['message_id']}")
                print()

                # Mark as read
                gmail.mark_as_read(msg['id'])
                print("[EMAIL] Marked as read")
                print()

                print("="*60)
                print("[SUCCESS] Complete flow test passed!")
                print("="*60)
                print()
                print("What happened:")
                print("1. Received email from customer")
                print("2. Created ticket in database")
                print("3. Processed with AI agent")
                print("4. Sent automated reply")
                print("5. Marked original email as read")
                print()
                print("Check your inbox to verify the reply!")
            else:
                print(f"[ERROR] Failed to send reply: {reply_result.get('error')}")

except Exception as e:
    print(f"[ERROR] {e}")
    import traceback
    traceback.print_exc()
