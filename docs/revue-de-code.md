# Grille de revue de code (TP7)

Règle de bienveillance : on commente le code, jamais la personne. On propose plutôt qu'on impose.

| Critère | Questions à se poser | OK / À revoir | Commentaire |
|---|---|---|---|
| Lisibilité | Noms explicites ? Fonctions courtes ? PEP 8 respecté ? | | |
| Correction | Cas limites traités ? Erreurs gérées par des exceptions métier ? Besoin de la user story couvert ? | | |
| Conception | Une responsabilité par classe ? Couches respectées (pas de règle métier dans l'API) ? Pas de duplication ? | | |
| Sécurité | Entrées validées ? Aucun secret dans le code ? | | |
| Tests | Un test par scénario Gherkin ? Tests lisibles (AAA) ? CI et Quality Gate vertes ? | | |

## Relecture par l'IA (3e relecteur)

- Ce que l'IA a signalé et que nous avions vu : aucun point noté avant sa relecture.
- Ce que l'IA a signalé et que nous n'avions pas vu : événement commande_payee jamais publié par l'application, alertes en double ou répétées, stock réservé non payé compté, cas limite à 5 non testé.
- Ce que nous avons vu et que l'IA a manqué : rien de plus (travail en solo, pas de relecture humaine indépendante).
- Remarques de l'IA rejetées, et pourquoi : aucune rejetée ; elles ne sont pas corrigées dans ce sprint.