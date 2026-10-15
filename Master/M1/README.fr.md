# M1 Intelligence Artificielle

> [Read in English](README.md)

Première année du [Master Intelligence Artificielle](https://m-ai.imag.fr/) de
l'Université Grenoble Alpes, co-porté par l'UFR IM²AG et Ensimag (Grenoble INP).
Tous les cours du M1 sont obligatoires : les dossiers ci-dessous se remplissent
donc dans l'ordre où les semestres sont enseignés.

## Semestre 7

| Cours | Sujet | Langages | Dossier |
|-------|-------|----------|---------|
| Programmation | Outillage et données en Python, C++ et CMake, interop pybind11, un solveur TSP | Python, C++ | [S7/Programming/](S7/Programming/README.fr.md) |
| Algorithmic Problem Solving | Diviser pour régner, programmation dynamique, flots et coupes, arbres couvrants, approximation ; quatre projets APP résolus sur papier, un avec un squelette C | C | [S7/AlgorithmicProblemSolving/](S7/AlgorithmicProblemSolving/README.fr.md) |
| Introduction to AI | Sept notebooks d'apprentissage automatique, de l'évaluation des modèles aux réseaux récurrents ; Datalog et programmation par contraintes | Python | [S7/IntroductionToAI/](S7/IntroductionToAI/README.fr.md) |
| Applied Probability and Statistics | Simulation, estimateurs, vecteurs gaussiens et krigeage, en R Markdown | R | [S7/AppliedProbabilityAndStatistics/](S7/AppliedProbabilityAndStatistics/README.fr.md) |
| Operations Research | Programmation linéaire et en nombres entiers, dualité, branch and bound, programmation par contraintes ; 37 exercices Caseine en OPL et pychoco | OPL, Python | [S7/OperationsResearch/](S7/OperationsResearch/README.fr.md) |
| Data Acquisition, Processing and Mining for AI | Récupérer des données depuis une API vivante, les nettoyer, les explorer, et en tirer un résultat interprétable ; TP hebdomadaires et un projet en binôme noté sur 20 | Python | [S7/DataAcquisitionProcessingAndMiningForAI/](S7/DataAcquisitionProcessingAndMiningForAI/README.fr.md) |
| Logic for Artificial Intelligence | Le fragment de Horn et les chaînages, DPLL et CDCL, la recherche locale et la frontière de complexité autour de SAT ; un solveur DPLL confronté à Z3 | Python | [S7/Logic/](S7/Logic/README.fr.md) |

## Semestre 8

Pas encore commencé.

## Projets faits en binôme

Le solveur TSP et le projet de fouille de données sont faits en binôme, chacun
dans un dépôt qui lui est propre et que son dossier ici rejoint comme sous-
arbre git ; le README de chaque dossier nomme ses auteurs.

## Environnements

Deux environnements conda font tourner tout le Python du M1, déclarés et
verrouillés une seule fois dans [environment/](environment/README.md) : `m1ai`
pour tous les cours sauf un, et `operations_research`, tenu à part parce que deux
de ses bibliothèques de solveurs entrent en conflit avec une de celles d'Intro to
AI. `environment/install-environments.sh` construit les deux à partir des
verrous, à l'identique sur le portable et sur les machines de l'Ensimag. `m1ai`
garde les versions fixées par l'équipe de Data Acquisition et répond au nom de
leur noyau, `datacq`. Le côté C++ prend Boost et Google Test dans `apt` ; voir
[S7/Programming/README.fr.md](S7/Programming/README.fr.md). Algorithmic Problem
Solving n'a besoin en plus que de `gcc` et `make`. Un rendu écrit en `.qmd` (le portage du
Lab 3 de 2025 est le dernier) devient son notebook avec
[render_handin.py](render_handin.py), qui retire aussi le chemin du noyau de
cette machine.

