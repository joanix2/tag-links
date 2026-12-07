---
title: "006-4 Renseigner les secrets GitHub Actions"
lane: todo
assignee: joan
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-07T13:10:00+01:00
description: "Le workflow échoue sur « missing server host » : VPS_HOST, VPS_USERNAME, VPS_SSH_KEY et VPS_PROJECT_PATH ne sont pas définis dans le dépôt."
labels: [ci, infra]
priority: high
sortOrder: 600400
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Action pour Joan, dans le dépôt : Settings, Secrets and variables, Actions.

- `VPS_HOST` : 148.230.113.134.
- `VPS_USERNAME` : l'utilisateur SSH du VPS (probablement `root`).
- `VPS_SSH_KEY` : clé privée dont la clé publique est dans `~/.ssh/authorized_keys` du VPS.
- `VPS_PROJECT_PATH` : dossier du `docker-compose.yml` sur le VPS (défaut du workflow : `/var/www/tag-link`).

Claude n'a pas accès aux secrets du dépôt (API Actions refusée depuis sa session).

### agent

### agent

Bloqué côté Joan : seul le propriétaire du dépôt peut créer les secrets Actions (VPS_HOST, VPS_USERNAME, VPS_SSH_KEY, VPS_PROJECT_PATH). Liste et procédure dans docs/deployment.md.

### agent

Fait le 2026-12-07, à la demande de Joan.

- Clé dédiée `github-deploy-mylinks` (`~/.ssh/mylinks_deploy`), installée sur le VPS avec une commande forcée et `restrict` :
  elle ne peut que mettre à jour `/root/tag-links` et lancer `scripts/deploy.sh` (testé : `ssh … whoami` lance le déploiement, pas de shell).
- Secrets posés : `VPS_HOST=148.230.113.134`, `VPS_USERNAME=root`, `VPS_PROJECT_PATH=/root/tag-links`, `VPS_SSH_KEY`.
- Le projet n'était pas dans `/var/www/tag-link` mais dans `/root/tag-links` : défaut du workflow et `docs/deployment.md` corrigés.

Le ticket peut passer en done.
