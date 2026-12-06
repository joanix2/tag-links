# Agent Kanban — Memory

## Mise en place — 6 décembre 2026

- Projet : MyLinks, dépôt `joanix2/tag-links` (ancien TagLinks). Production : https://mylinks.fun, VPS Hostinger
  148.230.113.134 (Ubuntu 24.04, Docker). Le domaine axynis.cloud a expiré le 2 décembre 2026 ; ne plus l'utiliser.
- Les cartes 001 à 005 reprennent le `TODO.md` (une carte par ligne). 006 : changement de domaine et redéploiement.
  007 : fiabilisation (Kanban, Graphify, ontologie, linters, CI, tests E2E).
- Les tests E2E de l'API ont été écrits sans Neo4j local et validés par la CI (PR #1). Les tests Playwright et
  unitaires ont aussi été exécutés en local.
- Sécurité : toutes les routes exigent un jeton et un contrôle du propriétaire (ticket 007-7, `back/src/ownership.py`).
