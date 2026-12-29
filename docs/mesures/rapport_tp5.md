# Rapport de mesures · TP5

Binôme : ……………… · Date : ……………… · Machine : processeur ………, mémoire ……… Go, Python 3.…

## 1. Prédictions (écrites AVANT de lancer le script, IA éteinte)

| Opération | Complexité prédite | Temps prédit pour n = 100 000 si n = 1 000 prend 1 unité |
|---|---|---|
| Filtre linéaire d'une fourchette de prix | O(…) | … unités |
| Recherche dans l'arbre binaire (prix aléatoires) | O(…) | … unités |
| Liste triée + bisect | O(…) | … unités |
| Construction de l'arbre avec des prix déjà triés | O(…) | doubler n multiplie le temps par … |

## 2. Mesures

Collez ici le tableau affiché par `python -m mesures.bench_tp5` (médiane de 5 séries).

| n | hauteur de l'arbre | linéaire (ms) | arbre (ms) | bisect (ms) |
|---|---|---|---|---|
| 1 000 | 23 | 0.1097 | 0.0036 | 0.0009 |
| 10 000 | 30 | 1.3763 | 0.0033 | 0.0010 |
| 100 000 | 39 | 13.8333 | 0.0045 | 0.0014 |

![Courbe temps = f(n)](courbe_tp5.png)

Arbre dégénéré : n = 1 000 : 95.5 ms · n = 2 000 : 432.9 ms · n = 4 000 : 1459.6 ms

![Courbe temps = f(n)](courbe_tp5.png)

## 3. Interprétation (trois phrases au minimum)

1. Prédiction et mesure concordent-elles pour chaque structure ? Citez les rapports de temps mesurés.
2. Quels écarts constatez-vous (constantes, cache, ramasse-miettes, coût des `Decimal`) et comment les expliquez-vous ?
3. Quelle structure recommandez-vous pour l'écran « produits entre 100 et 300 DH » de SoukConnect, et à quelle condition (équilibrage de l'arbre) ?