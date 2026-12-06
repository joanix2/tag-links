---
title: "007-11 Marquer les tags de type comme système dès l'inscription"
lane: qa
created: 2026-12-06T22:10:00+01:00
updated: 2026-12-06T23:30:00+01:00
description: "L'inscription crée les 17 tags de type de document sans is_system : ils restent visibles jusqu'à la migration que le front lance à la connexion."
labels: [back, data]
priority: low
sortOrder: 701100
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Trouvé par le premier run des tests E2E (6 décembre 2026) : `initialize_document_type_tags` (`back/src/controllers/auth_controller.py`) crée les tags sans `is_system=True`. Un client qui n'appelle pas `POST /api/tags/migrate-system-tags` après la connexion (script, API directe) voit 17 tags de type dans ses listes. Le front masque le problème en lançant la migration à chaque connexion (`AuthContext.tsx`).

À faire : passer `is_system=True` à la création, puis retirer l'appel de migration des fixtures `back/tests/e2e/conftest.py`.

### agent

### agent

Tags de type créés avec `is_system=True` à l'inscription.
