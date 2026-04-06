"""
Test WhatsApp Message Sending
Send a test message to your own number
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from whatsapp_handler import WhatsAppHandler
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path='../.env')

print("="*60)
print("WhatsApp Message Test")
print("="*60)
print()

# Get credentials from .env
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")

if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER]):
    print("[ERROR] Twilio credentials not found in .env file")
    print("Please add:")
    print("  TWILIO_ACCOUNT_SID=...")
    print("  TWILIO_AUTH_TOKEN=...")
    print("  TWILIO_WHATSAPP_NUMBER=...")
    sys.exit(1)

# Initialize handler
handler = WhatsAppHandler(
    account_sid=TWILIO_ACCOUNT_SID,
    auth_token=TWILIO_AUTH_TOKEN,
    whatsapp_number=TWILIO_WHATSAPP_NUMBER
)

# YOUR PHONE NUMBER (with country code, no spaces)
# Example: +923001234567 for Pakistan
# Example: +14155551234 for USA
YOUR_PHONE_NUMBER = input("Enter your WhatsApp number (with country code, e.g., +923001234567): ")

# Test message
test_message = """Hello! 👋

This is a test message from TechFlow Support AI Agent.

Your multi-channel customer support system is working perfectly!

Ticket: TEST-12345
Status: Active ✅

If you're receiving this, WhatsApp integration is successful!"""

print()
print(f"Sending test message to: {YOUR_PHONE_NUMBER}")
print()

# Send message
result = handler.send_message(
    to=YOUR_PHONE_NUMBER,
    body=test_message
)

print()
print("="*60)
if result['status'] == 'sent':
    print("[SUCCESS] Message sent successfully!")
    print(f"Message SID: {result['message_sid']}")
    print()
    print("Check your WhatsApp - you should receive the message!")
else:
    print("[ERROR] Failed to send message")
    print(f"Error: {result.get('error')}")
print("="*60)
