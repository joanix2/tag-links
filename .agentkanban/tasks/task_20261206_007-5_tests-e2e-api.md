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

Livré : `back/tests/e2e/` (34 tests : 25 parcours et 9 `xfail` stricts qui documentent les failles de 007-7) et le job CI `e2e-api` avec Neo4j 5.15. Pas de Neo4j dans la session de Claude : validés par la CI (job `e2e-api`, run vert après un premier run qui a corrigé trois hypothèses fausses sur l'API : préfixe `/api-tokens`, corps de l'import CSV, tags de type visibles avant migration, voir 007-11). Les anciens `test_tags.py` et `test_repository.py` étaient périmés (routes sans `/api`, sans authentification, champs `url` supprimés des tags) et ont été supprimés ; leur couverture est reprise par les parcours.

### agent

