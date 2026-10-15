# Probabilités et statistiques appliquées

> [Read in English](README.md)

**Cours :** Applied Probability and Statistics, M1 Intelligence Artificielle, semestre 7, Université Grenoble Alpes (partagé avec le M1 Mathématiques appliquées)

Quatre séances de TP en Python, sous Jupyter, d'une première heure avec numpy
et pandas jusqu'à une prévision de températures sur la France par vecteur
gaussien. L'édition 2026 fait passer le cours de R à Python ; chaque séance
arrive sous forme de sujet PDF et se rend sous forme de notebook. Les feuilles
d'exercices, les tests courts et l'examen d'entraînement se font sur papier et
ne sont pas ici.

## Les TP

| Dossier | Problème | Résolu avec | Fourni |
|---|---|---|---|
| [Lab0-first-steps-in-python/](Lab0-first-steps-in-python/) | Échauffement Python pour qui vient de R : types d'objets, code vectorisé plutôt que boucles, tirages discrets, un premier DataFrame | numpy, pandas, `rng.choice`, `scipy.stats.poisson` | PDF, `data.zip` (deux CSV) |
| [Lab1-descriptive-statistics-and-simulation/](Lab1-descriptive-statistics-and-simulation/) | Résumés et graphiques d'un échantillon, quatre lois simulées contre leur densité, loi des grands nombres et théorème central limite observés | numpy, `scipy.stats`, matplotlib | sujet PDF, aide-mémoire PDF |
| [Lab2-estimators-exponential-model/](Lab2-estimators-exponential-model/) | Théorèmes limites sur quatre modèles, deux estimateurs du paramètre exponentiel comparés par risque et loi limite, intervalles de confiance exact et asymptotique | simulation, méthode delta, quantiles du khi-deux et de la normale | sujet PDF, aide-mémoire PDF |
| [Lab3-kriging-surrogate-model/](Lab3-kriging-surrogate-model/) | Un modèle de substitution par krigeage d'un simulateur énergétique de bâtiment, à partir de 1000 simulations EnergyPlus : portée et pépite ajustées par vraisemblance, validation sur des simulations mises de côté, apprentissage actif guidé par la variance de krigeage | régression par processus gaussien, vraisemblance concentrée, hypercube latin maximin | notebook, `out_py.csv` |

Chaque sujet est d'abord venu en PDF, puis en notebook à compléter ; les deux sont dans `handout/`. Le notebook du Lab 3 apporte un nouveau sujet : le Lab 3 de l'an dernier (températures sur la France) et son portage Python sont passés dans `past-year-in-r/`.

## Mise en place

Les TP tournent dans `m1ai`, l'environnement du M1, qui est aussi le noyau
Jupyter que nomment tous les notebooks et livres. Il est déclaré dans
[`Master/M1/environment/`](../../environment/README.md), qui le construit à partir de
verrous, à l'identique sur chaque machine :

```bash
../../environment/install-environments.sh m1ai   # une fois par machine
conda activate m1ai
```

Le rendu est le notebook de l'équipe, complété et exécuté sur place ; Quarto produit le livre expliqué :

```bash
cd Lab1-descriptive-statistics-and-simulation/solution && jupyter nbconvert --to notebook --execute --inplace TP1.ipynb && cd ../..   # le rendu, exécuté
cd Lab1-descriptive-statistics-and-simulation/solution-explained && quarto render   # le livre, dans _book/, servi par le site
```

## Organisation

Chaque TP garde ce que l'équipe a distribué dans `handout/` (le sujet PDF, son
extraction `.txt` pour grep, l'aide-mémoire, l'archive de données). Les jeux de
données sont dans `solution/`, là où le code les lit. `.publishignore` retient
tout cela : ce qu'un dossier montre sur GitHub est mon travail et rien d'autre,
un README qui dit ce qui est demandé, avec mes mots, le rendu et le livre.

```
AppliedProbabilityAndStatistics/
|-- past-year-in-r/              <- l'édition 2025, en R Markdown : gardée en référence, plus maintenue
|-- Lab0-first-steps-in-python/
|   |-- handout/                 <- le sujet PDF et data.zip
|   |-- README.md                <- la demande, avec mes mots
|   |-- solution/                <- le rendu : TP0.ipynb complété, le paquet lab0/ qu'il appelle, les deux CSV
|   |-- solution-explained/      <- le livre Quarto qui le refait, section par section
|-- Lab1-descriptive-statistics-and-simulation/
|-- Lab2-estimators-exponential-model/
|-- Lab3-kriging-surrogate-model/
|   |-- solution/                <- le rendu TP3.ipynb, le paquet lab3/, ses tests et out_py.csv
```

`solution/` est ce que reçoit l'enseignant : le notebook de l'équipe, chaque trou
rempli et chaque question répondue, exécuté, et à côté le code dans un petit
paquet (un module par exercice, chaque fonction publique avec son contrat) que
le notebook appelle. `solution-explained/` est un livre Quarto, organisé comme un
rapport LaTeX (un dossier par section), qui explique le même code à un junior
débutant : ce qui est demandé, ce qui est fait et pourquoi, la fonction montrée
depuis le paquet puis exécutée, une figure qui se lit seule, et un dernier
chapitre copié des notes de cours.

## Où vivent les explications

Pas ici. Les concepts dont chaque TP a besoin — espaces probabilisés, variables
aléatoires réelles, simulation de variables aléatoires, vecteurs aléatoires et
espérance conditionnelle, estimation paramétrique, loi des grands nombres et
théorème central limite — sont rédigés dans un coffre Obsidian séparé, une note
par concept, à côté des diapositives de cours dont ils viennent, des feuilles
d'exercices, des tests et des manuels. Chaque livre nomme la note qui porte une
idée au lieu de la réexpliquer, et son chapitre de rappel en copie les quelques
morceaux à garder sous la main. Un commentaire ici qui se met à enseigner la
théorie a sa place dans cette note.

## Sources

Les sujets, la correction officielle et les jeux de données ne sont **pas
redistribués ici** : voir [NOTICE](../../../../NOTICE). Ils restent avec le travail, côté privé, dans
chaque dossier de TP, et `.publishignore` les tient hors de cette copie. Ce qui
est publié est le travail écrit à partir d'eux.
