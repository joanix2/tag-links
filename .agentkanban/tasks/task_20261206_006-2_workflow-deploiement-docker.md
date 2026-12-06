---
title: "006-2 Workflow de déploiement par docker compose"
lane: done
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Le workflow lançait pip et systemctl alors que le VPS exécute des conteneurs ; il fait git pull, fixe VITE_API_URL dans .env puis docker compose up -d --build."
labels: [ci, infra]
priority: high
sortOrder: 600200
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 006-1
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré dans le commit `5a5189c` sur `main` : `.github/workflows/deploy.yml`. Le déploiement n'a jamais réussi : le run du 6 décembre s'arrête sur « missing server host » faute de secrets, voir 006-4.

### agent

