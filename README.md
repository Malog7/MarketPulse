# MarketPulse

Projet final Python, Git et Linux, ESILV A4 Ingénierie financière.

MarketPulse compare sur un an les performances de BNP Paribas et de Société Générale à celle du CAC 40. Les données viennent de Yahoo Finance et les résultats s'affichent dans un dashboard Dash.

![Dashboard MarketPulse](docs/dashboard.jpg)

## Équipe


| Membre | GitHub | Contribution au projet |
|---|---|---|
| Malo Grasmuck | @Malog7 | Calculs financiers, risque, tests, CI et revues de code |
| Maxence Batongue | @Lapoutre772 | Acquisition et nettoyage des données, dashboard, documentation et revues de code |
| Alban Deboichet | @Albadu78 | Aucune contribution visible dans le dépôt à la date du rendu |
| Leopold Lefebure de Boulongne | @LeopoldLef | Aucune contribution visible dans le dépôt à la date du rendu |

## Instruments

| Instrument | Ticker Yahoo | Rôle |
|---|---|---|
| BNP Paribas | `BNP.PA` | Action étudiée |
| Société Générale | `GLE.PA` | Action étudiée |
| CAC 40 | `^FCHI` | Indice de référence |

Les trois séries sont cotées à Paris, en euros, avec le même calendrier de bourse.

## Lancer le projet

Sous Linux, une seule commande installe les dépendances, lance les tests puis démarre le dashboard :

```bash
./scripts/run.sh
```

Le dashboard s'ouvre ensuite sur http://127.0.0.1:8050/.

Dans GitHub Codespaces, ouvrir le port 8050 depuis l'onglet Ports
pour accéder au dashboard.
Sous Windows (PowerShell) :

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.app.main
```

Python 3.12 est la version utilisée par la CI.

## Tests et qualité du code

```bash
./scripts/check.sh
```

Ce script lance `ruff check`, `ruff format --check` et `pytest`, comme la CI GitHub Actions à chaque pull request. Les tests n'appellent jamais Yahoo Finance : ils utilisent des données construites à la main.

## Ce que montre le dashboard

- La période analysée, le nombre de séances et la source des données.
- La performance de chaque instrument sur la période, en %.
- L'écart de chaque banque avec le CAC 40, en points de pourcentage.
- Les trois courbes en base 100.
- Un choix de période : 3 mois, 6 mois ou 1 an. Les chiffres et la base 100 sont recalculés à chaque changement.

## Organisation du code

```
src/data/       téléchargement (download.py), nettoyage (clean.py), cache (cache.py)
src/analytics/  rendements, performances, base 100, écart au CAC 40, risque
src/app/        page Dash (layout.py), interactions (callbacks.py), lancement (main.py)
tests/          tests unitaires de chaque module
scripts/        run.sh (lancement) et check.sh (contrôles)
```

Le dashboard ne refait aucun calcul : il appelle les fonctions de `src/analytics`.

## Hypothèses de calcul

- Prix de clôture quotidiens, ajustés des divisions d'actions mais pas des dividendes, car le CAC 40 (`^FCHI`) n'intègre pas les dividendes non plus.
- Rendement journalier : prix du jour / prix de la veille - 1.
- Performance cumulée : dernier prix / premier prix - 1.
- Base 100 : prix du jour / premier prix x 100.
- Écart avec l'indice : performance de l'action moins performance du CAC 40.
- Seules les dates où les trois séries ont un prix sont gardées. Une date en double garde son dernier prix. Aucun prix manquant n'est inventé.
- Les performances sont recalculées à partir de la première date de la période sélectionnée.
## Données et cache

Chaque téléchargement réussi est enregistré dans `data/cache/prices.csv`. Si Yahoo Finance ne répond pas au lancement suivant, le dashboard affiche ces données en le signalant clairement. Sans connexion ni cache, une page d'erreur s'affiche à la place du dashboard. Le cache n'est pas versionné.

## Limites

- Le projet dépend de Yahoo Finance, accessible via la bibliothèque `yfinance`, qui n'est pas une API officielle.
- La performance des deux banques est légèrement sous-estimée, puisque leurs dividendes ne sont pas comptés.
- Analyse historique uniquement : pas de prévision et pas de conseil en investissement.

## Documentation

- [Cahier des charges](docs/PROJECT_SCOPE.md)
- [Backlog](https://github.com/Malog7/MarketPulse/issues)
- [Pull Requests](https://github.com/Malog7/MarketPulse/pulls)

Le développement suit un processus collaboratif : issue, branche,
commit, Pull Request, revue de code et fusion.