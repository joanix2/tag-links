---
title: "006-3 Photos de profil servies sous /api/assets"
lane: done
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Sur mylinks.fun, /assets sert les fichiers du front ; les photos de profil sont servies par le backend sous /api/assets."
labels: [front, back]
priority: medium
sortOrder: 600300
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 006-1
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré dans le commit `5a5189c` sur `main` : `back/main.py` monte aussi `assets` sous `/api/assets` ; `AppLayout.tsx` et `ProfileInformation.tsx` utilisent `${API_URL}/assets/...`. À vérifier après redéploiement (006-5). Lié au ticket 005-37 du TODO (« fix profile picture ») sans en être forcément la cause.

### agent

