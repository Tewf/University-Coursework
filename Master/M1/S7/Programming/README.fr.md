# Programmation

> [Read in English](README.md) · [Ouvrir sur le site ↗](https://tewf.github.io/University-Coursework/Master/M1/S7/Programming/)

**Cours :** Programmation, M1 Intelligence Artificielle, semestre 7, Université Grenoble Alpes
**Enseignant :** E. Foussard, avec J. Perier-Camby sur le TP3 Python

Douze TP répartis sur deux langages et un projet. Python pour l'outillage et les
données, C++ pour la mécanique en dessous, puis un pont entre les deux.

## Ce qu'on y apprend

- Construire et reproduire des environnements Python avec venv, pip, uv et conda
- Traiter les images comme des tableaux Numpy : padding, convolution, floutage, détection de contours
- Écrire des outils en ligne de commande qui parcourent le disque et hachent ce qu'ils trouvent
- Compiler du C++ avec CMake sous `-Wall -Wextra -Wpedantic -Werror`, et le tester avec Google Test
- Gérer la mémoire en C++ : destructeurs, sémantique de copie, et pointeurs intelligents
- Implémenter le contrat d'itérateur de la STL à la main, puis le rendre générique avec les templates
- Partager un état entre threads : mutex, variables de condition et atomiques
- Exposer du C++ à Python avec pybind11

## Les TP

### Python

| TP | Sujet | Dossier |
|----|-------|---------|
| TP1 | Environnements virtuels, pip, uv, notebooks | [Python/TP1-environments/](Python/TP1-environments/README.md) |
| TP2 | Images en tableaux Numpy, convolution, détection de contours | [Python/TP2-image-processing/](Python/TP2-image-processing/README.md) |
| TP3 | Un outil en ligne de commande qui repère les doublons | [Python/TP3-cli-tool/](Python/TP3-cli-tool/README.md) |
| TP4 | Le module `logging`, puis son propre logger | [Python/TP4-logger/](Python/TP4-logger/README.md) |

### C++

| TP | Sujet | Dossier |
|----|-------|---------|
| TP1 | Premiers programmes, CMake, Boost, Google Test | [C++/TP1-first-programs/](C++/TP1-first-programs/README.md) |
| TP2 | C++ sans objets : un vecteur 2D en fonctions libres | [C++/TP2-without-objects/](C++/TP2-without-objects/README.md) |
| TP3 | Le même vecteur, cette fois en classe | [C++/TP3-custom-vectors/](C++/TP3-custom-vectors/README.md) |
| TP4 | Programmation orientée objet et graphes | [C++/TP4-oop-graphs/](C++/TP4-oop-graphs/README.md) |
| TP5 | Sous-ensembles, itérateurs | [C++/TP5-subsets/](C++/TP5-subsets/README.md) |
| TP6 | Templates | [C++/TP6-templates/](C++/TP6-templates/README.md) |
| TP7 | Programmation concurrente | [C++/TP7-concurrency/](C++/TP7-concurrency/README.md) |
| TP8 | Interopérabilité : lier C++ et Python avec pybind11 | [C++/TP8-interoperability/](C++/TP8-interoperability/README.md) |

### Projet

[Project-TSPSolver/](Project-TSPSolver/README.md) résout le problème du voyageur
de commerce, exactement avec Held-Karp puis approximativement, et mesure l'un
contre l'autre.

## Prérequis

Python et un langage compilé. Le côté C++ ne suppose pas de C++ antérieur, mais
il suppose des pointeurs déjà croisés : `C++/reference/` contient la note du
cours sur les pointeurs et les références.

## Installation

Le côté Python tourne dans `m1ai`, l'environnement du M1, déclaré dans
[`Master/M1/environment/`](../../environment/README.md), qui le construit à partir de
verrous, à l'identique sur chaque machine :

```bash
../../environment/install-environments.sh m1ai   # une fois par machine
conda activate m1ai
```

Cet environnement s'enregistre aussi comme noyau Jupyter
*Python (m1ai)*, ce que demande la question 7 du TP1.

Le côté C++ prend ses bibliothèques dans `apt`, pour que le `find_package()` de
CMake les trouve dans `/usr` comme n'importe quelle bibliothèque système :

```bash
sudo apt install libboost-all-dev libgtest-dev
```

Le `solution/` de chaque TP C++ part du même modèle, `C++/template/` (`cpp`,
ou `cpp-python` pour le TP8, dont pybind11 vient de l'environnement conda) :
la bibliothèque dans `src/`, les en-têtes dans `include/`, un programme par
fichier dans `apps/`, les tests dans `tests/`, et les fichiers fournis par le
sujet, s'il y en a, déplacés dans ces dossiers, `solution/from-provided-files.md`
disant lequel est allé où.

```bash
cd solution
cmake --preset debug && cmake --build --preset debug   # release, asan : mêmes mots
ctest --preset debug
./build/debug/main                                     # un programme par fichier dans apps/
```

**Une solution neuve doit échouer à sa première compilation.** Le modèle
compile avec `-Wall -Wextra -Wpedantic -Werror`, et les sources fournies sont des
souches qui font `throw std::runtime_error("Not implemented yet")` : chaque
paramètre inutilisé est donc une erreur tant que la fonction n'est pas écrite.
C'est l'exercice, pas une installation cassée.

## Structure du dossier

Chaque TP a le sujet dans `handout/`, le travail dans `solution/`, et le livre
expliqué dans `solution-explained/`, qui montre et exécute le code de
`solution/` question par question. Ce qui accompagnait le sujet varie, et le
README de chaque TP dit où c'est allé : les TP1, TP2 et TP8 de C++ gardent
l'archive à côté de son déballage intact dans `provided-files/`, et leur
`solution/from-provided-files.md` dit où chaque fichier a été copié ; les TP1 et
TP2 de Python gardent l'archive (`provided-files.zip`, `sample_images.zip`) à
côté du README, déballée dans `solution/` ; les autres TP n'avaient que le sujet.
Un `solution/` C++ est un projet CMake sur le modèle ; un `solution/` Python, des
modules et leurs tests.

```
Programming/
|-- Python/
|   |-- TP1-environments/
|   |   |-- handout/         <- le sujet en PDF, à côté de son extraction .txt
|   |   |-- README.md        <- ce qu'il demande, ce qu'il fournit, comment le lancer
|   |   |-- provided-files.zip   <- le meteo.py du sujet, tel que téléchargé
|   |   |-- solution/        <- le travail : venv-and-pip/ (meteo.py complété), WeatherMapApp/
|   |   |-- solution-explained/  <- le livre Quarto qui le parcourt
|   |-- TP2-image-processing/ ... TP4-logger/
|-- C++/
|   |-- cmake-template/      <- le squelette CMake du cours tel que fourni, à côté de son zip
|   |-- template/            <- les deux modèles dont part chaque solution C++
|   |-- notebook-helpers.hpp <- ce dont chaque livre C++ a besoin du noyau xeus-cpp
|   |-- reference/           <- la note du cours sur les pointeurs et références
|   |-- TP1-first-programs/
|   |   |-- handout/         <- le sujet
|   |   |-- provided-files/  <- le code fourni, intact, à côté de son zip
|   |   |-- solution/        <- le travail, sur le modèle
|   |   |-- solution-explained/  <- le livre Quarto qui le parcourt
|   |-- TP2-without-objects/ ... TP8-interoperability/
|-- Project-TSPSolver/       <- le projet, et les instances TSPLIB
```

`handout/` est retenu partout par `.publishignore` : les sujets ne sont pas à moi pour être republiés.

## Outils et bibliothèques

| Outil | Utilisé dans | Pour |
|-------|--------------|------|
| conda | tous les TP Python | l'unique environnement déclaré |
| venv, pip, uv | TP1 Python | le sujet même du TP |
| Numpy, Pillow | TP2, TP3 Python | les images comme tableaux |
| click, tqdm | TP3 Python | l'outil en ligne de commande |
| CMake | tous les TP C++ | compilation, tests, et les options d'avertissement |
| Boost, Google Test | C++ TP1 et suivants | utilitaires et tests unitaires |
| pybind11 | C++ TP8 | exposer le C++ à Python |

## Comment le code est écrit ici

Propre, réutilisable, et commenté de façon à survivre à un copier-coller dans un
autre projet. Au-delà, une règle gouverne : **facile à lire, et efficace en
effort.** Le code se lit du premier coup, l'effort s'arrête là où le polissage
rapporte moins qu'il ne coûte, et tout choix non évident porte sa référence *et*
la piste qui l'a trouvée, pour pouvoir être revérifié plutôt que cru sur parole.

Les explications des concepts eux-mêmes vivent dans un coffre Obsidian séparé,
pas ici : un commentaire qui se met à enseigner la théorie appartient à la note.

## Supports

Les sujets de TP, et le code fourni avec eux, **ne sont pas redistribués ici** :
voir [NOTICE](../../../../NOTICE). Ils restent à côté du travail, côté privé,
avec une extraction `.txt` qui les rend cherchables, et le `.publishignore` tient les
deux hors de cette copie. Ce qui est versionné est mon travail.
