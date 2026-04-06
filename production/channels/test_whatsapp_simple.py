"""
Simple WhatsApp Test - No Interactive Input
Usage: python test_whatsapp_simple.py +923001234567
"""

import sys
import os
sys.path.append(os.path.dirname(__file__))

from whatsapp_handler import WhatsAppHandler
from dotenv import load_dotenv

# Load environment variables
load_dotenv(dotenv_path='../.env')

if len(sys.argv) < 2:
    print("Usage: python test_whatsapp_simple.py +923001234567")
    print("Replace +923001234567 with your WhatsApp number (with country code)")
    sys.exit(1)

YOUR_PHONE_NUMBER = sys.argv[1]

print("="*60)
print("WhatsApp Message Test")
print("="*60)

# Get credentials from .env
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")

print(f"\nAccount SID: {TWILIO_ACCOUNT_SID[:10]}..." if TWILIO_ACCOUNT_SID else "Not found")
print(f"Auth Token: {TWILIO_AUTH_TOKEN[:10]}..." if TWILIO_AUTH_TOKEN else "Not found")
print(f"WhatsApp Number: {TWILIO_WHATSAPP_NUMBER}")

if not all([TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN, TWILIO_WHATSAPP_NUMBER]):
    print("\n[ERROR] Twilio credentials not found in .env file")
    print("Please update .env with your real Twilio credentials:")
    print("  TWILIO_ACCOUNT_SID=AC... (from Twilio Console)")
    print("  TWILIO_AUTH_TOKEN=... (from Twilio Console)")
    print("  TWILIO_WHATSAPP_NUMBER=whatsapp:+14155238886")
    sys.exit(1)

if TWILIO_ACCOUNT_SID.startswith("ACxxxx") or TWILIO_AUTH_TOKEN == "your_auth_token_here":
    print("\n[ERROR] Please replace placeholder credentials with real ones!")
    print("Get them from: https://console.twilio.com")
    sys.exit(1)

# Initialize handler
try:
    handler = WhatsAppHandler(
        account_sid=TWILIO_ACCOUNT_SID,
        auth_token=TWILIO_AUTH_TOKEN,
        whatsapp_number=TWILIO_WHATSAPP_NUMBER
    )
    print("\n[WhatsApp] Handler initialized successfully!")
except Exception as e:
    print(f"\n[ERROR] Failed to initialize handler: {e}")
    sys.exit(1)

# Test message
test_message = """Hello! 👋

This is a test message from TechFlow Support AI Agent.

Your multi-channel customer support system is working perfectly!

Ticket: TEST-12345
Status: Active ✅

If you're receiving this, WhatsApp integration is successful!"""

print(f"\nSending test message to: {YOUR_PHONE_NUMBER}")

# Send message
try:
    result = handler.send_message(
        to=YOUR_PHONE_NUMBER,
        body=test_message
    )

    print("\n" + "="*60)
    if result['status'] == 'sent':
        print("[SUCCESS] Message sent successfully!")
        print(f"Message SID: {result['message_sid']}")
        print("\nCheck your WhatsApp - you should receive the message!")
    else:
        print("[ERROR] Failed to send message")
        print(f"Error: {result.get('error')}")
    print("="*60)

except Exception as e:
    print(f"\n[ERROR] Exception occurred: {e}")
    import traceback
    traceback.print_exc()
