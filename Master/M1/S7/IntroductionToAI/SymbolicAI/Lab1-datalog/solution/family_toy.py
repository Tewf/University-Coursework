#!/usr/bin/env python3
"""Question 2: a small invented family, with parent and grandParent rules.

Run from this folder:  python family_toy.py
Prints each predicate's answers as pyDatalog tables.
"""
from pyDatalog import pyDatalog

pyDatalog.create_terms('mother, father, parent, grandParent, X, Y, Z')

# Facts: mother(child, mother) and father(child, father), four generations (lina, ines, her parents, theirs).
+mother('ines', 'sara')
+father('ines', 'karim')
+mother('adam', 'sara')
+father('adam', 'karim')
+mother('sara', 'leila')
+father('sara', 'omar')
+mother('karim', 'nadia')
+father('karim', 'youssef')
+mother('lina', 'ines')
+father('lina', 'paul')

# Y is a parent of X when Y is X's mother...
parent(X, Y) <= mother(X, Y)
# ...or when Y is X's father.
parent(X, Y) <= father(X, Y)
# Z is a grandparent of X when Z is a parent of a parent Y of X.
grandParent(X, Z) <= parent(X, Y) & parent(Y, Z)


if __name__ == '__main__':
    print("parent('ines', Y):")
    print(parent('ines', Y))
    print("\ngrandParent('ines', Z):")
    print(grandParent('ines', Z))
    print("\ngrandParent('lina', Z):")
    print(grandParent('lina', Z))
    print("\ngrandchildren of sara, grandParent(X, 'sara'):")
    print(grandParent(X, 'sara'))
