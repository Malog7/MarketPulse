# MarketPulse - Project Scope

## 1. Équipe

- Membres : Malog7 et Lapoutre772
- Référent : à confirmer
- Formation : ESILV A4 - Ingénierie financière
- Date de création : 26/12/2026
- Statut : en attente de validation pédagogique
- Dépôt : https://github.com/Malog7/MarketPulse

## 2. Objectif du projet

Développer une application Python permettant
de comparer les performances de BNP Paribas
et Société Générale à celles du CAC 40.

L'application s'adresse aux étudiants et aux
utilisateurs souhaitant analyser les performances
historiques de ces instruments financiers.

## 3. Instruments financiers

| Instrument | Ticker | Marché |
|---|---|---|
| BNP Paribas | BNP.PA | Euronext Paris |
| Société Générale | GLE.PA | Euronext Paris |
| CAC 40 | ^FCHI | Euronext Paris |

Ces deux banques appartiennent au même secteur
et sont comparées à un indice français commun.

Source envisagée : Yahoo Finance.

## 4. Données financières

- Historique : 1 an.
- Fréquence : quotidienne.
- Devise : EUR.
- Prix : cours de clôture comparables.
- Analyse des performances hors dividendes.
- Alignement des trois séries sur les dates communes.
- Exclusion des dates sans données communes.
- Contrôle des valeurs manquantes.

## 5. Indicateurs financiers

- Rendements quotidiens.
- Performances cumulées.
- Évolution en base 100.
- Écarts de performance par rapport au CAC 40.

## 6. Dashboard

Le dashboard sera développé avec Dash.

Il comportera :
- Un graphique comparatif des trois séries.
- Les performances des trois instruments.
- Un sélecteur de période.
- Des messages en cas de données indisponibles.
- La période, la fréquence et les unités.

## 7. Environnement technique

- Python 3.12
- Pandas
- yfinance
- Dash et Plotly
- Git et GitHub
- GitHub Codespaces
- Pytest
- Ruff
- GitHub Actions

## 8. Organisation du travail

Malog7 :
- Calculs financiers.
- Tests des indicateurs.

Lapoutre772 :
- Acquisition et nettoyage des données.
- Développement du dashboard.

Les deux étudiants participent aux revues de code,
à la documentation et à l'intégration.

Le backlog sera organisé dans GitHub Issues.
Chaque Issue aura un responsable, un reviewer
et des critères d'acceptation.

## 9. Qualité et reproductibilité

- Tests automatisés avec des données locales.
- Contrôles de qualité avec Ruff.
- Intégration continue avec GitHub Actions.
- Documentation des commandes dans le README.
- Aucun identifiant confidentiel dans le dépôt.

## 10. Limites

- Dépendance à la disponibilité de Yahoo Finance.
- Analyse historique sans prédiction des cours.
- Pas de conseil en investissement.
- Pas de déploiement externe obligatoire.
## 11. Backlog

Les tâches du projet sont organisées dans GitHub Issues.

[Accéder au backlog](https://github.com/Malog7/MarketPulse/issues)

Chaque fonctionnalité suit le processus suivant :
Issue, branche, commit, Pull Request, revue et fusion.

## 12. Installation et lancement prévus

Installation des dépendances :

    pip install -r requirements.txt

Lancement de l'application :

    python -m src.app.main

## 13. Tests et qualité du code

Exécution des tests :

    pytest -q

Vérification de la qualité du code :

    ruff check .

Vérification du formatage :

    ruff format --check .

Les tests utiliseront des données locales afin de
ne pas dépendre de la disponibilité de Yahoo Finance.