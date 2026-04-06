"""
Customer Success FTE - FastAPI Service
Main API service with all channel endpoints
"""

from fastapi import FastAPI, HTTPException, Request, Header, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from pydantic import BaseModel, EmailStr, Field
from typing import Optional, Dict
import logging
import os
from datetime import datetime, date

from kafka_client import get_kafka_client
from agent.customer_success_agent import get_agent
from channels.gmail_handler import get_gmail_handler
from channels.whatsapp_handler import get_whatsapp_handler
from channels.web_form_handler import get_webform_handler
from database.queries import (
    DatabaseClient,
    TicketQueries,
    ConversationQueries,
    MetricsQueries
)

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title="Customer Success FTE API",
    description="Production API for Customer Success Digital FTE",
    version="1.0.0"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=os.getenv("CORS_ORIGINS", "*").split(","),
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global state
db: Optional[DatabaseClient] = None
kafka = None


# Pydantic models
class WebFormSubmission(BaseModel):
    """Web form submission model"""
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr
    subject: Optional[str] = Field(None, max_length=500)
    category: str = Field(default="general")
    priority: str = Field(default="medium")
    message: str = Field(..., min_length=10, max_length=5000)


class TicketStatusResponse(BaseModel):
    """Ticket status response model"""
    ticket_number: str
    status: str
    channel: str
    priority: str
    created_at: str
    updated_at: str
    customer_email: str
    customer_name: str


# Startup and shutdown events
@app.on_event("startup")
async def startup_event():
    """Initialize connections on startup"""
    global db, kafka

    logger.info("Starting FastAPI application")

    # Initialize database
    db = DatabaseClient()
    await db.connect()

    # Initialize Kafka
    kafka = await get_kafka_client()

    # Initialize agent
    await get_agent()

    logger.info("FastAPI application started successfully")


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown"""
    global db, kafka

    logger.info("Shutting down FastAPI application")

    if db:
        await db.close()

    if kafka:
        await kafka.close()

    logger.info("FastAPI application shutdown complete")


# Health check endpoint
@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": datetime.utcnow().isoformat(),
        "service": "customer-success-fte"
    }


# Gmail webhook endpoint
@app.post("/webhooks/gmail")
async def gmail_webhook(request: Request, background_tasks: BackgroundTasks):
    """
    Gmail Pub/Sub webhook endpoint.
    Receives notifications when new emails arrive.
    """
    try:
        # Parse notification
        notification = await request.json()

        logger.info("Received Gmail webhook notification")

        # Process in background
        background_tasks.add_task(process_gmail_notification, notification)

        return {"status": "accepted"}

    except Exception as e:
        logger.error(f"Error processing Gmail webhook: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


async def process_gmail_notification(notification: Dict):
    """Process Gmail notification in background"""
    try:
        gmail_handler = get_gmail_handler()

        # Parse notification
        parsed = gmail_handler.parse_webhook_notification(notification)
        if not parsed:
            return

        # Fetch new messages
        messages = await gmail_handler.fetch_new_messages(
            history_id=parsed.get('history_id')
        )

        # Publish each message to Kafka
        for msg in messages:
            await kafka.publish_incoming_ticket(
                customer_email=msg['sender_email'],
                customer_name=msg['sender_name'],
                message=msg['body'],
                channel="email",
                subject=msg['subject'],
                external_message_id=msg['message_id']
            )

            # Mark as read
            await gmail_handler.mark_as_read(msg['message_id'])

            # Add processed label
            await gmail_handler.add_label(msg['message_id'], 'PROCESSED')

        logger.info(f"Processed {len(messages)} Gmail messages")

    except Exception as e:
        logger.error(f"Error processing Gmail notification: {str(e)}")


# WhatsApp webhook endpoint
@app.post("/webhooks/whatsapp")
async def whatsapp_webhook(
    request: Request,
    background_tasks: BackgroundTasks,
    x_twilio_signature: Optional[str] = Header(None)
):
    """
    Twilio WhatsApp webhook endpoint.
    Receives incoming WhatsApp messages.
    """
    try:
        # Get form data
        form_data = await request.form()
        webhook_data = dict(form_data)

        # Validate signature
        whatsapp_handler = get_whatsapp_handler()
        url = str(request.url)

        if x_twilio_signature:
            is_valid = whatsapp_handler.validate_webhook(
                url=url,
                params=webhook_data,
                signature=x_twilio_signature
            )

            if not is_valid:
                raise HTTPException(status_code=403, detail="Invalid signature")

        logger.info("Received WhatsApp webhook")

        # Process in background
        background_tasks.add_task(process_whatsapp_message, webhook_data)

        return {"status": "accepted"}

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing WhatsApp webhook: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


async def process_whatsapp_message(webhook_data: Dict):
    """Process WhatsApp message in background"""
    try:
        whatsapp_handler = get_whatsapp_handler()

        # Parse message
        message = whatsapp_handler.parse_incoming_message(webhook_data)
        if not message:
            return

        # Publish to Kafka
        await kafka.publish_incoming_ticket(
            customer_email=f"{message['from_number']}@whatsapp.temp",  # Temporary email
            customer_name=message['profile_name'],
            message=message['body'],
            channel="whatsapp",
            phone=message['from_number'],
            external_message_id=message['message_sid']
        )

        logger.info(f"Processed WhatsApp message from {message['from_number']}")

    except Exception as e:
        logger.error(f"Error processing WhatsApp message: {str(e)}")


# Web form submission endpoint
@app.post("/support/submit")
async def submit_support_form(
    submission: WebFormSubmission,
    background_tasks: BackgroundTasks
):
    """
    Web form submission endpoint.
    Accepts support requests from website form.
    """
    try:
        webform_handler = get_webform_handler()

        # Parse and validate
        form_data = submission.dict()
        parsed = webform_handler.parse_form_submission(form_data)

        if not parsed:
            raise HTTPException(status_code=400, detail="Invalid form data")

        logger.info(f"Received web form submission from {parsed['email']}")

        # Publish to Kafka
        success = await kafka.publish_incoming_ticket(
            customer_email=parsed['email'],
            customer_name=parsed['name'],
            message=parsed['message'],
            channel="web_form",
            subject=parsed['subject'],
            priority=parsed['priority'],
            category=parsed['category']
        )

        if not success:
            raise HTTPException(status_code=500, detail="Failed to process submission")

        # Generate temporary ticket number (will be replaced by actual one)
        temp_ticket_number = f"TMP-{parsed['submission_id'][:8].upper()}"

        # Send confirmation email in background
        background_tasks.add_task(
            webform_handler.send_confirmation_email,
            parsed['email'],
            parsed['name'],
            temp_ticket_number
        )

        return {
            "status": "success",
            "message": "Your support request has been received",
            "ticket_number": temp_ticket_number,
            "submission_id": parsed['submission_id']
        }

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error processing web form submission: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Ticket status endpoint
@app.get("/support/ticket/{ticket_number}", response_model=TicketStatusResponse)
async def get_ticket_status(ticket_number: str):
    """
    Get ticket status by ticket number.
    """
    try:
        ticket_queries = TicketQueries(db)

        ticket = await ticket_queries.get_ticket_by_number(ticket_number)

        if not ticket:
            raise HTTPException(status_code=404, detail="Ticket not found")

        return TicketStatusResponse(
            ticket_number=ticket['ticket_number'],
            status=ticket['status'],
            channel=ticket['channel'],
            priority=ticket['priority'],
            created_at=ticket['created_at'].isoformat(),
            updated_at=ticket['updated_at'].isoformat(),
            customer_email=ticket['primary_email'],
            customer_name=ticket['customer_name']
        )

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting ticket status: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Conversation history endpoint
@app.get("/conversations/{conversation_id}")
async def get_conversation(conversation_id: str):
    """
    Get conversation details and messages.
    """
    try:
        agent = await get_agent()

        conversation = await agent.get_conversation_status(conversation_id)

        if not conversation:
            raise HTTPException(status_code=404, detail="Conversation not found")

        return conversation

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error getting conversation: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Customer lookup endpoint
@app.get("/customers/lookup")
async def lookup_customer(email: str):
    """
    Look up customer by email.
    """
    try:
        from database.queries import CustomerQueries
        from uuid import UUID

        customer_queries = CustomerQueries(db)

        customer_id = await customer_queries.find_customer_by_identifier(
            identifier_type="email",
            identifier_value=email
        )

        if not customer_id:
            raise HTTPException(status_code=404, detail="Customer not found")

        customer_info = await customer_queries.get_customer_info(customer_id)

        return customer_info

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error looking up customer: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Metrics endpoint
@app.get("/metrics/channels")
async def get_channel_metrics(
    start_date: str,
    end_date: str,
    channel: Optional[str] = None
):
    """
    Get agent performance metrics by channel.
    """
    try:
        agent = await get_agent()

        metrics = await agent.get_metrics(
            start_date=start_date,
            end_date=end_date,
            channel=channel
        )

        return metrics

    except Exception as e:
        logger.error(f"Error getting metrics: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


# Form configuration endpoint
@app.get("/support/form-config")
async def get_form_config():
    """
    Get form configuration (categories, priorities).
    """
    webform_handler = get_webform_handler()

    return {
        "categories": webform_handler.get_form_categories(),
        "priorities": webform_handler.get_priority_levels()
    }


# Error handlers
@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """Global exception handler"""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)

    return JSONResponse(
        status_code=500,
        content={
            "error": "Internal server error",
            "detail": str(exc) if os.getenv("DEBUG") == "true" else "An error occurred"
        }
    )


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=int(os.getenv("PORT", "8000")),
        reload=os.getenv("DEBUG") == "true",
        log_level="info"
    )
