"""
Customer Success FTE - Load Testing
Locust load testing script for performance validation
"""

from locust import HttpUser, task, between, events
import random
import json
from datetime import datetime


# Test data
CUSTOMER_NAMES = [
    "Alice Johnson", "Bob Smith", "Carol Williams", "David Brown",
    "Emma Davis", "Frank Miller", "Grace Wilson", "Henry Moore",
    "Iris Taylor", "Jack Anderson", "Kate Thomas", "Leo Jackson"
]

CUSTOMER_DOMAINS = [
    "example.com", "testcorp.com", "demo.io", "sample.net",
    "techco.com", "startup.io", "business.com", "company.net"
]

CATEGORIES = ["general", "technical", "billing", "feature", "bug", "account"]
PRIORITIES = ["low", "medium", "high", "critical"]

MESSAGES = [
    "How do I create a recurring task?",
    "I need help with mobile app syncing.",
    "Can you help me invite team members?",
    "How do I export my timesheet?",
    "I'm having trouble with Slack integration.",
    "What are the API rate limits?",
    "How do I reset my password?",
    "Can I use the app offline?",
    "How do I adjust notification settings?",
    "I need help with keyboard shortcuts.",
]

SUBJECTS = [
    "Support Request",
    "Technical Issue",
    "Feature Question",
    "Account Help",
    "Integration Problem",
    "General Inquiry"
]


class WebFormUser(HttpUser):
    """
    Simulates users submitting web form requests
    """
    wait_time = between(1, 5)  # Wait 1-5 seconds between tasks

    def on_start(self):
        """Initialize user session"""
        self.customer_email = self._generate_email()
        self.customer_name = random.choice(CUSTOMER_NAMES)

    def _generate_email(self):
        """Generate random email"""
        name = random.choice(CUSTOMER_NAMES).lower().replace(" ", ".")
        domain = random.choice(CUSTOMER_DOMAINS)
        timestamp = int(datetime.utcnow().timestamp())
        return f"{name}.{timestamp}@{domain}"

    @task(10)
    def submit_support_form(self):
        """Submit support form (most common task)"""
        payload = {
            "name": self.customer_name,
            "email": self.customer_email,
            "subject": random.choice(SUBJECTS),
            "category": random.choice(CATEGORIES),
            "priority": random.choice(PRIORITIES),
            "message": random.choice(MESSAGES)
        }

        with self.client.post(
            "/support/submit",
            json=payload,
            catch_response=True
        ) as response:
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "success":
                    response.success()
                else:
                    response.failure(f"Unexpected response: {data}")
            else:
                response.failure(f"Status code: {response.status_code}")

    @task(3)
    def get_form_config(self):
        """Get form configuration"""
        with self.client.get(
            "/support/form-config",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status code: {response.status_code}")

    @task(2)
    def health_check(self):
        """Health check endpoint"""
        with self.client.get(
            "/health",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                data = response.json()
                if data.get("status") == "healthy":
                    response.success()
                else:
                    response.failure("Service not healthy")
            else:
                response.failure(f"Status code: {response.status_code}")


class WhatsAppWebhookUser(HttpUser):
    """
    Simulates WhatsApp webhook requests from Twilio
    """
    wait_time = between(2, 8)

    @task
    def whatsapp_webhook(self):
        """Simulate WhatsApp webhook"""
        phone = f"+1{random.randint(2000000000, 9999999999)}"

        payload = {
            "MessageSid": f"SM{random.randint(100000, 999999)}",
            "From": f"whatsapp:{phone}",
            "To": "whatsapp:+14155238886",
            "Body": random.choice(MESSAGES),
            "ProfileName": random.choice(CUSTOMER_NAMES),
            "NumMedia": "0"
        }

        with self.client.post(
            "/webhooks/whatsapp",
            data=payload,
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status code: {response.status_code}")


class GmailWebhookUser(HttpUser):
    """
    Simulates Gmail webhook notifications
    """
    wait_time = between(3, 10)

    @task
    def gmail_webhook(self):
        """Simulate Gmail Pub/Sub notification"""
        history_id = str(random.randint(10000, 99999))

        # Base64 encoded notification data
        import base64
        notification_data = {
            "historyId": history_id,
            "emailAddress": "support@techflow.com"
        }
        encoded_data = base64.b64encode(
            json.dumps(notification_data).encode()
        ).decode()

        payload = {
            "message": {
                "data": encoded_data
            }
        }

        with self.client.post(
            "/webhooks/gmail",
            json=payload,
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status code: {response.status_code}")


class MixedChannelUser(HttpUser):
    """
    Simulates mixed usage across all channels
    """
    wait_time = between(1, 5)

    @task(5)
    def web_form(self):
        """Web form submission"""
        WebFormUser.submit_support_form(self)

    @task(3)
    def whatsapp(self):
        """WhatsApp webhook"""
        WhatsAppWebhookUser.whatsapp_webhook(self)

    @task(2)
    def gmail(self):
        """Gmail webhook"""
        GmailWebhookUser.gmail_webhook(self)

    @task(1)
    def health(self):
        """Health check"""
        WebFormUser.health_check(self)


# Event handlers for custom metrics
@events.test_start.add_listener
def on_test_start(environment, **kwargs):
    """Called when test starts"""
    print("\n" + "="*80)
    print("LOAD TEST STARTED")
    print("="*80)
    print(f"Target: {environment.host}")
    print(f"Users: {environment.runner.target_user_count if hasattr(environment.runner, 'target_user_count') else 'N/A'}")
    print("="*80 + "\n")


@events.test_stop.add_listener
def on_test_stop(environment, **kwargs):
    """Called when test stops"""
    print("\n" + "="*80)
    print("LOAD TEST COMPLETED")
    print("="*80)

    stats = environment.stats
    print(f"Total requests: {stats.total.num_requests}")
    print(f"Total failures: {stats.total.num_failures}")
    print(f"Average response time: {stats.total.avg_response_time:.2f}ms")
    print(f"Min response time: {stats.total.min_response_time:.2f}ms")
    print(f"Max response time: {stats.total.max_response_time:.2f}ms")
    print(f"Requests per second: {stats.total.total_rps:.2f}")
    print(f"Failure rate: {(stats.total.num_failures / stats.total.num_requests * 100) if stats.total.num_requests > 0 else 0:.2f}%")
    print("="*80 + "\n")


# Usage instructions:
"""
Run load tests:

1. Basic test (10 users, 1 minute):
   locust -f load_test.py --host=http://localhost:8000 --users 10 --spawn-rate 2 --run-time 1m --headless

2. Medium load (50 users, 5 minutes):
   locust -f load_test.py --host=http://localhost:8000 --users 50 --spawn-rate 5 --run-time 5m --headless

3. Heavy load (200 users, 10 minutes):
   locust -f load_test.py --host=http://localhost:8000 --users 200 --spawn-rate 10 --run-time 10m --headless

4. 24-hour continuous test (100 users):
   locust -f load_test.py --host=http://localhost:8000 --users 100 --spawn-rate 5 --run-time 24h --headless

5. Web UI mode (interactive):
   locust -f load_test.py --host=http://localhost:8000
   # Then open http://localhost:8089

6. Specific user class:
   locust -f load_test.py --host=http://localhost:8000 WebFormUser --users 20 --spawn-rate 2 --run-time 5m --headless

7. Mixed channels (recommended for realistic testing):
   locust -f load_test.py --host=http://localhost:8000 MixedChannelUser --users 100 --spawn-rate 10 --run-time 1h --headless

Performance targets:
- P95 latency < 3 seconds
- Success rate > 99%
- Throughput > 100 requests/second
- No memory leaks over 24 hours
"""
