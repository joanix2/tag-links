---
title: "007-1 Setup Agent Kanban et tickets du TODO.md"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Dossier .agentkanban, board.yaml, AGENTS.md et une carte par ligne du TODO.md (cinq épics 001 à 005)."
labels: [tooling, workflow]
priority: high
sortOrder: 700100
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré : `.agentkanban/` (INSTRUCTION.md, board.yaml, memory.md), `scripts/kanban_graph.py` (`make kanban-check`), `AGENTS.md`, `TECHNICAL.md`. Les 62 lignes du `TODO.md` sont devenues des cartes : cochées en `done`, non cochées en `backlog`. Les titres de section « Lundi et mardi » et les noms d'épics sont reconstitués : le TODO.md ne les datait pas. Dates de création = date d'import.

### agent

