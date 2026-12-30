# MarketPulse

Projet final Python — ESILV A4, Ingénierie financière.

## Présentation

MarketPulse est une application interactive permettant de comparer
les performances historiques de BNP Paribas et Société Générale
à celles du CAC 40.

## Équipe

- Malog7
- Lapoutre772

## Fonctionnalités

- Acquisition automatique des données financières.
- Nettoyage et alignement des séries temporelles.
- Calcul des rendements journaliers et des performances cumulées.
- Comparaison des instruments en base 100.
- Mesure des écarts de performance avec le CAC 40.
- Dashboard interactif avec sélection de période.
- Gestion des données indisponibles.
- Module complémentaire de calcul des indicateurs de risque :
  volatilité annualisée, maximum drawdown et corrélations.

## Installation

Prérequis : Python 3.12 et Git.

```bash
git clone https://github.com/Malog7/MarketPulse.git
cd MarketPulse
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Lancement

```bash
python -m src.app.main
```

Ouvrir http://127.0.0.1:8050 dans un navigateur.
Dans GitHub Codespaces, ouvrir le port 8050.

## Données financières

| Instrument | Ticker |
|---|---|
| BNP Paribas | BNP.PA |
| Société Générale | GLE.PA |
| CAC 40 | ^FCHI |

- Source : Yahoo Finance, via yfinance.
- Historique : un an.
- Fréquence : quotidienne.
- Devise : EUR.
- Cours de clôture hors dividendes.
- Conservation des dates communes aux trois instruments.
- Suppression des doublons et des observations incomplètes.

## Méthodologie financière

Pour un prix P(t) à la date t :

- Rendement journalier : P(t) / P(t-1) - 1.
- Performance cumulée : P(t) / P(0) - 1.
- Base 100 : 100 × P(t) / P(0).
- Performance relative : performance cumulée de l'instrument
  moins celle du CAC 40, exprimée en points de pourcentage.

Les performances sont recalculées à partir de la première
observation de la période sélectionnée.

## Architecture

- `src/data/` : acquisition et nettoyage.
- `src/analytics/` : calculs financiers.
- `src/app/` : dashboard Dash et interactions.
- `tests/` : tests automatisés.
- `scripts/` : scripts de vérification.
- `.github/workflows/` : intégration continue.
- `docs/` : documentation du projet.

## Tests et qualité

```bash
./scripts/check.sh
```

Commandes individuelles :

```bash
python -m pytest -v
ruff check .
ruff format --check .
```

Les tests utilisent des données locales et simulées pour
limiter leur dépendance aux services externes.

GitHub Actions automatise les contrôles de qualité et les tests.

## Limites

- Dépendance à la disponibilité de Yahoo Finance.
- Performances hors dividendes.
- Données actualisées au démarrage de l'application.
- Analyse historique sans prédiction des cours.
- Aucun conseil en investissement.

## Documentation et gestion de projet

- [Cahier des charges](docs/PROJECT_SCOPE.md)
- [Backlog GitHub](https://github.com/Malog7/MarketPulse/issues)
- [Pull Requests](https://github.com/Malog7/MarketPulse/pulls)

Le développement suit un processus collaboratif :
Issue, branche, commit, Pull Request, revue et fusion.