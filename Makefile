PROJECT?=localmatch
COMPOSE?=docker compose
COMPOSE_FILE?=infrastructure/docker-compose.yml

.PHONY: install up down logs shell backend migrations migrate seed rollback lint typecheck test verify build

install:
	pip install -r backend/requirements.txt
	npm --prefix mobile install

REGISTRY_URL ?= registry.localmatch.test

up:
	docker compose -f infrastructure/docker-compose.yml up -d --build

down:
	$(COMPOSE) -f $(COMPOSE_FILE) down

logs:
	$(COMPOSE) -f $(COMPOSE_FILE) logs -f

shell:
	$(COMPOSE) -f $(COMPOSE_FILE) exec api bash

backend:
	uvicorn app.main:app --reload --app-dir backend/app --port 8000

migrations:
	alembic -c backend/alembic.ini revision --autogenerate

migrate:
	alembic -c backend/alembic.ini upgrade head

seed:
	python -m backend.scripts.seed_data

rollback:
	bash backend/scripts/rollback.sh

lint:
	ruff backend && npm --prefix mobile run lint

typecheck:
	pyright backend && npm --prefix mobile run typecheck

test:
	pytest backend/tests && npm --prefix mobile test -- --watchAll=false

verify: lint typecheck test

build:
	$(COMPOSE) -f $(COMPOSE_FILE) build
