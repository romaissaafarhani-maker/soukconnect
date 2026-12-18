# Journal IA

Règle d'or : je dois pouvoir expliquer chaque ligne que je commite.
Une entrée par usage en zone orange (et par usage notable en zone verte).

| Date | TP | Outil | Prompt (résumé) | Gardé | Modifié ou rejeté, et pourquoi | Vérifié par |
|---|---|---|---|---|---|---|
| 2026-09-15 | TP1 | Assistant de l'établissement | « Explique la différence entre git add et git commit » | L'explication des zones | Rien : confirmée par le chapitre 2 de Pro Git | Lecture de la doc |
## TP2 : audit d'une hiérarchie générée par l'IA

**Assistant utilisé :** <nom de l'assistant>

**Prompt :** « Modélise les produits et les paiements de SoukConnect en Python orienté objet. »

**Constat général :** la réponse est plutôt bonne : prix en Decimal (classe Money), pas de getters/setters inutiles, pas de isinstance, hiérarchie de 3 niveaux au maximum. Quelques défauts mineurs : noms en anglais, variable `l` peu lisible, `weight_kg` en float.

**Défauts trouvés :**
1. Paiement à la livraison : appeler `process()` avant l'encaissement fait passer le paiement en FAILED au lieu de le laisser en PENDING, et remet le stock à tort.
2. `Order.add` réserve le stock dès l'ajout d'une ligne, et `reserve()` ne vérifie pas la quantité (une quantité négative augmenterait le stock).
3. `Payment.process()` et `refund()` modifient le stock : le paiement mélange l'argent et l'inventaire.

**Ce que j'aurais fait autrement :**
1. Laisser le paiement en PENDING tant que l'argent n'est pas encaissé.
2. Ne réserver le stock qu'à la passation de la commande, avec un contrôle de la quantité (comme `verifier_quantite()`).
3. Séparer les responsabilités : le paiement gère l'argent, la commande ou le produit gère le stock.
