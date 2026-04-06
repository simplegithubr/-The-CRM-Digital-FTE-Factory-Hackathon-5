# 📖 Quick Reference Guide

**Customer Success Digital FTE - Developer Cheat Sheet**

---

## 🚀 Quick Start Commands

```bash
# Clone and setup
cd production
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt

# Start all services
docker-compose up -d

# Check status
docker-compose ps

# View logs
docker-compose logs -f api
docker-compose logs -f worker
```

---

## 🔧 Common Operations

### Local Development

```bash
# Start services
make dev

# Run tests
make test

# Run specific tests
pytest tests/test_agent.py -v
pytest tests/test_channels.py::TestGmailHandler -v

# Format code
make format

# Clean temporary files
make clean
```

### Database Operations

```bash
# Access database
make db-shell

# Run migrations
make migrate

# Create new migration
python database/migrate.py create add_new_column

# Reset database (WARNING: deletes all data)
make db-reset
```

### Docker Operations

```bash
# Build image
docker build -t customer-success-fte:latest .

# Start services
docker-compose up -d

# Stop services
docker-compose down

# Restart specific service
docker-compose restart api

# View logs
docker-compose logs -f api
docker-compose logs -f worker
```

---

## 📡 API Endpoints

### Health & Status

```bash
# Health check
curl http://localhost:8000/health

# Get form configuration
curl http://localhost:8000/support/form-config
```

### Support Form

```bash
# Submit support request
curl -X POST http://localhost:8000/support/submit \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "subject": "Need Help",
    "category": "technical",
    "priority": "medium",
    "message": "How do I create a recurring task?"
  }'

# Get ticket status
curl http://localhost:8000/support/ticket/TKT-00010001
```

### Customer Lookup

```bash
# Lookup customer by email
curl "http://localhost:8000/customers/lookup?email=john@example.com"
```

### Metrics

```bash
# Get channel metrics
curl "http://localhost:8000/metrics/channels?start_date=2026-04-01&end_date=2026-04-03"

# Get metrics for specific channel
curl "http://localhost:8000/metrics/channels?start_date=2026-04-01&end_date=2026-04-03&channel=email"
```

### Webhooks

```bash
# Gmail webhook (simulated)
curl -X POST http://localhost:8000/webhooks/gmail \
  -H "Content-Type: application/json" \
  -d '{
    "message": {
      "data": "eyJoaXN0b3J5SWQiOiAiMTIzNDUiLCAiZW1haWxBZGRyZXNzIjogInN1cHBvcnRAdGVjaGZsb3cuY29tIn0="
    }
  }'

# WhatsApp webhook (simulated)
curl -X POST http://localhost:8000/webhooks/whatsapp \
  -d "MessageSid=SM123" \
  -d "From=whatsapp:+1234567890" \
  -d "To=whatsapp:+14155238886" \
  -d "Body=Help with recurring tasks" \
  -d "ProfileName=John Doe" \
  -d "NumMedia=0"
```

---

## 🧪 Testing Commands

### Unit Tests

```bash
# All unit tests
pytest tests/test_agent.py tests/test_channels.py -v

# Specific test class
pytest tests/test_agent.py::TestSentimentAnalysis -v

# Specific test
pytest tests/test_agent.py::TestSentimentAnalysis::test_very_negative_sentiment -v

# With coverage
pytest tests/ --cov=. --cov-report=html
```

### E2E Tests

```bash
# All E2E tests
pytest tests/test_multichannel_e2e.py -v -s

# Specific test class
pytest tests/test_multichannel_e2e.py::TestWebFormChannel -v
```

### Load Testing

```bash
# Quick load test (10 users, 1 minute)
locust -f tests/load_test.py --host=http://localhost:8000 \
  --users 10 --spawn-rate 2 --run-time 1m --headless

# Medium load (50 users, 5 minutes)
locust -f tests/load_test.py --host=http://localhost:8000 \
  --users 50 --spawn-rate 5 --run-time 5m --headless

# Heavy load (200 users, 10 minutes)
locust -f tests/load_test.py --host=http://localhost:8000 \
  --users 200 --spawn-rate 10 --run-time 10m --headless

# With web UI
locust -f tests/load_test.py --host=http://localhost:8000
# Open http://localhost:8089

# 24-hour test
make test-24h
```

---

## ☸️ Kubernetes Commands

### Deployment

```bash
# Deploy everything
make k8s-deploy

# Or manually:
kubectl apply -f k8s/namespace.yaml
kubectl apply -f k8s/configmap.yaml
kubectl apply -f k8s/secrets.yaml
kubectl apply -f k8s/deployment-api.yaml
kubectl apply -f k8s/deployment-worker.yaml
kubectl apply -f k8s/service.yaml
kubectl apply -f k8s/ingress.yaml
kubectl apply -f k8s/hpa.yaml
```

### Status & Monitoring

```bash
# Check all resources
kubectl get all -n customer-success-fte

# Check pods
kubectl get pods -n customer-success-fte

# Check deployments
kubectl get deployments -n customer-success-fte

# Check services
kubectl get svc -n customer-success-fte

# Check HPA
kubectl get hpa -n customer-success-fte

# Check ingress
kubectl get ingress -n customer-success-fte
```

### Logs

```bash
# All logs
kubectl logs -f -l app=customer-success-fte -n customer-success-fte

# API logs
kubectl logs -f deployment/fte-api -n customer-success-fte

# Worker logs
kubectl logs -f deployment/fte-worker -n customer-success-fte

# Specific pod
kubectl logs -f <pod-name> -n customer-success-fte

# Previous pod logs (if crashed)
kubectl logs --previous <pod-name> -n customer-success-fte
```

### Debugging

```bash
# Describe pod
kubectl describe pod <pod-name> -n customer-success-fte

# Get events
kubectl get events -n customer-success-fte --sort-by='.lastTimestamp'

# Execute command in pod
kubectl exec -it <pod-name> -n customer-success-fte -- /bin/bash

# Port forward
kubectl port-forward svc/fte-api-service 8000:80 -n customer-success-fte
```

### Scaling

```bash
# Manual scaling
kubectl scale deployment/fte-api --replicas=5 -n customer-success-fte
kubectl scale deployment/fte-worker --replicas=10 -n customer-success-fte

# Check HPA status
kubectl describe hpa fte-api-hpa -n customer-success-fte
```

### Updates

```bash
# Update image
kubectl set image deployment/fte-api \
  api=your-registry/customer-success-fte:1.0.1 \
  -n customer-success-fte

# Check rollout status
kubectl rollout status deployment/fte-api -n customer-success-fte

# Rollback
kubectl rollout undo deployment/fte-api -n customer-success-fte

# Restart deployment
kubectl rollout restart deployment/fte-api -n customer-success-fte
```

### Cleanup

```bash
# Delete everything
kubectl delete namespace customer-success-fte

# Or use make
make k8s-delete
```

---

## 🗄️ Database Queries

### Common Queries

```sql
-- Check recent tickets
SELECT ticket_number, status, channel, priority, created_at
FROM tickets
ORDER BY created_at DESC
LIMIT 10;

-- Check active conversations
SELECT conversation_id, channel, status, sentiment_score
FROM conversations
WHERE status = 'open'
ORDER BY created_at DESC;

-- Check escalations
SELECT e.escalation_id, e.reason, e.urgency, t.ticket_number, c.primary_email
FROM escalations e
JOIN tickets t ON e.ticket_id = t.ticket_id
JOIN customers c ON t.customer_id = c.customer_id
WHERE e.status = 'pending'
ORDER BY e.created_at DESC;

-- Channel metrics
SELECT channel, COUNT(*) as total, 
       SUM(CASE WHEN status = 'resolved' THEN 1 ELSE 0 END) as resolved,
       SUM(CASE WHEN status = 'escalated' THEN 1 ELSE 0 END) as escalated
FROM conversations
WHERE created_at >= NOW() - INTERVAL '7 days'
GROUP BY channel;

-- Customer history
SELECT c.name, c.primary_email, COUNT(conv.conversation_id) as total_conversations
FROM customers c
LEFT JOIN conversations conv ON c.customer_id = conv.customer_id
GROUP BY c.customer_id, c.name, c.primary_email
ORDER BY total_conversations DESC
LIMIT 10;
```

---

## 📊 Kafka Commands

### Topic Management

```bash
# List topics
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-topics --list --bootstrap-server localhost:9092

# Describe topic
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-topics --describe --topic fte.tickets.incoming \
  --bootstrap-server localhost:9092

# Create topic
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-topics --create --topic fte.new.topic \
  --partitions 3 --replication-factor 1 \
  --bootstrap-server localhost:9092
```

### Consumer Groups

```bash
# List consumer groups
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-consumer-groups --list --bootstrap-server localhost:9092

# Describe consumer group
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-consumer-groups --describe \
  --group message-processor-group \
  --bootstrap-server localhost:9092

# Check lag
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-consumer-groups --describe \
  --group message-processor-group \
  --bootstrap-server localhost:9092 | grep LAG
```

### Message Inspection

```bash
# Consume messages from beginning
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-console-consumer --topic fte.tickets.incoming \
  --from-beginning --max-messages 10 \
  --bootstrap-server localhost:9092

# Consume latest messages
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-console-consumer --topic fte.tickets.incoming \
  --bootstrap-server localhost:9092
```

---

## 🔍 Troubleshooting

### Service Not Starting

```bash
# Check pod status
kubectl get pods -n customer-success-fte

# Check pod logs
kubectl logs <pod-name> -n customer-success-fte

# Describe pod for events
kubectl describe pod <pod-name> -n customer-success-fte

# Check resource usage
kubectl top pods -n customer-success-fte
```

### Database Connection Issues

```bash
# Test database connection
docker-compose exec postgres psql -U postgres -d fte_db -c "SELECT 1;"

# Check database logs
docker-compose logs postgres

# Verify connection string
echo $POSTGRES_HOST $POSTGRES_PORT $POSTGRES_DB
```

### Kafka Issues

```bash
# Check Kafka logs
docker-compose logs kafka

# Verify Kafka is running
docker-compose ps kafka

# Test Kafka connection
docker-compose exec kafka kafka-broker-api-versions \
  --bootstrap-server localhost:9092
```

### High Latency

```bash
# Check pod resource usage
kubectl top pods -n customer-success-fte

# Check HPA status
kubectl get hpa -n customer-success-fte

# Check database performance
# Run EXPLAIN ANALYZE on slow queries

# Check Kafka consumer lag
# See Kafka commands above
```

---

## 🔐 Security

### Secrets Management

```bash
# Create secret
kubectl create secret generic fte-secrets \
  --from-literal=OPENAI_API_KEY=sk-xxx \
  -n customer-success-fte

# Update secret
kubectl create secret generic fte-secrets \
  --from-literal=OPENAI_API_KEY=sk-new-key \
  --dry-run=client -o yaml | kubectl apply -f -

# View secret (base64 encoded)
kubectl get secret fte-secrets -n customer-success-fte -o yaml

# Decode secret
kubectl get secret fte-secrets -n customer-success-fte \
  -o jsonpath='{.data.OPENAI_API_KEY}' | base64 -d
```

---

## 📈 Performance Tuning

### Database Optimization

```sql
-- Create indexes
CREATE INDEX CONCURRENTLY idx_conversations_customer_status 
  ON conversations(customer_id, status);

-- Analyze tables
ANALYZE conversations;
ANALYZE messages;

-- Check slow queries
SELECT query, mean_exec_time, calls
FROM pg_stat_statements
ORDER BY mean_exec_time DESC
LIMIT 10;
```

### Kafka Optimization

```bash
# Increase partitions
kafka-topics --alter --topic fte.tickets.incoming \
  --partitions 10 --bootstrap-server localhost:9092

# Adjust consumer settings in deployment
# - fetch.min.bytes
# - fetch.max.wait.ms
# - max.poll.records
```

---

## 📞 Support

- **Documentation:** `/production/README.md`
- **Deployment Guide:** `/DEPLOYMENT_CHECKLIST.md`
- **Transition Summary:** `/TRANSITION_SUMMARY.md`
- **Complete Deliverables:** `/COMPLETE_DELIVERABLES.md`

---

**Quick Links:**
- API Docs: http://localhost:8000/docs
- Kafka UI: http://localhost:8080
- pgAdmin: http://localhost:5050

**Emergency Contacts:**
- Platform Team: platform@techflow.com
- On-Call: oncall@techflow.com
