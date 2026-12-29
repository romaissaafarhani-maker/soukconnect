# SoukConnect

Plateforme SaaS de vente en ligne pour les coopératives d'artisans marocains.
Projet fil rouge du module M114 · Développement web et génie logiciel (INNIA, Settat).

## Auteure (travail en solo)

| Nom | Compte GitHub |
|---|---|
| Romaissaa FARHANI | @romaissaafarhani-maker |

## Choix de la pile (mini-ADR)

- **Décision** : API en FastAPI, comme le domaine écrit en Python.
- **Raisons** : validation et documentation OpenAPI intégrées ; aucun code métier à réécrire.
- **Conséquence** : montants en centimes et codes HTTP définis par le contrat.

## Installer

```bash
git clone https://github.com/romaissaafarhani-maker/soukconnect.git
cd soukconnect
python -m venv .venv
# Windows : .venv\Scripts\Activate.ps1   ·   Linux / macOS : source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancer

| Pour | Commande |
|---|---|
| les tests | `python -m pytest --cov` |
| l'application (http://127.0.0.1:8000/) | `uvicorn soukconnect.api:app --reload` |
| l'évaluation de l'assistant | `python -m mesures.evaluer_assistant` |

La documentation de l'API est sur http://127.0.0.1:8000/docs.

## API REST (`/api/v1`)

| Méthode | Ressource | Succès | Erreurs |
|---|---|---|---|
| GET | `/produits`, `/produits/{sku}`, `/categories` | 200 | 404, 422 |
| POST | `/paniers` | 201 | |
| GET | `/paniers/{id}` | 200 | 404 |
| POST, DELETE | `/paniers/{id}/lignes` (DELETE : `/{sku}`) | 200 | 404, 409, 422 |
| POST | `/commandes` | 201 | 400, 402, 409 |
| GET | `/commandes/{numero}` | 200 | 403, 404 |
| POST | `/commandes/{numero}/expedition` | 200 | 409 |
| DELETE | `/commandes/{numero}` | 204 | 409 |
| POST | `/assistant/questions` | 200 | 422 |

## Architecture

`web/` → `api.py` → services → domaine et dépôts en mémoire. L'API appelle aussi `assistant.py`, qui lit `donnees/faq/`.

## Assistant client

Recherche TF-IDF et réponse extractive avec source. Évaluation sur 15 questions : hit@1 = 87 %, hit@3 = 100 %.

## Limites connues

- Données perdues au redémarrage (tout est en mémoire).
- Pas d'authentification réelle ; les routes d'expédition et d'annulation sont ouvertes.
- Accès concurrents au stock non protégés.
- Du TP7, seules les user stories US-32 et US-33 sont réalisées.
- Une partie du code a été produite avec une IA (voir `IA.md`).