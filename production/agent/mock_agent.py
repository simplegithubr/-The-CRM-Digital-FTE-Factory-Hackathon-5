"""
Mock Agent for Demo - No API Calls
"""

class MockAgent:
    """Simple mock agent that generates responses without API calls"""

    def __init__(self):
        self.responses = {
            'login': "To reset your password, please visit https://techflow.com/reset-password and follow the instructions. You'll receive a reset link via email within 5 minutes.",
            'password': "To reset your password, please visit https://techflow.com/reset-password and follow the instructions. You'll receive a reset link via email within 5 minutes.",
            'billing': "For billing inquiries, please contact our billing team at billing@techflow.com or call +1 (415) 523-8886. Our team is available Monday-Friday, 9 AM - 5 PM PST.",
            'technical': "Thank you for reporting this technical issue. Our engineering team has been notified and will investigate. You should receive an update within 24 hours.",
            'account': "For account-related questions, please email support@techflow.com with your account details. Our team will respond within 4 hours.",
            'default': "Thank you for contacting TechFlow Support! Your request has been received and assigned ticket number {ticket}. Our AI agent is analyzing your query and will provide a detailed response shortly. For urgent matters, please call +1 (415) 523-8886."
        }

    def handle_customer_query(self, customer_email, customer_name, message, channel, subject=None):
        """Generate mock response based on keywords"""
        message_lower = message.lower()

        # Detect keywords and generate appropriate response
        if 'login' in message_lower or 'log in' in message_lower:
            response = self.responses['login']
        elif 'password' in message_lower or 'reset' in message_lower:
            response = self.responses['password']
        elif 'billing' in message_lower or 'payment' in message_lower or 'invoice' in message_lower:
            response = self.responses['billing']
        elif 'bug' in message_lower or 'error' in message_lower or 'issue' in message_lower:
            response = self.responses['technical']
        elif 'account' in message_lower:
            response = self.responses['account']
        else:
            response = self.responses['default'].format(ticket='TMP-' + str(hash(message) % 100000000))

        # Format based on channel
        if channel == 'whatsapp':
            # Shorter for WhatsApp
            response = response[:250] + "..." if len(response) > 250 else response

        return {
            'response': response,
            'channel': channel,
            'customer_email': customer_email
        }
