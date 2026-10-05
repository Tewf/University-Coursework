#!/usr/bin/env python3
"""Questions 6-11: family queries over the Game of Thrones characters.

Questions 6 and 7 (the Character class and the CSV loader) are answered by the
staff's familyTree.py, imported here unchanged: it builds one Character per row
and turns every mother and father name into a Character instance (creating one
for a parent who has no row of their own) or None.
familyTree.py opens got.csv by a relative path, so run from this folder:
    python got_queries.py
"""
from pyDatalog import pyDatalog

from familyTree import Character, characters

pyDatalog.create_terms('parent, grandParent, sibling, cousin, ancestor')
pyDatalog.create_terms('X, Y, Z, A, B, H')

# Question 8. Y is a parent of X when Y is X's mother...
# (the loader stores None for an unknown parent; without the None test every
# character with an unknown mother would share the parent None)
parent(X, Y) <= (Character.mother[X] == Y) & (Y != None)
# ...or when Y is X's father.
parent(X, Y) <= (Character.father[X] == Y) & (Y != None)
# Z is a grandparent of X when Z is a parent of one of X's parents.
grandParent(X, Z) <= parent(X, Y) & parent(Y, Z)

# Question 9. X and Y are siblings when they share at least one parent and are
# not the same person (so half-siblings count).
sibling(X, Y) <= parent(X, Z) & parent(Y, Z) & (X != Y)
# X and Y are cousins when a parent of X and a parent of Y are siblings.
cousin(X, Y) <= parent(X, A) & parent(Y, B) & sibling(A, B)

# Question 10. Y is an ancestor of X when Y is a parent of X...
ancestor(X, Y) <= parent(X, Y)
# ...or a parent of one of X's ancestors.
ancestor(X, Y) <= parent(X, Z) & ancestor(Z, Y)


def show(title, answer):
    """Print a query's answer under a title, sorted by name, one per line."""
    rows = sorted(str(row[0]) for row in answer)
    print(f'{title} ({len(rows)}):')
    for row in rows:
        print('   ', row)


if __name__ == '__main__':
    arya = characters['Arya Stark']
    jon = characters['Jon Snow']

    # Questions 6-7: what the loader built.
    print(f'Character instances loaded: {len(characters)}')
    mothers = sum(1 for c in characters.values() if isinstance(c.mother, Character))
    fathers = sum(1 for c in characters.values() if isinstance(c.father, Character))
    print(f'with a known mother: {mothers}, with a known father: {fathers}\n')

    # Question 8
    show('Arya Stark, parents', parent(arya, Y))
    show('Arya Stark, grandparents', grandParent(arya, Z))
    # Question 9
    show('Arya Stark, siblings', sibling(arya, Y))
    show('Arya Stark, cousins', cousin(arya, Y))
    # Question 10
    show("Jon Snow, parents", parent(jon, Y))
    show('Jon Snow, ancestors', ancestor(jon, Y))
    # An ancestor with no house recorded is listed apart: it is unknown,
    # not shown to be outside Jon's house.
    show('Jon Snow, ancestors of another known house',
         ancestor(jon, Y) & (Character.house[Y] == H) & (H != None) & (H != jon.house))
    show('Jon Snow, ancestors with no house recorded',
         ancestor(jon, Y) & (Character.house[Y] == None))

    # Question 11: pairs that are both siblings and cousins, each pair once.
    pairs = sorted({tuple(sorted((str(x), str(y))))
                    for x, y in (sibling(X, Y) & cousin(X, Y))})
    print(f'\nPairs both siblings and cousins ({len(pairs)}):')
    for x, y in pairs:
        print('   ', x, '&', y)
