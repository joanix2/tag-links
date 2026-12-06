---
title: "007-5 Tests E2E de l'API (pytest et Neo4j)"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Parcours complets par l'API HTTP : comptes, tags, liens, filtres OU/ET, fusion, jetons API, suppression de compte."
labels: [tests, back]
priority: high
sortOrder: 700500
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 007-4
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré : `back/tests/e2e/` (34 tests) et le job CI `e2e-api` avec Neo4j 5.15. **Non exécutés en local** (pas de Neo4j dans la session de Claude) : le premier run CI fait foi. Les anciens `test_tags.py` et `test_repository.py` étaient périmés (routes sans `/api`, sans authentification, champs `url` supprimés des tags) et ont été supprimés ; leur couverture est reprise par les parcours.

### agent

