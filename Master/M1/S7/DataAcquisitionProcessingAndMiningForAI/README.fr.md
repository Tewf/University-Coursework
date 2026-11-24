# Data Acquisition, Processing and Mining for AI

> [Read in English](README.md)

**Cours :** Data Acquisition, Processing and Mining for AI, M1 Intelligence Artificielle, semestre 7, Université Grenoble Alpes

Une chaîne de traitement, construite deux fois. Les TP hebdomadaires enseignent
chaque étape sur un jeu de données fourni par l'équipe pédagogique . Le projet
en binôme reprend ensuite les mêmes étapes de bout en bout sur une API vivante
que l'on choisit soi-même — récupérer les données, les nettoyer, et terminer sur
un résultat de fouille lisible par quelqu'un d'autre.

## Les TP

| Dossier | Problème | Résolu avec | Fourni |
|---|---|---|---|
| [Lab1-pandas-taxi-data/](Lab1-pandas-taxi-data/) | 200 000 courses de taxi new-yorkais : charger le Parquet, masquer les lignes impossibles, dériver durée et heure de prise en charge, agréger et tracer | pandas, NumPy, matplotlib | notebook sujet, l'échantillon Parquet |
| [Lab2-duckdb-sql-taxi-data/](Lab2-duckdb-sql-taxi-data/) | Construire une table de variables avec des jointures sur les données de taxi et la table de zones, la vérifier avec des anti-jointures, calculer des fonctions fenêtre, et échantillonner | DuckDB, SQL | notebook sujet, les deux jeux de données |
| [Lab3-web-api-open-library/](Lab3-web-api-open-library/) | Écrire un client réseau qui réessaie avec backoff, paginer Open Library, et stocker le jeu de données avec un journal d'acquisition | requests, pandas, Parquet | notebook sujet, enregistrements d'API pour mode hors ligne |
| [Lab4-web-scraping-books/](Lab4-web-scraping-books/) | Analyser les pages de listing en lignes, suivre les liens de page suivante, récupérer les pages détail, et stocker les deux en Parquet | BeautifulSoup, pandas, Parquet | notebook sujet, enregistrements HTML pour mode hors ligne |
| [Lab5-eda-taxi-data/](Lab5-eda-taxi-data/) | Retour à l'échantillon taxi : trouver pourquoi cinq colonnes se vident sur les mêmes courses, trier les valeurs impossibles, extrêmes et ambiguës, et rédiger un rapport de constats classés | pandas, seaborn | notebook sujet, modèle de rapport, l'échantillon taxi |
| [Lab6-cleaning-and-leakage/](Lab6-cleaning-and-leakage/) | Transformer les constats du Lab 5 en pipeline de nettoyage journalisé, puis trouver et retirer les trois fuites derrière une AUC de 0,996 sur un fichier de churn synthétique | pandas, scikit-learn | notebook sujet, le fichier churn (l'échantillon taxi est celui du Lab 1) |
| [Lab7-kmeans-clustering/](Lab7-kmeans-clustering/) | Écrire les k-moyennes de Lloyd en NumPy et les vérifier contre scikit-learn, puis partitionner 50 000 courses de taxi, nommer les quatre groupes et y trouver les compteurs restés allumés | NumPy, scikit-learn | notebook sujet (l'échantillon taxi est celui du Lab 1, la table des zones celle du Lab 2) |
| [Lab8-association-rules-online-retail/](Lab8-association-rules-online-retail/) | À la maison : transformer 541 909 lignes de vente d'une boutique en ligne britannique en paniers, lancer Apriori et lire ses règles par lift et support, mesurer ce que coûte un seuil divisé par deux, puis écrire Apriori à la main | mlxtend, pandas | notebook sujet, le fichier Online Retail |

## Le projet

En binôme fixe, noté sur 20, décrit dans `Project/handout/`. Quatre dépôts Moodle le
jalonnent :

| Jalon | Échéance | Contient |
|---|---|---|
| M0 | avant le TP de la semaine 3 | le binôme, la source choisie, et la tranche de données sur laquelle on s'engage |
| M1 | avant le TP de la semaine 4 | un journal de ce qui a été récupéré, le code qui l'a récupéré, et les dimensions de chaque fichier Parquet produit |
| M2 | avant le TP de la semaine 6 | la fiche de données d'une page et le notebook exploratoire |
| M3 | soutenance au TP de la semaine 8, fichiers une semaine plus tard | le notebook de la chaîne complète, un rapport de 3 à 5 pages, la fiche de données finale |

Huit sources sont proposées — Crossref, GitHub, Hacker News, Open-Meteo, TMDB,
MediaWiki, data.gouv.fr et Twitch. Quatre contraintes valent quelle que soit
celle retenue : interroger l'API plutôt que de scraper, garder les gros
téléchargements hors des heures de TP, lire chaque identifiant depuis
l'environnement plutôt que depuis une cellule de notebook, et indiquer dans le
rapport quelles données personnelles ont été collectées et lesquelles ont été
écartées.

**Aucune donnée collectée n'est publiée.** Le Parquet brut du projet et les
réponses d'API mises en cache sont dans `Project/solution/data/`, pour relire la
collecte sans clé, et `.publishignore` retient ce dossier de la copie publique .
Ce qui est publié, c'est le code qui les a produits et ce qui en est écrit.

## Mise en place

Le cours fournit un seul environnement conda, `datacq`, épinglé dans un
`environment.yml` livré avec l'archive de mise en place sur Moodle. C'est le
fichier de l'équipe pédagogique et il n'est pas rediffusé ici (voir
[NOTICE](../../../../NOTICE)) ; il vit dans `Setup/handout/` avec le reste de
l'archive de mise en place, et il épingle Python 3.12 avec pandas, NumPy,
DuckDB, pyarrow, requests, BeautifulSoup, matplotlib, seaborn, scikit-learn,
mlxtend et Jupyter.

Ici, l'environnement `m1ai`, commun à tout le M1, le remplace : il garde chacune
de ces versions, et il enregistre aussi le noyau Jupyter sous le nom de l'équipe,
`datacq`, si bien que leurs notebooks et le projet partagé s'ouvrent sans
changement. Voir [`Master/M1/environment/`](../../environment/README.md).

```bash
../../environment/install-environments.sh m1ai   # une fois par machine
conda activate m1ai
python Setup/handout/verify_setup.py   # affiche SETUP OK quand tous les imports passent
```

## Structure des dossiers

Chaque unité garde son propre `handout/` : ce que l'équipe pédagogique a fourni
pour ce travail-là vit à côté de ce travail-là, plutôt qu'en un seul tas à la
racine du cours. Chaque TP a ensuite une réponse : `solution/`, le notebook de
l'équipe complété sous son propre nom, qui tourne depuis ce dossier avec les
données, enregistrements ou modèle dont il a besoin copiés dedans.
`.publishignore` retient tous les `handout/` ainsi que les données et
enregistrements de l'équipe : ce qu'un dossier montre est donc mon travail — un
README qui dit ce qui est demandé avec mes mots, le notebook complété.

| Path | Role |
|---|---|
| `Setup/` |  |
| `Setup/handout/` | guide de mise en place, environment.yml, verify_setup.py |
| `Setup/handout/` | le notebook sujet lab1.ipynb et l'échantillon de taxis, déballé |
| `Setup/solution/` | lab1.ipynb complété et exécuté, le data/raw/ qu'il lit |
| `Setup/README.md` | the folder's page |
| `Lab3-web-api-open-library/` |  |
| `Lab3-web-api-open-library/solution/` | lab3.ipynb, fixtures/ (réponses enregistrées pour le mode hors ligne) |
| `Lab5-eda-taxi-data/` |  |
| `Lab5-eda-taxi-data/solution/` | lab5.ipynb, findings_template.md, data/raw/, le findings.md qu'il écrit |
| `Project/` |  |
| `Project/handout/` | le sujet du projet, le modèle de fiche de données |
| `Project/solution/` | acquire_movies.py, son journal et ses dimensions, data_card.md, data/ |
| `Project/README.md` | the folder's page |

## Où vivent les explications

Les notions qui portent chaque TP, Parquet et stockage en
colonnes, pagination et limites de débit des API, données bien rangées, les
décisions de nettoyage qui méritent d'être consignées, règles d'association et
clustering, sont des notes dans un coffre Obsidian séparé, à côté du cours
dont elles viennent.

## Matériel source

Le sujet du projet, le modèle de fiche de données, le guide de mise en place,
`environment.yml`, `verify_setup.py`, les notebooks sujets, les jeux de données, enregistrements
et modèle qu'ils lisent ne sont **pas rediffusés ici** : voir
[NOTICE](../../../../NOTICE). Chacun reste à côté du travail, côté privé, dans le
`handout/` de l'unité à laquelle il appartient et, quand un rendu le lit, en
copie dans le `solution/` de cette unité ; `.publishignore` les retient tous de
cette copie. Ce qui est versionné est écrit contre eux.
