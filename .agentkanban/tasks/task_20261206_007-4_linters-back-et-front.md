---
title: "007-4 Linters : ruff (back), eslint et tsc (front)"
lane: qa
assignee: claude
created: 2026-12-06T21:40:00+01:00
updated: 2026-12-06T21:40:00+01:00
description: "ruff configuré et passé sur le backend, erreurs eslint corrigées, script typecheck, mêmes contrôles en CI."
labels: [tooling, ci]
priority: high
sortOrder: 700400
---

<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Livré : `[tool.ruff]` dans `back/pyproject.toml` (E, W, F, I, B, S), 451 constats ramenés à zéro par corrections automatiques et quelques retouches ; eslint sans erreur (8 avertissements de fast-refresh conservés) ; `npm run typecheck`. Corrections de fond : code mort dans `image_service.py`, `except:` nu dans l'import CSV, `resetPassword` absent de `AuthContext` (la page de réinitialisation appelait une fonction inexistante).

### agent

