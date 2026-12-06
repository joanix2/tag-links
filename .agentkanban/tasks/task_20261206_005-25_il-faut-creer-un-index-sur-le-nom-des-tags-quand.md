---
title: "005-25 il faut créer un index sur le nom des tags, quand un nouveau tag est créer merger…"
lane: qa
created: 2026-12-06T21:10:00+01:00
updated: 2026-12-06T23:30:00+01:00
description: "il faut créer un index sur le nom des tags, quand un nouveau tag est créer merger si ils ont le même nom"
labels: [back]
priority: medium
sortOrder: 502500
---
<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Repris du `TODO.md` (section « TODO »), état d'origine : non coché.

il faut créer un index sur le nom des tags, quand un nouveau tag est créer merger si ils ont le même nom

### agent

### agent

Déjà en place : index `tag_name_index` et `TagRepository.create` renvoie le tag existant de même nom. Contrainte d'unicité composite volontairement non ajoutée (la fusion de tags pourrait la violer). Testé dans `test_repositories.py`.
