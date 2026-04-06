"""
Customer Success FTE - Kafka Client
Event streaming for unified message queue
"""

import os
import json
import logging
from typing import Dict, Optional, Callable, Any
from datetime import datetime
import asyncio

from aiokafka import AIOKafkaProducer, AIOKafkaConsumer
from aiokafka.errors import KafkaError

logger = logging.getLogger(__name__)


class KafkaTopics:
    """Kafka topic names"""
    TICKETS_INCOMING = "fte.tickets.incoming"
    CHANNEL_EMAIL_INBOUND = "fte.channels.email.inbound"
    CHANNEL_WHATSAPP_INBOUND = "fte.channels.whatsapp.inbound"
    CHANNEL_WEBFORM_INBOUND = "fte.channels.webform.inbound"
    ESCALATIONS = "fte.escalations"
    METRICS = "fte.metrics"
    DLQ = "fte.dlq"  # Dead letter queue


class KafkaClient:
    """
    Kafka client for producing and consuming messages
    """

    def __init__(self):
        """Initialize Kafka client"""
        self.bootstrap_servers = os.getenv(
            "KAFKA_BOOTSTRAP_SERVERS",
            "localhost:9092"
        )
        self.producer: Optional[AIOKafkaProducer] = None
        self.consumers: Dict[str, AIOKafkaConsumer] = {}

        logger.info(f"Kafka client initialized with servers: {self.bootstrap_servers}")

    async def start_producer(self):
        """Start Kafka producer"""
        try:
            self.producer = AIOKafkaProducer(
                bootstrap_servers=self.bootstrap_servers,
                value_serializer=lambda v: json.dumps(v).encode('utf-8'),
                compression_type='gzip',
                acks='all',  # Wait for all replicas
                retries=3,
                max_in_flight_requests_per_connection=5
            )

            await self.producer.start()
            logger.info("Kafka producer started")

        except Exception as e:
            logger.error(f"Error starting Kafka producer: {str(e)}")
            raise

    async def stop_producer(self):
        """Stop Kafka producer"""
        if self.producer:
            await self.producer.stop()
            logger.info("Kafka producer stopped")

    async def publish_message(
        self,
        topic: str,
        message: Dict,
        key: Optional[str] = None
    ) -> bool:
        """
        Publish message to Kafka topic.

        Args:
            topic: Kafka topic name
            message: Message payload (will be JSON serialized)
            key: Optional message key for partitioning

        Returns:
            True if published successfully
        """
        try:
            if not self.producer:
                await self.start_producer()

            # Add metadata
            message['_kafka_timestamp'] = datetime.utcnow().isoformat()

            # Publish
            key_bytes = key.encode('utf-8') if key else None

            await self.producer.send_and_wait(
                topic,
                value=message,
                key=key_bytes
            )

            logger.info(
                f"Message published to {topic}",
                extra={
                    "topic": topic,
                    "key": key,
                    "message_type": message.get('type')
                }
            )

            return True

        except KafkaError as e:
            logger.error(f"Kafka error publishing to {topic}: {str(e)}")
            return False
        except Exception as e:
            logger.error(f"Error publishing to {topic}: {str(e)}")
            return False

    async def publish_incoming_ticket(
        self,
        customer_email: str,
        customer_name: str,
        message: str,
        channel: str,
        phone: Optional[str] = None,
        subject: Optional[str] = None,
        priority: str = "medium",
        category: Optional[str] = None,
        external_message_id: Optional[str] = None
    ) -> bool:
        """
        Publish incoming ticket to unified queue.

        Args:
            customer_email: Customer email
            customer_name: Customer name
            message: Customer message
            channel: Source channel
            phone: Phone number (for WhatsApp)
            subject: Email subject
            priority: Ticket priority
            category: Ticket category
            external_message_id: External message ID

        Returns:
            True if published
        """
        payload = {
            "type": "incoming_ticket",
            "customer_email": customer_email,
            "customer_name": customer_name,
            "message": message,
            "channel": channel,
            "phone": phone,
            "subject": subject,
            "priority": priority,
            "category": category,
            "external_message_id": external_message_id,
            "timestamp": datetime.utcnow().isoformat()
        }

        return await self.publish_message(
            topic=KafkaTopics.TICKETS_INCOMING,
            message=payload,
            key=customer_email
        )

    async def publish_escalation(
        self,
        ticket_id: str,
        conversation_id: str,
        customer_email: str,
        reason: str,
        urgency: str,
        channel: str
    ) -> bool:
        """
        Publish escalation event.

        Args:
            ticket_id: Ticket UUID
            conversation_id: Conversation UUID
            customer_email: Customer email
            reason: Escalation reason
            urgency: Escalation urgency
            channel: Source channel

        Returns:
            True if published
        """
        payload = {
            "type": "escalation",
            "ticket_id": ticket_id,
            "conversation_id": conversation_id,
            "customer_email": customer_email,
            "reason": reason,
            "urgency": urgency,
            "channel": channel,
            "timestamp": datetime.utcnow().isoformat()
        }

        return await self.publish_message(
            topic=KafkaTopics.ESCALATIONS,
            message=payload,
            key=ticket_id
        )

    async def publish_metrics(
        self,
        metric_type: str,
        channel: str,
        data: Dict
    ) -> bool:
        """
        Publish metrics event.

        Args:
            metric_type: Type of metric
            channel: Channel name
            data: Metric data

        Returns:
            True if published
        """
        payload = {
            "type": metric_type,
            "channel": channel,
            "data": data,
            "timestamp": datetime.utcnow().isoformat()
        }

        return await self.publish_message(
            topic=KafkaTopics.METRICS,
            message=payload
        )

    async def publish_to_dlq(
        self,
        original_topic: str,
        message: Dict,
        error: str
    ) -> bool:
        """
        Publish failed message to dead letter queue.

        Args:
            original_topic: Original topic name
            message: Failed message
            error: Error description

        Returns:
            True if published
        """
        payload = {
            "original_topic": original_topic,
            "message": message,
            "error": error,
            "timestamp": datetime.utcnow().isoformat()
        }

        return await self.publish_message(
            topic=KafkaTopics.DLQ,
            message=payload
        )

    async def start_consumer(
        self,
        topic: str,
        group_id: str,
        handler: Callable[[Dict], Any]
    ):
        """
        Start Kafka consumer for a topic.

        Args:
            topic: Topic to consume from
            group_id: Consumer group ID
            handler: Async function to handle messages
        """
        try:
            consumer = AIOKafkaConsumer(
                topic,
                bootstrap_servers=self.bootstrap_servers,
                group_id=group_id,
                value_deserializer=lambda m: json.loads(m.decode('utf-8')),
                auto_offset_reset='earliest',
                enable_auto_commit=True,
                max_poll_records=10
            )

            await consumer.start()
            self.consumers[topic] = consumer

            logger.info(f"Consumer started for topic {topic}, group {group_id}")

            # Consume messages
            try:
                async for msg in consumer:
                    try:
                        logger.info(
                            f"Received message from {topic}",
                            extra={
                                "topic": topic,
                                "partition": msg.partition,
                                "offset": msg.offset
                            }
                        )

                        # Handle message
                        await handler(msg.value)

                    except Exception as e:
                        logger.error(
                            f"Error handling message from {topic}: {str(e)}",
                            exc_info=True
                        )

                        # Send to DLQ
                        await self.publish_to_dlq(
                            original_topic=topic,
                            message=msg.value,
                            error=str(e)
                        )

            except asyncio.CancelledError:
                logger.info(f"Consumer for {topic} cancelled")

        except Exception as e:
            logger.error(f"Error starting consumer for {topic}: {str(e)}")
            raise

    async def stop_consumer(self, topic: str):
        """Stop consumer for a topic"""
        if topic in self.consumers:
            await self.consumers[topic].stop()
            del self.consumers[topic]
            logger.info(f"Consumer stopped for topic {topic}")

    async def stop_all_consumers(self):
        """Stop all consumers"""
        for topic in list(self.consumers.keys()):
            await self.stop_consumer(topic)

    async def close(self):
        """Close all Kafka connections"""
        await self.stop_all_consumers()
        await self.stop_producer()
        logger.info("Kafka client closed")


# Singleton instance
_kafka_client: Optional[KafkaClient] = None


async def get_kafka_client() -> KafkaClient:
    """Get or create Kafka client singleton"""
    global _kafka_client

    if _kafka_client is None:
        _kafka_client = KafkaClient()
        await _kafka_client.start_producer()

    return _kafka_client


async def close_kafka_client():
    """Close Kafka client"""
    global _kafka_client

    if _kafka_client:
        await _kafka_client.close()
        _kafka_client = None
