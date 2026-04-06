"""
Customer Success FTE - Web Form Channel Handler
Backend API for web support form submissions
"""

import os
from typing import Dict, Optional
from datetime import datetime
import logging
from uuid import UUID, uuid4

logger = logging.getLogger(__name__)


class WebFormHandler:
    """
    Web form submission handler
    """

    def __init__(self):
        """Initialize web form handler"""
        self.notification_email = os.getenv("SUPPORT_EMAIL", "support@techflow.com")
        logger.info("Web form handler initialized")

    def parse_form_submission(self, form_data: Dict) -> Optional[Dict]:
        """
        Parse and validate web form submission.

        Args:
            form_data: Form submission data

        Returns:
            Parsed and validated data or None
        """
        try:
            # Required fields
            required_fields = ['name', 'email', 'message']
            for field in required_fields:
                if not form_data.get(field):
                    logger.warning(f"Missing required field: {field}")
                    return None

            # Extract and validate data
            name = form_data.get('name', '').strip()
            email = form_data.get('email', '').strip().lower()
            message = form_data.get('message', '').strip()
            subject = form_data.get('subject', 'Support Request').strip()
            category = form_data.get('category', 'general').strip()
            priority = form_data.get('priority', 'medium').strip()

            # Validate email format
            if not self._is_valid_email(email):
                logger.warning(f"Invalid email format: {email}")
                return None

            # Validate message length
            if len(message) < 10:
                logger.warning("Message too short")
                return None

            if len(message) > 5000:
                logger.warning("Message too long, truncating")
                message = message[:5000]

            logger.info(
                f"Parsed web form submission from {email}",
                extra={
                    "email": email,
                    "category": category,
                    "priority": priority
                }
            )

            return {
                "name": name,
                "email": email,
                "message": message,
                "subject": subject,
                "category": category,
                "priority": priority,
                "timestamp": datetime.utcnow().isoformat(),
                "submission_id": str(uuid4())
            }

        except Exception as e:
            logger.error(f"Error parsing form submission: {str(e)}")
            return None

    def _is_valid_email(self, email: str) -> bool:
        """Validate email format"""
        import re
        pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        return bool(re.match(pattern, email))

    async def send_confirmation_email(
        self,
        to_email: str,
        name: str,
        ticket_number: str
    ) -> bool:
        """
        Send confirmation email to customer.

        Args:
            to_email: Customer email
            name: Customer name
            ticket_number: Ticket reference number

        Returns:
            True if sent successfully
        """
        try:
            # In production, use email service (SendGrid, SES, etc.)
            # For now, just log
            logger.info(
                f"Confirmation email sent to {to_email}",
                extra={
                    "email": to_email,
                    "ticket_number": ticket_number
                }
            )

            # Email content would be:
            # Subject: Your Support Request - {ticket_number}
            # Body:
            # Hi {name},
            #
            # Thank you for contacting TechFlow Support!
            #
            # We've received your request and assigned it ticket number: {ticket_number}
            #
            # Our team will review your inquiry and respond within 24 hours.
            # You can check the status of your ticket at any time using the ticket number above.
            #
            # Best regards,
            # TechFlow Support Team

            return True

        except Exception as e:
            logger.error(f"Error sending confirmation email: {str(e)}")
            return False

    def validate_recaptcha(self, recaptcha_token: str) -> bool:
        """
        Validate Google reCAPTCHA token.

        Args:
            recaptcha_token: reCAPTCHA response token

        Returns:
            True if valid
        """
        try:
            import requests

            secret_key = os.getenv("RECAPTCHA_SECRET_KEY")
            if not secret_key:
                logger.warning("reCAPTCHA not configured, skipping validation")
                return True

            response = requests.post(
                'https://www.google.com/recaptcha/api/siteverify',
                data={
                    'secret': secret_key,
                    'response': recaptcha_token
                },
                timeout=5
            )

            result = response.json()
            is_valid = result.get('success', False)

            if not is_valid:
                logger.warning(f"reCAPTCHA validation failed: {result.get('error-codes')}")

            return is_valid

        except Exception as e:
            logger.error(f"Error validating reCAPTCHA: {str(e)}")
            return False

    def sanitize_input(self, text: str) -> str:
        """
        Sanitize user input to prevent XSS.

        Args:
            text: User input text

        Returns:
            Sanitized text
        """
        import html

        # HTML escape
        text = html.escape(text)

        # Remove any script tags
        text = text.replace('<script>', '').replace('</script>', '')

        return text

    def get_form_categories(self) -> list:
        """Get available form categories"""
        return [
            {"value": "general", "label": "General Inquiry"},
            {"value": "technical", "label": "Technical Issue"},
            {"value": "billing", "label": "Billing Question"},
            {"value": "feature", "label": "Feature Request"},
            {"value": "bug", "label": "Bug Report"},
            {"value": "account", "label": "Account Help"}
        ]

    def get_priority_levels(self) -> list:
        """Get available priority levels"""
        return [
            {"value": "low", "label": "Low - General question"},
            {"value": "medium", "label": "Medium - Need help soon"},
            {"value": "high", "label": "High - Blocking my work"},
            {"value": "critical", "label": "Critical - System down"}
        ]


# Singleton instance
_webform_handler: Optional[WebFormHandler] = None


def get_webform_handler() -> WebFormHandler:
    """Get or create web form handler singleton"""
    global _webform_handler

    if _webform_handler is None:
        _webform_handler = WebFormHandler()

    return _webform_handler
