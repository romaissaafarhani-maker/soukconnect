# Sprint du TP7

## Objectif du sprint

Alerter une coopérative quand son stock devient bas.

## Backlog du sprint

| US | Titre | Points | Développeur | Relecteur binôme | Relecteur croisé | Branche | PR | État |
|---|---|---|---|---|---|---|---|---|
| US-32 | Alerte de stock bas | 2 | Romaissaa | auto-relecture | IA | feature/us-32-alerte-stock | #5 | Fait |
| US-33 | Recherche par mots-clés | 3 | Romaissaa | - | - | - | - | Non réalisée |

## Definition of Done

Tests verts · lint propre · CI verte · Quality Gate réussie · revue faite · IA.md à jour.

## Daily

| Membre | Depuis le début | D'ici la fin | Blocage |
|---|---|---|---|
| Romaissaa | Dépôt préparé, main protégée, US-32 | Conflit, rétrospective, livraison | Travail en solo : pas de deuxième relecteur |

## Rétrospective

| Commencer | Arrêter | Continuer |
|---|---|---|
| Vérifier la branche et le dossier avant chaque commande | Coller des commandes dans un fichier | Tester et lancer ruff avant de pousser |

Indicateur DORA du sprint : 4 fusions sur main (PR #4 à #7).
| 2026-12-29 | TP7 | Claude | « Aide-moi pour l'étape 4 (US-32) » | Alerte, AlerteStock | Code proposé par l'IA, tests verts | test_us32_alerte_stock.py |