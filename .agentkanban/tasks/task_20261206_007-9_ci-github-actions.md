---
title: "007-9 CI GitHub Actions (lint, tests, build)"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Cinq jobs sur chaque pull request : backend, e2e-api, frontend, e2e-ui et kanban."
labels: [ci, tooling]
priority: high
sortOrder: 700900
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 007-4, 007-5, 007-6
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré : `.github/workflows/ci.yml`. Le déploiement (`deploy.yml`) reste indépendant : il part sur chaque push sur `main`, sans attendre la CI. À décider : le conditionner à une CI verte (`workflow_run`) une fois les secrets en place (006-4).

### agent

