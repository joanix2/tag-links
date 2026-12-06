---
title: "007-8 Corriger les healthchecks Docker du backend"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Le healthcheck appelait requests (non installé) sur /api/health (inexistant) : conteneur toujours unhealthy."
labels: [infra]
priority: medium
sortOrder: 700800
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré : `back/Dockerfile` et `docker-compose.yml` appellent `httpx` sur `/health`. Non testé en local (pas de démon Docker dans la session de Claude).

### agent

