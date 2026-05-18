.PHONY: run test lint format migrate seed worker docker-up docker-down ingest-cards ingest-offers

run:
	cd apps/api && uvicorn main:app --reload --host 0.0.0.0 --port 8000

test:
	pytest tests/ -v --cov=services --cov=apps.api

test-unit:
	pytest tests/unit/ -v

test-integration:
	pytest tests/integration/ -v

lint:
	flake8 apps/api services ml graph rag tests
	black --check apps/api services ml graph rag tests

format:
	black apps/api services ml graph rag tests
	isort apps/api services ml graph rag tests

migrate:
	alembic upgrade head

seed:
	python scripts/seed.py

worker:
	celery -A apps.worker.celery_app worker --loglevel=info

docker-up:
	docker compose up --build -d

docker-down:
	docker compose down -v

ingest-cards:
	python scripts/ingest_cards.py

ingest-offers:
	python scripts/ingest_offers.py

train-models:
	python ml/pipelines/train_all.py
