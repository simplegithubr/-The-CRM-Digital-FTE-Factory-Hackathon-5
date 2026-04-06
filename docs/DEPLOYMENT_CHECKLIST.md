# 🚀 Production Deployment Checklist

**Customer Success Digital FTE**  
**Version:** 1.0.0

Use this checklist to ensure a smooth production deployment.

---

## Pre-Deployment Checklist

### 1. Environment Setup ✓

- [ ] OpenAI API key obtained and tested
- [ ] Twilio account created (for WhatsApp)
- [ ] Gmail API credentials configured (optional)
- [ ] Domain name registered (e.g., api.techflow.com)
- [ ] SSL certificate ready (or cert-manager configured)
- [ ] Kubernetes cluster provisioned
- [ ] kubectl configured and tested

### 2. Infrastructure Preparation ✓

- [ ] PostgreSQL 16 with pgvector available
- [ ] Kafka cluster running (or managed service)
- [ ] Container registry accessible
- [ ] Monitoring solution ready (Prometheus/Grafana)
- [ ] Log aggregation configured (ELK/Loki)
- [ ] Backup strategy defined

### 3. Configuration ✓

- [ ] `.env` file created from `.env.example`
- [ ] All secrets generated and secured
- [ ] ConfigMap values reviewed and updated
- [ ] Resource limits appropriate for cluster
- [ ] Auto-scaling thresholds configured
- [ ] Rate limits set appropriately

### 4. Security ✓

- [ ] Secrets stored in secure vault (not in git)
- [ ] TLS/SSL certificates configured
- [ ] Network policies defined
- [ ] RBAC roles configured
- [ ] API authentication enabled
- [ ] CORS origins restricted
- [ ] Rate limiting enabled

---

## Deployment Steps

### Step 1: Build and Push Docker Image

```bash
# Build image
cd production
docker build -t customer-success-fte:1.0.0 .

# Tag for registry
docker tag customer-success-fte:1.0.0 \
  your-registry.com/customer-success-fte:1.0.0

# Push to registry
docker push your-registry.com/customer-success-fte:1.0.0

# Update deployment manifests with new image
sed -i 's|customer-success-fte:latest|your-registry.com/customer-success-fte:1.0.0|g' \
  k8s/deployment-*.yaml
```

**Verification:**
- [ ] Image built successfully
- [ ] Image pushed to registry
- [ ] Image pullable from cluster

### Step 2: Create Kubernetes Namespace

```bash
kubectl apply -f k8s/namespace.yaml
kubectl get namespace customer-success-fte
```

**Verification:**
- [ ] Namespace created
- [ ] Namespace active

### Step 3: Configure Secrets

```bash
# Create secrets from environment variables
kubectl create secret generic fte-secrets \
  --from-literal=OPENAI_API_KEY=$OPENAI_API_KEY \
  --from-literal=POSTGRES_PASSWORD=$POSTGRES_PASSWORD \
  --from-literal=TWILIO_ACCOUNT_SID=$TWILIO_ACCOUNT_SID \
  --from-literal=TWILIO_AUTH_TOKEN=$TWILIO_AUTH_TOKEN \
  -n customer-success-fte

# Create Gmail credentials secret (if using Gmail)
kubectl create secret generic gmail-credentials \
  --from-file=credentials.json=./credentials/gmail_credentials.json \
  -n customer-success-fte

# Verify secrets
kubectl get secrets -n customer-success-fte
```

**Verification:**
- [ ] All secrets created
- [ ] No secrets in git repository
- [ ] Secrets accessible to pods

### Step 4: Apply ConfigMaps

```bash
kubectl apply -f k8s/configmap.yaml
kubectl get configmap -n customer-success-fte
```

**Verification:**
- [ ] ConfigMap created
- [ ] Values correct

### Step 5: Deploy Database (if not external)

```bash
# If using in-cluster PostgreSQL
kubectl apply -f k8s/postgres-deployment.yaml
kubectl apply -f k8s/postgres-service.yaml

# Wait for PostgreSQL to be ready
kubectl wait --for=condition=ready pod \
  -l app=postgres -n customer-success-fte --timeout=300s

# Initialize schema
kubectl exec -it postgres-0 -n customer-success-fte -- \
  psql -U postgres -d fte_db -f /schema/schema.sql
```

**Verification:**
- [ ] PostgreSQL pod running
- [ ] Database accessible
- [ ] Schema initialized

### Step 6: Deploy Kafka (if not external)

```bash
# If using in-cluster Kafka
kubectl apply -f k8s/kafka-deployment.yaml
kubectl apply -f k8s/kafka-service.yaml

# Wait for Kafka to be ready
kubectl wait --for=condition=ready pod \
  -l app=kafka -n customer-success-fte --timeout=300s
```

**Verification:**
- [ ] Kafka pod running
- [ ] Topics auto-created or manually created
- [ ] Kafka accessible from pods

### Step 7: Deploy API Service

```bash
kubectl apply -f k8s/deployment-api.yaml
kubectl apply -f k8s/service.yaml

# Wait for deployment
kubectl rollout status deployment/fte-api -n customer-success-fte

# Check pods
kubectl get pods -l component=api -n customer-success-fte
```

**Verification:**
- [ ] API pods running (3 replicas)
- [ ] All pods healthy
- [ ] Service created

### Step 8: Deploy Worker Service

```bash
kubectl apply -f k8s/deployment-worker.yaml

# Wait for deployment
kubectl rollout status deployment/fte-worker -n customer-success-fte

# Check pods
kubectl get pods -l component=worker -n customer-success-fte
```

**Verification:**
- [ ] Worker pods running (3 replicas)
- [ ] All pods healthy
- [ ] Consuming from Kafka

### Step 9: Configure Ingress

```bash
kubectl apply -f k8s/ingress.yaml

# Check ingress
kubectl get ingress -n customer-success-fte
kubectl describe ingress fte-ingress -n customer-success-fte
```

**Verification:**
- [ ] Ingress created
- [ ] TLS configured
- [ ] DNS pointing to ingress

### Step 10: Enable Auto-Scaling

```bash
kubectl apply -f k8s/hpa.yaml

# Check HPA
kubectl get hpa -n customer-success-fte
```

**Verification:**
- [ ] HPA created for API
- [ ] HPA created for workers
- [ ] Metrics server running

---

## Post-Deployment Verification

### Health Checks

```bash
# Port forward for testing
kubectl port-forward svc/fte-api-service 8000:80 -n customer-success-fte

# Test health endpoint
curl http://localhost:8000/health

# Expected response:
# {"status":"healthy","timestamp":"...","service":"customer-success-fte"}
```

**Verification:**
- [ ] Health endpoint returns 200
- [ ] Status is "healthy"

### Functional Tests

```bash
# Test web form submission
curl -X POST http://localhost:8000/support/submit \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "message": "This is a test message for deployment verification.",
    "category": "technical",
    "priority": "medium"
  }'

# Expected response:
# {"status":"success","ticket_number":"TMP-...","submission_id":"..."}
```

**Verification:**
- [ ] Form submission works
- [ ] Ticket created
- [ ] Response received

### Database Connectivity

```bash
# Check database connection
kubectl exec -it deployment/fte-api -n customer-success-fte -- \
  python -c "import asyncio; from database.queries import DatabaseClient; \
  async def test(): \
    db = DatabaseClient(); \
    await db.connect(); \
    print('Database connected!'); \
    await db.close(); \
  asyncio.run(test())"
```

**Verification:**
- [ ] Database connection successful
- [ ] No connection errors

### Kafka Connectivity

```bash
# Check Kafka topics
kubectl exec -it kafka-0 -n customer-success-fte -- \
  kafka-topics --list --bootstrap-server localhost:9092

# Expected topics:
# fte.tickets.incoming
# fte.channels.email.inbound
# fte.channels.whatsapp.inbound
# fte.channels.webform.inbound
# fte.escalations
# fte.metrics
# fte.dlq
```

**Verification:**
- [ ] All topics exist
- [ ] Workers consuming messages

### Monitoring

```bash
# Check pod logs
kubectl logs -f deployment/fte-api -n customer-success-fte --tail=50
kubectl logs -f deployment/fte-worker -n customer-success-fte --tail=50

# Check metrics
curl http://localhost:8000/metrics/channels?start_date=2026-04-01&end_date=2026-04-03
```

**Verification:**
- [ ] No error logs
- [ ] Metrics endpoint working
- [ ] Logs structured and readable

---

## Performance Testing

### Load Test

```bash
# Run 5-minute load test
cd production
locust -f tests/load_test.py \
  --host=https://api.techflow.com \
  --users 50 \
  --spawn-rate 5 \
  --run-time 5m \
  --headless
```

**Success Criteria:**
- [ ] P95 latency < 3 seconds
- [ ] Success rate > 99%
- [ ] No pod crashes
- [ ] Auto-scaling triggered appropriately

### Stress Test

```bash
# Run stress test with 200 users
locust -f tests/load_test.py \
  --host=https://api.techflow.com \
  --users 200 \
  --spawn-rate 10 \
  --run-time 10m \
  --headless
```

**Success Criteria:**
- [ ] System remains stable
- [ ] Auto-scaling works
- [ ] No data loss
- [ ] Graceful degradation

---

## Monitoring Setup

### Prometheus Metrics

```bash
# Add Prometheus annotations to service
kubectl annotate service fte-api-service \
  prometheus.io/scrape=true \
  prometheus.io/port=8000 \
  prometheus.io/path=/metrics \
  -n customer-success-fte
```

**Verification:**
- [ ] Prometheus scraping metrics
- [ ] Metrics visible in Prometheus UI

### Alerting Rules

Create alerts for:
- [ ] Pod crash loops
- [ ] High error rate (>5%)
- [ ] High latency (P95 > 5s)
- [ ] High escalation rate (>30%)
- [ ] Database connection failures
- [ ] Kafka consumer lag

### Dashboards

Create Grafana dashboards for:
- [ ] Request rate and latency
- [ ] Error rate by endpoint
- [ ] Channel-specific metrics
- [ ] Resolution vs escalation rate
- [ ] Pod resource usage
- [ ] Database performance

---

## Rollback Plan

### If Deployment Fails

```bash
# Rollback to previous version
kubectl rollout undo deployment/fte-api -n customer-success-fte
kubectl rollout undo deployment/fte-worker -n customer-success-fte

# Check rollback status
kubectl rollout status deployment/fte-api -n customer-success-fte
kubectl rollout status deployment/fte-worker -n customer-success-fte
```

### If Database Migration Fails

```bash
# Rollback migration
python database/migrate.py rollback <version>

# Verify rollback
python database/migrate.py status
```

---

## Go-Live Checklist

### Final Verification

- [ ] All pods running and healthy
- [ ] Health checks passing
- [ ] Functional tests passing
- [ ] Load tests passing
- [ ] Monitoring configured
- [ ] Alerts configured
- [ ] Logs aggregated
- [ ] Backups configured
- [ ] Documentation updated
- [ ] Team trained
- [ ] Runbook prepared
- [ ] On-call rotation set

### Communication

- [ ] Stakeholders notified
- [ ] Support team briefed
- [ ] Escalation procedures documented
- [ ] Status page updated
- [ ] Customers notified (if applicable)

### Post-Launch

- [ ] Monitor for 24 hours
- [ ] Review metrics daily for first week
- [ ] Collect feedback
- [ ] Document issues and resolutions
- [ ] Plan improvements

---

## Success Metrics

Track these metrics for first 30 days:

| Metric | Target | Actual |
|--------|--------|--------|
| Uptime | > 99.9% | ___ |
| P95 Latency | < 3s | ___ |
| Resolution Rate | > 73% | ___ |
| Escalation Rate | < 27% | ___ |
| Error Rate | < 1% | ___ |
| Customer Satisfaction | > 90% | ___ |

---

## Support Contacts

- **Platform Team:** platform@techflow.com
- **On-Call:** oncall@techflow.com
- **Escalation:** escalation@techflow.com

---

**Deployment Date:** _______________  
**Deployed By:** _______________  
**Approved By:** _______________

✅ **DEPLOYMENT COMPLETE**
