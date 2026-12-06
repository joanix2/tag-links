---
title: "007-3 Ontologie du projet (architecture/ontology.yaml)"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "Classes, relations, vocabulaires et contraintes du graphe Neo4j, vérifiés par test contre les modèles Pydantic."
labels: [docs, data, tests]
priority: medium
sortOrder: 700300
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 007-2
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré : `architecture/ontology.yaml` et `docs/ontology.md`. `back/tests/test_ontology.py` compare l'ontologie aux modèles et aux constantes du backend ; il a déjà relevé deux propriétés oubliées sur `User` (`customPrimary`, `customPrimaryForeground`). Écart connu : la règle « un seul type de document par lien » du TODO n'est pas appliquée par le backend.

### agent

