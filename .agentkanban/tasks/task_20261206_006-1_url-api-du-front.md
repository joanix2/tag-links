---
title: "006-1 URL de l'API du front vers mylinks.fun"
lane: done
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "front/.env.production pointait vers une URL fictive ; l'API est https://mylinks.fun/api, y compris pour l'export CSV."
labels: [front, infra]
priority: high
sortOrder: 600100
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré dans le commit `5a5189c` sur `main` : `front/.env.production`, `.env.example` et la valeur par défaut de l'export CSV dans `LinksView.tsx` (le préfixe `/api` manquait). Vérifié : build avec la nouvelle URL, aucune occurrence de `axynis` dans le bundle.

### agent

