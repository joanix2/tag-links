# Tests du backend

```
tests/
├── conftest.py            # fixtures : client FastAPI, base Neo4j, nettoyage
├── test_levenshtein.py    # unitaire : distance de Levenshtein
├── test_models.py         # unitaire : modèles Pydantic
├── test_ontology.py       # unitaire : architecture/ontology.yaml reste fidèle au code
├── test_main.py           # endpoints / et /health (Neo4j requis)
└── e2e/
    ├── conftest.py        # fixtures alice et bob (inscrits et connectés)
    └── test_user_journey.py   # parcours complets par l'API HTTP (Neo4j requis)
```

Marqueurs : `unit` (aucune base nécessaire) et `e2e` (parcours contre un vrai Neo4j).

## Sans base de données

```bash
pip install -r requirements.txt -r requirements-dev.txt
pytest -m unit
```

## Avec Neo4j (parcours E2E)

```bash
docker compose -f ../docker-compose.neo4j.yml up -d     # ou n'importe quel Neo4j 5
export NEO4J_URI=bolt://localhost:7687 NEO4J_USER=neo4j NEO4J_PASSWORD=...
export SECRET_KEY=une-cle-de-test
pytest
```

Attention : chaque test **vide entièrement la base** (`MATCH (n) DETACH DELETE n`). Ne jamais pointer vers
une base qui contient des données à garder.

## Échecs attendus (`xfail` strict)

`TestKnownGaps` documente des routes sans authentification ou sans contrôle du propriétaire. Chaque test est
un `xfail(strict=True)` : quand la route est corrigée, le test passe, la CI échoue et rappelle de retirer
le marqueur.
