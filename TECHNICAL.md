# TECHNICAL — MyLinks

## Vue d'ensemble

| Couche | Technologie | Dossier |
|---|---|---|
| Interface | React 18, Vite, Tailwind, shadcn/ui | `front/` |
| API | FastAPI (Python 3.11), JWT, Pydantic 2 | `back/` |
| Données | Neo4j 5 (graphe), voir `docs/ontology.md` | `docker-compose.yml` |
| Déploiement | Docker compose sur VPS Hostinger, GitHub Actions | `.github/workflows/` |

Le front est servi par `serve` (port 80 du conteneur) ; l'API répond sous `/api` (le reverse proxy du VPS n'est pas versionné dans ce dépôt).
`VITE_API_URL` est injectée **à la construction** du front : changer de domaine impose de reconstruire l'image.
Les photos de profil sont servies par le backend sous `/api/assets` (et `/assets` pour l'ancien chemin).

## Backend

`controllers/` (routes) → `repositories/` (Cypher) → `models/` (Pydantic). Services : distance de Levenshtein
(recherche floue des tags et des liens, pondération 70 % titre), traitement des images de profil.

## Déploiement

Voir `docs/deployment.md` : CI verte sur `main`, puis déploiement automatique par SSH et docker compose.

## Sécurité

Toute route exige un jeton JWT (`get_current_active_user`). Les ressources appartiennent à un utilisateur ; un accès
à celle d'un autre répond 404 (403 pour un compte), voir `back/src/ownership.py`. L'API publique (`/api/public`)
utilise un jeton d'API haché en base.

## Qualité

- Lint : `ruff` (E, W, F, I, B, S) côté back ; `eslint` et `tsc` côté front ; réglages dans `back/pyproject.toml`.
- Tests : unitaires (`pytest -m unit`), parcours API (`back/tests/e2e/`, Neo4j réel), parcours UI
  (`front/e2e/`, Playwright, API simulée). L'ontologie est testée contre le code.
- CI : `.github/workflows/ci.yml` (backend, e2e-api, frontend, e2e-ui, kanban).
- Graphe du code : Graphify (`make graph`), sortie dans `graphify-out/`.

## Suivi

Tickets Agent Kanban dans `.agentkanban/tasks/` (voir `AGENTS.md`). Historique du `TODO.md` repris en 001 à 005.
