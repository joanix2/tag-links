---
title: "007-7 Sécuriser les routes sans authentification"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Une trentaine de routes n'exigent aucun jeton, dont GET /api/users/ et DELETE /api/users/{id} : à protéger et à lier au propriétaire."
labels: [securite, back]
priority: high
sortOrder: 700700
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Constat (6 décembre 2026, lecture de `back/src/controllers/`). Sans authentification : tous les endpoints de `/api/users/` (lister, lire, modifier, supprimer un compte et ses données, photo de profil), `/api/files/*`, `GET`/`DELETE /api/urls/{id}` et `/tags`, les routes `by-user`, `by-tag`, `{id}/tags`, ainsi que `PUT/DELETE /api/tags/{id}` et les relations entre tags. `PUT /api/urls/{id}` exige un compte mais ne vérifie pas le propriétaire.

À faire : ajouter `get_current_active_user` partout, comparer `user_id` au propriétaire (404 sinon), retirer ou réserver `/api/users/` à un rôle admin, puis retirer les marqueurs `xfail` de `TestKnownGaps` (`back/tests/e2e/test_user_journey.py`). Les tests sont déjà écrits et deviennent la preuve. Décision attendue de Joan avant de modifier le comportement de l'API en production.

### agent

Corrigé le 6 décembre 2026 (branche `fix/security-and-backlog`) : toutes les routes de `users`, `files`, `urls` et `tags` exigent désormais un jeton ; une ressource d'un autre utilisateur répond 404 (comptes : 403). `back/src/ownership.py` regroupe les contrôles. `GET /api/users/` ne renvoie plus que le compte courant et `POST /api/users/` (création sans authentification, doublon de `/auth/register`) est supprimée. Un lien ne peut plus porter le tag d'un autre utilisateur. Les `xfail` de `TestKnownGaps` sont remplacés par `TestAccessControl` (25 routes anonymes et 6 scénarios entre deux utilisateurs). Décision prise sous l'objectif « corrige les failles de sécurité » de Joan.
