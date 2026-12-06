# MyLinks (tag-links) — commandes de développement et de vérification
.PHONY: help install lint lint-back lint-front typecheck test test-unit test-e2e-api test-e2e-ui e2e check graph kanban-check

PY ?= python3
VENV ?= back/venv

help:
	@grep -E '^[a-z0-9-]+:.*##' Makefile | sed 's/:.*##/ —/'

install: ## dépendances back (venv) et front (npm)
	$(PY) -m venv $(VENV) && $(VENV)/bin/pip install -r back/requirements.txt -r back/requirements-dev.txt
	cd front && npm ci

lint: lint-back lint-front ## tous les linters

lint-back: ## ruff sur le backend
	cd back && ../$(VENV)/bin/ruff check .

lint-front: ## eslint sur le front
	cd front && npm run lint

typecheck: ## tsc sur le front
	cd front && npm run typecheck

test-unit: ## tests backend sans base de données
	cd back && ../$(VENV)/bin/pytest -m unit

test-e2e-api: ## parcours API contre un vrai Neo4j (NEO4J_* requis, voir back/tests/README.md)
	cd back && ../$(VENV)/bin/pytest

test-e2e-ui: ## parcours navigateur (Playwright, API simulée)
	cd front && npx playwright test

test: test-unit test-e2e-api test-e2e-ui ## toute la suite

check: lint typecheck test-unit kanban-check ## contrôles rapides sans serveur

graph: ## met à jour le graphe Graphify puis y ajoute les tickets Kanban
	graphify update .
	$(PY) scripts/kanban_graph.py

kanban-check: ## valide les tickets Agent Kanban
	$(PY) scripts/kanban_graph.py --check
