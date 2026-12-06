---
title: "006 MyLinks — changement de domaine vers mylinks.fun et redéploiement"
lane: doing
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Le front appelait l'API sur axynis.cloud (domaine expiré le 2 décembre 2026) : bascule sur mylinks.fun, CI Docker et redéploiement sur le VPS Hostinger."
labels: [epic, front, infra]
priority: high
sortOrder: 600000
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Demande de Joan (6 décembre 2026) : le projet n'avait plus été touché depuis février, le domaine a changé et le front tapait encore l'ancienne API. Le backend répond bien sur https://mylinks.fun/api ; le bundle en ligne contenait https://axynis.cloud/api. VPS Hostinger : 148.230.113.134 (Ubuntu 24.04, Docker).

Tickets : 006-1 URL de l'API, 006-2 workflow de déploiement, 006-3 photos de profil, 006-4 secrets GitHub, 006-5 redéploiement.

### agent

