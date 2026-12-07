---
title: "006-5 Redéployer et vérifier le site"
lane: todo
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-07T13:10:00+01:00
description: "Relancer le workflow une fois les secrets en place, puis vérifier front, connexion, export CSV et photos de profil."
labels: [ci, infra, tests]
priority: high
sortOrder: 600500
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 006-2, 006-3, 006-4
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Après 006-4 : lancer « Deploy to Hostinger VPS » (Actions, workflow_dispatch), puis vérifier sur https://mylinks.fun que le bundle ne contient plus `axynis.cloud`, que la connexion, l'export CSV et la photo de profil fonctionnent, et que `docker compose ps` est sain sur le VPS (les healthchecks sont corrigés par 007-8).

### agent

### agent

À faire après 006-4 et la fusion des PR #1 et #2 dans main : le deploy part tout seul après la CI. Je n'ai pas redéployé la production à la main : cela remplacerait le projet Docker en ligne avec du code non relu.

### agent

Déployé le 2026-12-07 sur le VPS (`0bb4d5e`, main après la PR #3) avec `scripts/deploy.sh` : seul Neo4j tournait,
le front et le back étaient arrêtés (site hors ligne). Après déploiement :

- vérification locale du script : `front=200 api=401` ;
- public : `https://mylinks.fun/` → 200, `/api/auth/me` → 401.

Le déploiement automatique (CI verte sur main → « Deploy to Hostinger VPS ») est branché avec les secrets de 006-4.
Le bundle servi ne contient plus `axynis`. Restent à vérifier à la main dans le navigateur : connexion, export CSV, photo de profil.
