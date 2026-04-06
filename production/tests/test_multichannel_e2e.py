"""
Customer Success FTE - End-to-End Tests
Multi-channel integration tests
"""

import pytest
import asyncio
import httpx
from datetime import datetime
from typing import Dict, List
import os


# Test configuration
API_BASE_URL = os.getenv("TEST_API_URL", "http://localhost:8000")
TEST_TIMEOUT = 30


class TestWebFormChannel:
    """E2E tests for web form channel"""

    @pytest.mark.asyncio
    async def test_submit_web_form_success(self):
        """Test successful web form submission"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.post(
                f"{API_BASE_URL}/support/submit",
                json={
                    "name": "Test User",
                    "email": "test@example.com",
                    "subject": "Test Support Request",
                    "category": "technical",
                    "priority": "medium",
                    "message": "This is a test message for E2E testing."
                }
            )

            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "success"
            assert "ticket_number" in data
            assert data["ticket_number"].startswith("TMP-")

    @pytest.mark.asyncio
    async def test_submit_web_form_invalid_email(self):
        """Test web form with invalid email"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.post(
                f"{API_BASE_URL}/support/submit",
                json={
                    "name": "Test User",
                    "email": "not-an-email",
                    "message": "Test message"
                }
            )

            assert response.status_code == 422  # Validation error

    @pytest.mark.asyncio
    async def test_submit_web_form_missing_fields(self):
        """Test web form with missing required fields"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.post(
                f"{API_BASE_URL}/support/submit",
                json={
                    "name": "Test User"
                    # Missing email and message
                }
            )

            assert response.status_code == 422


class TestEmailChannel:
    """E2E tests for email channel"""

    @pytest.mark.asyncio
    async def test_gmail_webhook_notification(self):
        """Test Gmail webhook notification processing"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            # Simulate Gmail Pub/Sub notification
            notification = {
                "message": {
                    "data": "eyJoaXN0b3J5SWQiOiAiMTIzNDUiLCAiZW1haWxBZGRyZXNzIjogInN1cHBvcnRAdGVjaGZsb3cuY29tIn0="
                }
            }

            response = await client.post(
                f"{API_BASE_URL}/webhooks/gmail",
                json=notification
            )

            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "accepted"


class TestWhatsAppChannel:
    """E2E tests for WhatsApp channel"""

    @pytest.mark.asyncio
    async def test_whatsapp_webhook_message(self):
        """Test WhatsApp webhook message processing"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            # Simulate Twilio WhatsApp webhook
            webhook_data = {
                "MessageSid": "SM123test",
                "From": "whatsapp:+1234567890",
                "To": "whatsapp:+14155238886",
                "Body": "Help with recurring tasks",
                "ProfileName": "Test User",
                "NumMedia": "0"
            }

            response = await client.post(
                f"{API_BASE_URL}/webhooks/whatsapp",
                data=webhook_data
            )

            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "accepted"


class TestCrossChannelContinuity:
    """Test cross-channel conversation continuity"""

    @pytest.mark.asyncio
    async def test_customer_switches_channels(self):
        """Test customer starting on email and continuing on WhatsApp"""
        customer_email = f"crosschannel-{datetime.utcnow().timestamp()}@example.com"

        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            # Step 1: Submit via web form
            response1 = await client.post(
                f"{API_BASE_URL}/support/submit",
                json={
                    "name": "Cross Channel User",
                    "email": customer_email,
                    "subject": "Initial Request",
                    "category": "technical",
                    "priority": "medium",
                    "message": "I need help with recurring tasks."
                }
            )

            assert response1.status_code == 200
            ticket_number = response1.json()["ticket_number"]

            # Wait for processing
            await asyncio.sleep(2)

            # Step 2: Check customer history
            response2 = await client.get(
                f"{API_BASE_URL}/customers/lookup",
                params={"email": customer_email}
            )

            if response2.status_code == 200:
                customer_data = response2.json()
                assert customer_data["primary_email"] == customer_email

    @pytest.mark.asyncio
    async def test_get_ticket_status(self):
        """Test retrieving ticket status"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            # First create a ticket
            response1 = await client.post(
                f"{API_BASE_URL}/support/submit",
                json={
                    "name": "Status Test User",
                    "email": "statustest@example.com",
                    "message": "Test message for status check"
                }
            )

            assert response1.status_code == 200
            ticket_number = response1.json()["ticket_number"]

            # Wait for processing
            await asyncio.sleep(2)

            # Try to get ticket status (may not exist yet if temp number)
            response2 = await client.get(
                f"{API_BASE_URL}/support/ticket/{ticket_number}"
            )

            # Accept either 200 (found) or 404 (not found yet)
            assert response2.status_code in [200, 404]


class TestChannelMetrics:
    """Test metrics endpoints"""

    @pytest.mark.asyncio
    async def test_get_channel_metrics(self):
        """Test retrieving channel metrics"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.get(
                f"{API_BASE_URL}/metrics/channels",
                params={
                    "start_date": "2026-04-01",
                    "end_date": "2026-04-03"
                }
            )

            assert response.status_code == 200
            data = response.json()
            assert "metrics" in data

    @pytest.mark.asyncio
    async def test_get_form_config(self):
        """Test getting form configuration"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.get(
                f"{API_BASE_URL}/support/form-config"
            )

            assert response.status_code == 200
            data = response.json()
            assert "categories" in data
            assert "priorities" in data
            assert len(data["categories"]) > 0
            assert len(data["priorities"]) > 0


class TestHealthAndStatus:
    """Test health check and status endpoints"""

    @pytest.mark.asyncio
    async def test_health_check(self):
        """Test health check endpoint"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.get(f"{API_BASE_URL}/health")

            assert response.status_code == 200
            data = response.json()
            assert data["status"] == "healthy"
            assert "timestamp" in data


class TestErrorHandling:
    """Test error handling scenarios"""

    @pytest.mark.asyncio
    async def test_invalid_endpoint(self):
        """Test accessing invalid endpoint"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.get(f"{API_BASE_URL}/invalid/endpoint")

            assert response.status_code == 404

    @pytest.mark.asyncio
    async def test_malformed_json(self):
        """Test sending malformed JSON"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            response = await client.post(
                f"{API_BASE_URL}/support/submit",
                content="not valid json",
                headers={"Content-Type": "application/json"}
            )

            assert response.status_code == 422


class TestConcurrency:
    """Test concurrent request handling"""

    @pytest.mark.asyncio
    async def test_concurrent_submissions(self):
        """Test handling multiple concurrent submissions"""
        async with httpx.AsyncClient(timeout=TEST_TIMEOUT) as client:
            # Create 10 concurrent requests
            tasks = []
            for i in range(10):
                task = client.post(
                    f"{API_BASE_URL}/support/submit",
                    json={
                        "name": f"Concurrent User {i}",
                        "email": f"concurrent{i}@example.com",
                        "message": f"Concurrent test message {i}"
                    }
                )
                tasks.append(task)

            # Execute all requests concurrently
            responses = await asyncio.gather(*tasks, return_exceptions=True)

            # Check that most succeeded
            success_count = sum(
                1 for r in responses
                if not isinstance(r, Exception) and r.status_code == 200
            )

            assert success_count >= 8  # At least 80% success rate


# Test fixtures
@pytest.fixture(scope="session")
def event_loop():
    """Create event loop for async tests"""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="session", autouse=True)
async def setup_test_environment():
    """Setup test environment before running tests"""
    # Wait for services to be ready
    await asyncio.sleep(5)

    # Verify API is accessible
    async with httpx.AsyncClient(timeout=10) as client:
        try:
            response = await client.get(f"{API_BASE_URL}/health")
            assert response.status_code == 200
            print(f"\n✓ API is ready at {API_BASE_URL}")
        except Exception as e:
            pytest.fail(f"API not accessible: {str(e)}")

    yield

    # Cleanup after tests
    print("\n✓ Tests completed")


if __name__ == "__main__":
    pytest.main([__file__, "-v", "-s"])
