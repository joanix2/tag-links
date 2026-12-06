# Ontologie de MyLinks

La source de vérité lisible par une machine est [`architecture/ontology.yaml`](../architecture/ontology.yaml) ;
`back/tests/test_ontology.py` la compare aux modèles Pydantic et aux constantes du backend. Ce document la résume.

## Graphe

```mermaid
graph LR
  User -->|OWNS| URL
  User -->|OWNS| File
  User -->|OWNS| Tag
  User -->|OWNS| APIToken
  URL -->|HAS_TAG| Tag
  File -->|HAS_TAG| Tag
  Tag -->|PARENT_OF| Tag
  Tag -->|COMPOSED_OF| Tag
  Tag -->|RELATED_TO| Tag
```

## Classes

| Classe | Rôle | Particularités |
|---|---|---|
| `User` | compte | `tag_match_mode` (OR ou AND), thème et couleurs personnalisées, photo de profil |
| `URL` | lien enregistré | titre et description facultatifs |
| `File` | fichier déposé | type MIME et taille |
| `Tag` | étiquette d'un utilisateur | trois sortes : libre, système (`Favoris`, `Partage`), type de document |
| `APIToken` | accès à l'API publique | seul le hachage est stocké |

Un **tag système** (`is_system = true`) ne peut être ni modifié, ni supprimé, ni fusionné, et n'apparaît dans les
listes que si `include_system` est demandé. Les 17 types de document sont aussi des tags système.

## Règles

- Un utilisateur n'a pas deux tags de même nom (contrainte Neo4j `tag_user_name_unique`).
- Fusionner des tags reporte leurs liens sur le tag cible sans doublon de relation.
- Le jeton d'API n'est montré qu'à sa création.

## Écarts connus

- Un lien devrait porter au plus un type de document (règle du `TODO.md`) : le backend ne l'applique pas.
- Plusieurs routes n'exigent pas d'authentification (ticket 007-7).

## Interroger le graphe du code

```bash
make graph                                   # reconstruit graphify-out/
graphify explain "TagRepository"             # un nœud et ses voisins
graphify path "URLRepository" "Tag"          # chemin le plus court entre deux nœuds
```
