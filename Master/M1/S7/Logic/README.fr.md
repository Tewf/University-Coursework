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

Les séances suivantes s'ajoutent au fur et à mesure.

## Mise en place

Chaque TP déclare ses propres dépendances plutôt que de partager un
environnement de cours. Le TP 3 utilise un `.venv` construit par le script des
enseignants, qui installe `requirements.txt` et enregistre le noyau Jupyter
`Python (S3 SAT)` :

```bash
cd Lab3-sat-and-dpll
bash handout/setup.sh        # .venv + z3-solver, matplotlib, jupyter, ipykernel
source .venv/bin/activate
```

`.venv/` est ignoré par git dans tout le dépôt : l'environnement se reconstruit
depuis le script au lieu d'être versionné.

## Structure des dossiers

Chaque TP garde son propre `handout/` : ce que les enseignants ont distribué
pour ce travail reste à côté du travail. `.publishignore` les retient tous, donc
ce qu'un dossier montre est mon travail — un README qui dit ce qui est demandé
avec mes mots, et le notebook complété une fois qu'il existe.

```
Logic/
|-- Lab3-sat-and-dpll/
|   |-- handout/               <- notebook sujet, PDF d'installation, requirements.txt, setup.sh, setup.ps1
|   |-- README.md
```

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
