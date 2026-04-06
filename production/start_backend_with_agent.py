"""
Backend Server with Agent Integration
FastAPI server that calls the Customer Success Agent
"""

from fastapi import FastAPI, Request, Header
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random
from datetime import datetime
import sys
import os
from dotenv import load_dotenv
from typing import Optional

# Load environment variables from .env file
load_dotenv()

# Add agent path
sys.path.append(os.path.join(os.path.dirname(__file__), 'agent'))
try:
    from agent.customer_success_agent_openrouter import CustomerSuccessAgent
    from agent.mock_agent import MockAgent
    USE_MOCK_AGENT = False  # Use real OpenRouter agent
except Exception as e:
    print(f"[WARNING] Could not load OpenRouter agent: {e}")
    from agent.mock_agent import MockAgent
    USE_MOCK_AGENT = True

# Add channels path for Gmail and WhatsApp
sys.path.append(os.path.join(os.path.dirname(__file__), 'channels'))
from channels.gmail_handler import GmailHandler
from channels.whatsapp_handler import WhatsAppHandler

app = FastAPI()

# CORS - Allow frontend to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize agent with fallback to mock
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

try:
    if USE_MOCK_AGENT:
        raise Exception("Using mock agent for demo")
    agent = CustomerSuccessAgent(api_key=OPENROUTER_API_KEY)
    print("[Agent] OpenRouter agent initialized")
    AGENT_TYPE = "OpenRouter"
except Exception as e:
    print(f"[Agent] OpenRouter failed, using Mock Agent for demo: {e}")
    agent = MockAgent()
    AGENT_TYPE = "Mock (Demo Mode)"

# Initialize Gmail handler
GMAIL_CREDENTIALS = "E:/hk_5/client_secret_1013695279858-f8fdjkpn0hmdnnq8nm1nrim0us950udn.apps.googleusercontent.com.json"
GMAIL_TOKEN = "E:/hk_5/production/channels/token.pickle"

try:
    gmail_handler = GmailHandler(GMAIL_CREDENTIALS, GMAIL_TOKEN)
    print("[Gmail] Handler initialized successfully")
    GMAIL_ENABLED = True
except Exception as e:
    print(f"[Gmail] Failed to initialize: {e}")
    gmail_handler = None
    GMAIL_ENABLED = False

# Initialize WhatsApp handler
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_NUMBER = os.getenv("TWILIO_WHATSAPP_NUMBER")

# Check if credentials are real or placeholders
def is_placeholder(value):
    if not value:
        return True
    placeholder_keywords = ['your_', 'here', 'placeholder', 'example']
    return any(keyword in value.lower() for keyword in placeholder_keywords)

try:
    # Check if we have real credentials
    has_real_credentials = all([
        TWILIO_ACCOUNT_SID and not is_placeholder(TWILIO_ACCOUNT_SID),
        TWILIO_AUTH_TOKEN and not is_placeholder(TWILIO_AUTH_TOKEN),
        TWILIO_WHATSAPP_NUMBER
    ])

    if has_real_credentials:
        # Use real WhatsApp handler
        whatsapp_handler = WhatsAppHandler(
            account_sid=TWILIO_ACCOUNT_SID,
            auth_token=TWILIO_AUTH_TOKEN,
            whatsapp_number=TWILIO_WHATSAPP_NUMBER
        )
        print("[WhatsApp] Real handler initialized successfully")
        WHATSAPP_ENABLED = True
        WHATSAPP_MODE = "Real"
    else:
        # Use mock handler for demo
        from channels.whatsapp_mock import MockWhatsAppHandler
        whatsapp_handler = MockWhatsAppHandler()
        print("[WhatsApp] Mock handler initialized (DEMO MODE - no real messages sent)")
        WHATSAPP_ENABLED = True
        WHATSAPP_MODE = "Mock (Demo)"
except Exception as e:
    print(f"[WhatsApp] Failed to initialize: {e}")
    whatsapp_handler = None
    WHATSAPP_ENABLED = False
    WHATSAPP_MODE = "Disabled"

class SupportFormData(BaseModel):
    name: str
    email: str
    category: str
    priority: str
    message: str

@app.get("/")
def root():
    return {"status": "ok", "service": "TechFlow Support API with AI Agent"}

@app.get("/health")
def health():
    # Check database connection
    database_status = "disconnected"
    try:
        import psycopg2
        conn = psycopg2.connect(
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", 5432)),
            database=os.getenv("POSTGRES_DB", "fte_db"),
            user=os.getenv("POSTGRES_USER", "postgres"),
            password=os.getenv("POSTGRES_PASSWORD", "postgres")
        )
        conn.close()
        database_status = "connected"
    except Exception as e:
        print(f"[Health] Database check failed: {e}")
        database_status = "error"

    # Check Gmail status
    gmail_status = "authenticated" if GMAIL_ENABLED and gmail_handler else "not_configured"

    # Check WhatsApp status
    whatsapp_status = "ready" if WHATSAPP_ENABLED and whatsapp_handler else "not_configured"

    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "customer-success-fte",
        "agent": "connected",
        "database": database_status,
        "gmail": gmail_status,
        "whatsapp": whatsapp_status,
        "agent_type": AGENT_TYPE
    }

@app.get("/support/form-config")
def get_form_config():
    return {
        "categories": [
            {"value": "technical", "label": "Technical Issue"},
            {"value": "billing", "label": "Billing Question"},
            {"value": "feature", "label": "Feature Request"},
            {"value": "account", "label": "Account Help"},
            {"value": "general", "label": "General Question"}
        ],
        "priorities": [
            {"value": "low", "label": "Low"},
            {"value": "medium", "label": "Medium"},
            {"value": "high", "label": "High"},
            {"value": "critical", "label": "Critical"}
        ]
    }

@app.post("/webhooks/gmail")
async def gmail_webhook(request: dict):
    """
    Gmail Pub/Sub webhook endpoint
    Receives push notifications when new emails arrive
    """
    print("\n" + "="*60)
    print("GMAIL WEBHOOK RECEIVED")
    print("="*60)

    try:
        # Extract message data from Pub/Sub format
        message = request.get('message', {})
        data = message.get('data', '')

        if not data:
            print("[WEBHOOK] No data in message")
            return {"status": "no_data"}

        # Decode base64 data
        import base64
        import json
        decoded_data = base64.b64decode(data).decode('utf-8')
        email_data = json.loads(decoded_data)

        print(f"[WEBHOOK] Email notification: {email_data}")

        # Get the email address and history ID
        email_address = email_data.get('emailAddress')
        history_id = email_data.get('historyId')

        print(f"[WEBHOOK] Email: {email_address}, History ID: {history_id}")

        # Process new emails (in background)
        # For now, just acknowledge receipt
        # In production, you'd trigger email_processor here

        return {"status": "received", "history_id": history_id}

    except Exception as e:
        print(f"[ERROR] Webhook processing failed: {e}")
        import traceback
        traceback.print_exc()
        return {"status": "error", "error": str(e)}

@app.post("/webhooks/whatsapp")
async def whatsapp_webhook(
    request: Request,
    x_twilio_signature: Optional[str] = Header(None)
):
    """
    WhatsApp webhook endpoint
    Receives incoming WhatsApp messages from Twilio
    """
    print("\n" + "="*60)
    print("WHATSAPP WEBHOOK RECEIVED")
    print("="*60)

    try:
        # Get form data from Twilio
        form_data = await request.form()
        webhook_data = dict(form_data)

        # Validate webhook signature (security)
        if WHATSAPP_ENABLED and whatsapp_handler and x_twilio_signature:
            url = str(request.url)
            is_valid = whatsapp_handler.validate_webhook(
                url=url,
                params=webhook_data,
                signature=x_twilio_signature
            )
            if not is_valid:
                print("[WEBHOOK] Invalid signature!")
                return {"status": "error", "message": "Invalid signature"}

        # Parse incoming message
        parsed = whatsapp_handler.parse_incoming_message(webhook_data) if WHATSAPP_ENABLED else {}

        if 'error' in parsed:
            print(f"[ERROR] Failed to parse message: {parsed['error']}")
            return {"status": "error"}

        print(f"[WEBHOOK] Message from: {parsed.get('from')}")
        print(f"[WEBHOOK] Body: {parsed.get('body')}")
        print(f"[WEBHOOK] Profile: {parsed.get('profile_name')}")

        # Import database tools
        sys.path.append(os.path.join(os.path.dirname(__file__), 'agent'))
        from agent.tools import create_ticket
        import json

        # Create ticket in database
        print("\n[DATABASE] Creating ticket...")
        try:
            ticket_result = create_ticket(
                customer_email=parsed['from'],  # Use phone number as identifier
                subject=f"WhatsApp - {parsed.get('profile_name', 'Customer')}",
                description=parsed['body'],
                priority='medium',
                category='general',
                channel='whatsapp'
            )
            ticket_data = json.loads(ticket_result)
            ticket_number = ticket_data.get('ticket_number', 'UNKNOWN')
            print(f"[DATABASE] Ticket created: {ticket_number}")
        except Exception as e:
            print(f"[ERROR] Failed to create ticket: {e}")
            ticket_number = "UNKNOWN"

        # Process with AI agent
        print("\n[AGENT] Processing with AI agent...")
        agent_result = agent.handle_customer_query(
            customer_email=parsed['from'],
            customer_name=parsed.get('profile_name', 'Customer'),
            message=parsed['body'],
            channel='whatsapp',
            subject='WhatsApp Support'
        )

        agent_response = agent_result.get('response', '')
        print(f"[AGENT] Response generated ({len(agent_response)} chars)")

        # Format response for WhatsApp (concise)
        if WHATSAPP_ENABLED and whatsapp_handler:
            formatted_response = whatsapp_handler.format_response_for_whatsapp(agent_response)

            # Add ticket number
            whatsapp_message = f"Ticket: {ticket_number}\n\n{formatted_response}"

            # Send WhatsApp reply
            print("\n[WHATSAPP] Sending reply...")
            reply_result = whatsapp_handler.send_message(
                to=parsed['from'],
                body=whatsapp_message
            )

            if reply_result['status'] == 'sent':
                print(f"[WHATSAPP] Reply sent successfully!")
            else:
                print(f"[ERROR] Failed to send reply: {reply_result.get('error')}")

        print("="*60 + "\n")
        return {"status": "success"}

    except Exception as e:
        print(f"[ERROR] Webhook processing failed: {e}")
        import traceback
        traceback.print_exc()
        return {"status": "error", "error": str(e)}

@app.post("/support/submit")
def submit_support_form(data: SupportFormData):
    # Import database tools
    sys.path.append(os.path.join(os.path.dirname(__file__), 'agent'))
    from agent.tools import create_ticket
    import json

    print("\n" + "="*60)
    print("NEW SUPPORT TICKET RECEIVED")
    print("="*60)
    print(f"Name: {data.name}")
    print(f"Email: {data.email}")
    print(f"Category: {data.category}")
    print(f"Priority: {data.priority}")
    print(f"Message: {data.message}")
    print("="*60)

    # Create ticket in database FIRST
    print("\n[DATABASE] Creating ticket...")
    try:
        ticket_result = create_ticket(
            customer_email=data.email,
            subject=f"{data.category.title()} - {data.name}",
            description=data.message,
            priority=data.priority,
            category=data.category,
            channel="webform"
        )
        ticket_data = json.loads(ticket_result)
        ticket_number = ticket_data.get("ticket_number", f"TMP-{random.randint(10000000, 99999999)}")
        print(f"[DATABASE] Ticket created: {ticket_number}")
    except Exception as e:
        print(f"[ERROR] Database ticket creation failed: {e}")
        ticket_number = f"TMP-{random.randint(10000000, 99999999)}"

    submission_id = f"SUB-{random.randint(10000000, 99999999)}"

    # Call the AI Agent
    print("\n[AGENT] Processing customer query...")
    try:
        agent_result = agent.handle_customer_query(
            customer_email=data.email,
            customer_name=data.name,
            message=data.message,
            channel="webform",
            subject=f"{data.category} - {data.priority}"
        )

        agent_response = agent_result.get("response", "")

        print(f"[AGENT] Response generated ({len(agent_response)} chars)")
        print(f"\n[AGENT RESPONSE]:\n{agent_response}\n")
        print("="*60 + "\n")

        # Send email confirmation to customer
        if GMAIL_ENABLED and gmail_handler:
            print("[EMAIL] Sending confirmation email to customer...")
            try:
                email_subject = f"TechFlow Support - Ticket {ticket_number}"
                email_body = f"""Hi {data.name},

Thank you for contacting TechFlow Support!

Your support request has been received and processed by our AI agent.

Ticket Number: {ticket_number}

{agent_response}

If you need further assistance, please reply to this email with your ticket number.

Best regards,
TechFlow Support Team
"""
                email_result = gmail_handler.send_email(
                    to=data.email,
                    subject=email_subject,
                    body=email_body
                )

                if email_result['status'] == 'sent':
                    print(f"[EMAIL] Confirmation sent to {data.email}")
                else:
                    print(f"[EMAIL] Failed to send: {email_result.get('error')}")

            except Exception as e:
                print(f"[EMAIL] Error sending email: {e}")

        return {
            "status": "success",
            "message": "Your support request has been received and processed by our AI agent",
            "ticket_number": ticket_number,
            "submission_id": submission_id,
            "agent_response": agent_response,
            "channel": agent_result.get("channel"),
            "email_sent": GMAIL_ENABLED
        }

    except Exception as e:
        print(f"[ERROR] Agent failed: {e}")
        print("="*60 + "\n")

        # Fallback response if agent fails
        return {
            "status": "success",
            "message": "Your support request has been received",
            "ticket_number": ticket_number,
            "submission_id": submission_id,
            "agent_response": "Thank you for contacting TechFlow Support. Your request has been received and our team will respond shortly.",
            "error": "Agent processing failed, ticket created successfully"
        }

if __name__ == "__main__":
    import uvicorn
    print("\n" + "="*60)
    print("Starting TechFlow Support Backend with AI Agent")
    print("="*60)
    print("Backend URL: http://localhost:8001")
    print("Frontend URL: http://localhost:3000")
    print(f"Agent: {AGENT_TYPE}")
    print("Database: PostgreSQL (localhost:5432)")
    print(f"Gmail: {'Enabled' if GMAIL_ENABLED else 'Disabled'}")
    print(f"WhatsApp: {WHATSAPP_MODE if WHATSAPP_ENABLED else 'Disabled'}")
    print("\nBackend is ready to receive form submissions!")
    print("="*60 + "\n")

    uvicorn.run(app, host="0.0.0.0", port=8001)
