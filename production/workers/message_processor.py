"""
Customer Success FTE - Message Processor Worker
Kafka consumer that processes incoming tickets with the agent
"""

import asyncio
import logging
from typing import Dict
from datetime import datetime, date
import os

from kafka_client import get_kafka_client, KafkaTopics
from agent.customer_success_agent import get_agent
from database.queries import (
    DatabaseClient,
    CustomerQueries,
    ConversationQueries,
    MessageQueries,
    MetricsQueries
)

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class MessageProcessor:
    """
    Processes incoming customer messages from Kafka queue
    """

    def __init__(self):
        """Initialize message processor"""
        self.db = DatabaseClient()
        self.agent = None
        self.kafka = None
        self.metrics_cache = {}

    async def initialize(self):
        """Initialize connections"""
        await self.db.connect()
        self.agent = await get_agent()
        self.kafka = await get_kafka_client()
        logger.info("Message processor initialized")

    async def shutdown(self):
        """Cleanup resources"""
        await self.db.close()
        logger.info("Message processor shutdown")

    async def process_incoming_ticket(self, message: Dict):
        """
        Process incoming ticket message.

        Args:
            message: Kafka message payload
        """
        start_time = datetime.utcnow()

        try:
            # Extract message data
            customer_email = message.get('customer_email')
            customer_name = message.get('customer_name')
            customer_message = message.get('message')
            channel = message.get('channel')
            phone = message.get('phone')
            subject = message.get('subject')
            priority = message.get('priority', 'medium')
            category = message.get('category')
            external_message_id = message.get('external_message_id')

            logger.info(
                f"Processing ticket from {customer_email} via {channel}",
                extra={
                    "customer_email": customer_email,
                    "channel": channel,
                    "priority": priority
                }
            )

            # Process with agent
            result = await self.agent.handle_customer_message(
                customer_email=customer_email,
                customer_name=customer_name,
                message=customer_message,
                channel=channel,
                phone=phone,
                subject=subject,
                external_message_id=external_message_id
            )

            # Calculate processing time
            processing_time = (datetime.utcnow() - start_time).total_seconds()

            # Update metrics
            await self._update_metrics(
                channel=channel,
                processing_time=processing_time,
                status=result.get('status')
            )

            logger.info(
                f"Ticket processed successfully in {processing_time:.2f}s",
                extra={
                    "customer_email": customer_email,
                    "channel": channel,
                    "processing_time": processing_time,
                    "status": result.get('status')
                }
            )

        except Exception as e:
            logger.error(
                f"Error processing ticket: {str(e)}",
                extra={
                    "customer_email": message.get('customer_email'),
                    "channel": message.get('channel')
                },
                exc_info=True
            )

            # Send to DLQ
            await self.kafka.publish_to_dlq(
                original_topic=KafkaTopics.TICKETS_INCOMING,
                message=message,
                error=str(e)
            )

    async def _update_metrics(
        self,
        channel: str,
        processing_time: float,
        status: str
    ):
        """
        Update metrics cache and publish to Kafka.

        Args:
            channel: Channel name
            processing_time: Processing time in seconds
            status: Processing status
        """
        try:
            today = date.today()
            cache_key = f"{today}_{channel}"

            if cache_key not in self.metrics_cache:
                self.metrics_cache[cache_key] = {
                    "total_conversations": 0,
                    "resolved_by_agent": 0,
                    "escalated_to_human": 0,
                    "total_processing_time": 0.0,
                    "processing_times": []
                }

            metrics = self.metrics_cache[cache_key]
            metrics["total_conversations"] += 1
            metrics["total_processing_time"] += processing_time
            metrics["processing_times"].append(processing_time)

            if status == "success":
                metrics["resolved_by_agent"] += 1
            elif status == "escalated":
                metrics["escalated_to_human"] += 1

            # Publish to Kafka every 10 messages
            if metrics["total_conversations"] % 10 == 0:
                await self.kafka.publish_metrics(
                    metric_type="conversation_processed",
                    channel=channel,
                    data={
                        "total": metrics["total_conversations"],
                        "resolved": metrics["resolved_by_agent"],
                        "escalated": metrics["escalated_to_human"],
                        "avg_processing_time": metrics["total_processing_time"] / metrics["total_conversations"]
                    }
                )

        except Exception as e:
            logger.error(f"Error updating metrics: {str(e)}")

    async def flush_metrics_to_db(self):
        """Flush cached metrics to database (run periodically)"""
        try:
            metrics_queries = MetricsQueries(self.db)

            for cache_key, metrics in self.metrics_cache.items():
                date_str, channel = cache_key.split('_', 1)
                metric_date = date.fromisoformat(date_str)

                # Calculate averages
                avg_processing_time = (
                    metrics["total_processing_time"] / metrics["total_conversations"]
                    if metrics["total_conversations"] > 0 else 0.0
                )

                # Record in database
                await metrics_queries.record_daily_metrics(
                    metric_date=metric_date,
                    channel=channel,
                    total_conversations=metrics["total_conversations"],
                    resolved_by_agent=metrics["resolved_by_agent"],
                    escalated_to_human=metrics["escalated_to_human"],
                    avg_response_time=avg_processing_time,
                    avg_sentiment=0.5  # Will be calculated from conversation data
                )

            logger.info(f"Flushed {len(self.metrics_cache)} metric entries to database")

            # Clear cache
            self.metrics_cache.clear()

        except Exception as e:
            logger.error(f"Error flushing metrics to database: {str(e)}")

    async def run(self):
        """Run the message processor"""
        try:
            await self.initialize()

            # Start consuming from incoming tickets queue
            consumer_task = asyncio.create_task(
                self.kafka.start_consumer(
                    topic=KafkaTopics.TICKETS_INCOMING,
                    group_id="message-processor-group",
                    handler=self.process_incoming_ticket
                )
            )

            # Start periodic metrics flush (every 5 minutes)
            async def periodic_metrics_flush():
                while True:
                    await asyncio.sleep(300)  # 5 minutes
                    await self.flush_metrics_to_db()

            metrics_task = asyncio.create_task(periodic_metrics_flush())

            logger.info("Message processor running")

            # Wait for tasks
            await asyncio.gather(consumer_task, metrics_task)

        except KeyboardInterrupt:
            logger.info("Received shutdown signal")
        except Exception as e:
            logger.error(f"Error in message processor: {str(e)}", exc_info=True)
        finally:
            await self.shutdown()


async def main():
    """Main entry point"""
    processor = MessageProcessor()
    await processor.run()


if __name__ == "__main__":
    asyncio.run(main())
