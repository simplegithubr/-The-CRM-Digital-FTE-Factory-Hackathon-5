# Customer Success FTE - Makefile
# Common operations for development and deployment

.PHONY: help install dev test clean docker-build docker-up docker-down k8s-deploy k8s-delete migrate

# Default target
help:
	@echo "Customer Success FTE - Available Commands"
	@echo "=========================================="
	@echo ""
	@echo "Development:"
	@echo "  make install        - Install Python dependencies"
	@echo "  make dev            - Start local development environment"
	@echo "  make test           - Run all tests"
	@echo "  make test-unit      - Run unit tests only"
	@echo "  make test-e2e       - Run E2E tests"
	@echo "  make test-load      - Run load tests"
	@echo ""
	@echo "Docker:"
	@echo "  make docker-build   - Build Docker image"
	@echo "  make docker-up      - Start Docker Compose services"
	@echo "  make docker-down    - Stop Docker Compose services"
	@echo "  make docker-logs    - View Docker logs"
	@echo ""
	@echo "Database:"
	@echo "  make migrate        - Run database migrations"
	@echo "  make db-shell       - Open PostgreSQL shell"
	@echo "  make db-reset       - Reset database (WARNING: deletes all data)"
	@echo ""
	@echo "Kubernetes:"
	@echo "  make k8s-deploy     - Deploy to Kubernetes"
	@echo "  make k8s-delete     - Delete from Kubernetes"
	@echo "  make k8s-status     - Check deployment status"
	@echo "  make k8s-logs       - View pod logs"
	@echo ""
	@echo "Utilities:"
	@echo "  make clean          - Clean temporary files"
	@echo "  make format         - Format code with black"
	@echo "  make lint           - Run linters"

# ============================================================================
# Development
# ============================================================================

install:
	pip install -r requirements.txt

dev:
	docker-compose up -d
	@echo "Services started!"
	@echo "API: http://localhost:8000"
	@echo "Kafka UI: http://localhost:8080"
	@echo "pgAdmin: http://localhost:5050"

test:
	pytest tests/ -v --cov=. --cov-report=html

test-unit:
	pytest tests/test_agent.py tests/test_channels.py -v

test-e2e:
	pytest tests/test_multichannel_e2e.py -v -s

test-load:
	locust -f tests/load_test.py --host=http://localhost:8000 \
		--users 10 --spawn-rate 2 --run-time 1m --headless

# ============================================================================
# Docker
# ============================================================================

docker-build:
	docker build -t customer-success-fte:latest .

docker-up:
	docker-compose up -d

docker-down:
	docker-compose down

docker-logs:
	docker-compose logs -f

docker-restart:
	docker-compose restart

# ============================================================================
# Database
# ============================================================================

migrate:
	python database/migrate.py migrate

db-shell:
	docker-compose exec postgres psql -U postgres -d fte_db

db-reset:
	@echo "WARNING: This will delete all data!"
	@read -p "Are you sure? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		docker-compose down -v; \
		docker-compose up -d postgres; \
		sleep 5; \
		docker-compose exec postgres psql -U postgres -d fte_db -f /docker-entrypoint-initdb.d/01-schema.sql; \
	fi

# ============================================================================
# Kubernetes
# ============================================================================

k8s-deploy:
	kubectl apply -f k8s/namespace.yaml
	kubectl apply -f k8s/configmap.yaml
	kubectl apply -f k8s/secrets.yaml
	kubectl apply -f k8s/deployment-api.yaml
	kubectl apply -f k8s/deployment-worker.yaml
	kubectl apply -f k8s/service.yaml
	kubectl apply -f k8s/ingress.yaml
	kubectl apply -f k8s/hpa.yaml
	@echo "Deployment complete!"
	@echo "Check status with: make k8s-status"

k8s-delete:
	kubectl delete namespace customer-success-fte

k8s-status:
	@echo "Pods:"
	@kubectl get pods -n customer-success-fte
	@echo ""
	@echo "Services:"
	@kubectl get svc -n customer-success-fte
	@echo ""
	@echo "HPA:"
	@kubectl get hpa -n customer-success-fte

k8s-logs:
	kubectl logs -f -l app=customer-success-fte -n customer-success-fte

k8s-logs-api:
	kubectl logs -f deployment/fte-api -n customer-success-fte

k8s-logs-worker:
	kubectl logs -f deployment/fte-worker -n customer-success-fte

k8s-port-forward:
	kubectl port-forward svc/fte-api-service 8000:80 -n customer-success-fte

# ============================================================================
# Utilities
# ============================================================================

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.log" -delete
	rm -rf .pytest_cache
	rm -rf htmlcov
	rm -rf .coverage

format:
	black agent/ channels/ database/ workers/ api/ tests/

lint:
	flake8 agent/ channels/ database/ workers/ api/ tests/
	mypy agent/ channels/ database/ workers/ api/

# ============================================================================
# Quick Start
# ============================================================================

quickstart: install docker-up
	@echo "Waiting for services to be ready..."
	@sleep 10
	@echo ""
	@echo "✓ Services are ready!"
	@echo ""
	@echo "Test the API:"
	@echo "  curl http://localhost:8000/health"
	@echo ""
	@echo "Submit a test request:"
	@echo "  curl -X POST http://localhost:8000/support/submit \\"
	@echo "    -H 'Content-Type: application/json' \\"
	@echo "    -d '{\"name\":\"Test\",\"email\":\"test@example.com\",\"message\":\"Test message\"}'"

# ============================================================================
# Production Deployment
# ============================================================================

prod-deploy: docker-build
	@echo "Building and pushing Docker image..."
	docker tag customer-success-fte:latest your-registry/customer-success-fte:latest
	docker push your-registry/customer-success-fte:latest
	@echo ""
	@echo "Deploying to Kubernetes..."
	$(MAKE) k8s-deploy
	@echo ""
	@echo "✓ Production deployment complete!"

# ============================================================================
# 24-Hour Test
# ============================================================================

test-24h:
	@echo "Starting 24-hour continuous test..."
	@echo "This will run 100 concurrent users for 24 hours"
	@read -p "Continue? [y/N] " -n 1 -r; \
	echo; \
	if [[ $$REPLY =~ ^[Yy]$$ ]]; then \
		locust -f tests/load_test.py --host=http://localhost:8000 \
			MixedChannelUser --users 100 --spawn-rate 5 \
			--run-time 24h --headless --csv=results/24h-test; \
	fi
