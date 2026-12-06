---
title: "005-10 Augmenter la limite des liens : pour la récupération des tags et des url, la limi…"
lane: done
created: 2026-12-06T21:10:00+01:00
updated: 2026-12-06T21:10:00+01:00
description: "Augmenter la limite des liens : pour la récupération des tags et des url, la limite est fixé à 10000 mais ce n'est pas une bonne pratique, il faut plutot mettre en place un scoll infinit avec un tr…"
labels: [front, back, ux]
priority: none
sortOrder: 501000
---
<!-- BEGIN KANBAN DEPENDENCIES -->
Dépendances : aucune
<!-- END KANBAN DEPENDENCIES -->

## Conversation

### user

Repris du `TODO.md` (section « TODO »), état d'origine : ✅ fait.

Augmenter la limite des liens : pour la récupération des tags et des url, la limite est fixé à 10000 mais ce n'est pas une bonne pratique, il faut plutot mettre en place un scoll infinit avec un traitement par batch. ainsi plus de logique doit être déplacé coté serveur

Sous-points :
- [x] scroll infini bidirectionnel avec limite de 5000 éléments en mémoire (garde les plus récents)
- [x] supprimer les bar
- [x] recherche via la bar de recherche tags (serveur avec Levenshtein + debouncing 300ms)
- [x] recherche par tags (filtrage côté serveur avec mode OR/AND)
- [x] priorisation du titre dans la recherche de liens (pondération 70% titre vs 30% texte complet)
- [x] recherche via la bar de recherche liens (serveur avec Levenshtein + debouncing 300ms)
- [x] liste des tags associé aux urls reste complète

### agent

