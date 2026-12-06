---
title: "007-10 Réécrire les tests de la couche repository"
lane: qa
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T23:30:00+01:00
description: "Les anciens tests de repository ont été supprimés car périmés ; la couche n'a plus de tests ciblés."
labels: [tests, back]
priority: low
sortOrder: 701000
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 007-5
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Les parcours E2E couvrent les repositories indirectement. À écrire si besoin : tests ciblés de `TagRepository`, `URLRepository` (filtres OU/ET, fusion) avec utilisateur et jeton d'authentification valides.

### agent

### agent

`back/tests/test_repositories.py` : 6 tests sur tags, filtres ET/OU, fusion.
