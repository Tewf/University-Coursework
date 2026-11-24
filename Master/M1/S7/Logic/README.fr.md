# Logic for Artificial Intelligence

> [Read in English](README.md)

**Cours :** Logic for Artificial Intelligence, M1 Intelligence Artificielle, semestre 7, Université Grenoble Alpes
**Site du cours :** <https://m1ai-logic-b65219.gricad-pages.univ-grenoble-alpes.fr/>, publié sous CC BY-SA 4.0 ; les supports ne nomment pas d'auteur

Huit séances qui poursuivent une seule question, $KB \models \alpha$, par une
méthode différente chaque semaine. Les séances 1 et 2 sont des TD papier et ne
laissent rien à exécuter ; ce dossier commence à la séance 3, la première qui
livre du code.

## Les TP

| Dossier | Problème | Résolu avec | Fourni |
|---|---|---|---|
| [Lab3-sat-and-dpll/](Lab3-sat-and-dpll/) | Écrire un solveur DPLL, le confronter à Z3, retrouver la transition de phase du 3-SAT, encoder la coloration de graphe en CNF, instrumenter le chaînage avant | Python, Z3, matplotlib | notebook sujet, `requirements.txt`, les deux scripts d'installation |
| [Lab6-prolog-and-datalog/](Lab6-prolog-and-datalog/) | Interroger un arbre généalogique par SLD-résolution et lire la trace, écrire des prédicats sur les listes, faire terminer l'accessibilité sur un graphe cyclique, utiliser la négation par l'échec, rendre une règle récursive à gauche Datalog par tabulation | SWI-Prolog | le PDF du TP |
| [Lab7-answer-set-programming/](Lab7-answer-set-programming/) | Programmes ASP avec clingo : modèles stables, générer et tester, optimisation, coût de l'instanciation | clingo | le PDF du TP |

Les séances suivantes s'ajoutent au fur et à mesure.

## Le projet

[Project/](Project/README.md), Alpes Advisor : une base de connaissances sur les
Alpes françaises traitée en logique du premier ordre, en résolution
propositionnelle, en Prolog et en ASP, en binôme, à rendre le 22 novembre 2026.
L'équipe fournit une page d'énoncé et un zip de départ avec les données.

## Mise en place

Le cours tourne dans `m1ai`, l'environnement du M1, dont le noyau Jupyter du même
nom fait tourner les notebooks. Il contient ce que liste le
`requirements.txt` des enseignants du TP 3, donc leur script `.venv` n'est pas
nécessaire. Il est déclaré dans
[`Master/M1/environment/`](../../environment/README.md), qui le construit à partir de
verrous, à l'identique sur chaque machine :

```bash
../../environment/install-environments.sh m1ai   # une fois par machine
conda activate m1ai
```

Lancer Prolog, Datalog et clingo, au terminal et dans VS Code :
[running-prolog-datalog-and-asp.md](running-prolog-datalog-and-asp.md) (en anglais).

## Structure des dossiers

Chaque TP garde son propre `handout/` : ce que les enseignants ont distribué
pour ce travail reste à côté du travail. `.publishignore` les retient tous, donc
ce qu'un dossier montre est mon travail — un README qui dit ce qui est demandé
avec mes mots, le notebook complété dans `solution/`.

| Path | Role |
|---|---|
| `Lab3-sat-and-dpll/` |  |
| `Lab3-sat-and-dpll/handout/` | notebook sujet, PDF d'installation, requirements.txt, setup.sh, setup.ps1 |
| `Lab3-sat-and-dpll/solution/` | le notebook sujet complété et exécuté, le rendu |
| `Lab3-sat-and-dpll/README.md` | the folder's page |
| `Lab6-prolog-and-datalog/` |  |
| `Lab6-prolog-and-datalog/handout/` | le PDF du TP et son texte |
| `Lab6-prolog-and-datalog/solution/` | un fichier Prolog par exercice |
| `Lab6-prolog-and-datalog/README.md` | the folder's page |
| `Lab7-answer-set-programming/` |  |
| `Lab7-answer-set-programming/handout/` | le PDF du TP et son texte |
| `Lab7-answer-set-programming/solution/` | un programme clingo par question, les réponses écrites, leur vérification |
| `Lab7-answer-set-programming/README.md` | the folder's page |
| `Project/` |  |
| `Project/handout/` | l'énoncé en PDF, son texte, le zip de départ |
| `Project/solution/` | le kit de départ décompressé puis complété, le rendu |
| `Project/README.md` | the folder's page |

## Où vivent les explications

Pas ici. Le fragment de Horn, les chaînages avant et arrière, DPLL et ses
simplifications, CDCL, WalkSAT et la frontière de complexité autour de SAT sont
chacun une note dans un coffre Obsidian séparé, à côté du support dont ils
viennent — comme les deux TD papier, qui ne produisent aucun code. Un
commentaire qui se met ici à enseigner la théorie appartient à cette note.

## Supports de cours

Le notebook sujet, le guide d'installation, `requirements.txt` et les deux
scripts d'installation ne sont **pas redistribués ici** : voir
[NOTICE](../../../../NOTICE). Ils restent avec le travail du côté privé dans le
`handout/` de leur TP, et `.publishignore` les tient tous hors de cette copie.
Ce qui est versionné est écrit à partir d'eux.
