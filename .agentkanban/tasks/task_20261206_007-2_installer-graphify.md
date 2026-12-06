---
title: "007-2 Installer Graphify et générer le graphe du code"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "graphifyy installé, .graphifyignore, graphify-out/ commité, make graph."
labels: [tooling]
priority: medium
sortOrder: 700200
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : 007-1
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré : `pip install graphifyy`, `.graphifyignore`, `graphify-out/` (graph.json, graph.html, GRAPH_REPORT.md ; le cache est ignoré), `make graph` (graphify puis les tickets Kanban). Le graphe est reconstruit sans clé API (extraction par AST).

### agent

