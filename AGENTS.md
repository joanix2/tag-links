# MyLinks (tag-links) — guide pour les agents

Application de gestion de liens classés par tags : API FastAPI (`back/`) sur Neo4j, interface React/Vite (`front/`),
déploiement Docker sur un VPS Hostinger (https://mylinks.fun). Architecture : `TECHNICAL.md`. Modèle de données :
`architecture/ontology.yaml` et `docs/ontology.md`.

## Commandes

- `make check` : linters, typecheck, tests unitaires et validation des tickets (aucun serveur requis).
- `make lint` / `make typecheck` : ruff (back), eslint et tsc (front).
- `make test-unit` : `pytest -m unit`, sans base de données.
- `make test-e2e-api` : parcours API, **vide la base Neo4j visée** ; voir `back/tests/README.md`.
- `make test-e2e-ui` : Playwright, API simulée, aucun backend requis.
- `make graph` : `graphify update .` puis ajout des tickets au graphe (`scripts/kanban_graph.py`).

## Règles

- Ne jamais committer de secret ; les variables attendues sont dans `.env.example` et `back/.env.example`.
- Le déploiement part de `main` (`.github/workflows/deploy.yml`). Travailler sur une branche, ouvrir une pull
  request ; la CI (`.github/workflows/ci.yml`) doit être verte.
- Après un changement de modèle, de route ou de relation Neo4j : mettre à jour `architecture/ontology.yaml`
  (`back/tests/test_ontology.py` échoue sinon) puis lancer `make graph` et committer `graphify-out/`.
- Toute route de l'API doit exiger un jeton et vérifier le propriétaire de la ressource. `back/src/ownership.py` fournit les contrôles
  (404 pour une ressource d'un autre utilisateur) et `TestAccessControl` les vérifie.
- Les tickets vivent dans `.agentkanban/tasks/` ; `make kanban-check` valide l'ensemble (lane connue, assignee
  parmi `claude` et `joan`, dépendances sans cycle). `joan` désigne un ticket qui attend une décision ou un compte
  externe. Agent Kanban ne lit que le premier dossier de l'espace de travail.

<!-- BEGIN AGENT KANBAN — DO NOT EDIT THIS SECTION -->
## Agent Kanban

Read `.agentkanban/INSTRUCTION.md` for task workflow rules.
Read `.agentkanban/memory.md` for project context.

If a task file (`.agentkanban/tasks/**/*.md`) was referenced earlier in this conversation, re-read it before responding and always respond in and at the end the task file.
<!-- END AGENT KANBAN -->
