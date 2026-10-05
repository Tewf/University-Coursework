#!/usr/bin/env python3
"""Question 8: load the Game of Thrones family dataset as integers for CP-SAT.

got.csv has one row per character: name;father;mother;house (empty when
unknown). Every name met anywhere in the file, as a character or only as a
parent, gets an id from 0 to n-1 in order of first appearance. The relations
are kept as (child_id, parent_id) pairs, one list for mothers and one for
fathers. The file repeats some rows, so each pair is stored once.
"""

import csv
from pathlib import Path

DEFAULT_CSV = Path(__file__).with_name("got.csv")


class Family:
    """Characters numbered 0..n-1 plus the child-mother and child-father pairs."""

    def __init__(self, names, mother_pairs, father_pairs):
        self.names = names                  # names[i] is character i
        self.ids = {name: i for i, name in enumerate(names)}
        self.mother_pairs = mother_pairs    # list of (child, mother)
        self.father_pairs = father_pairs    # list of (child, father)

    @property
    def parent_pairs(self):
        """All (child, parent) pairs, mothers then fathers."""
        return self.mother_pairs + self.father_pairs

    def __len__(self):
        return len(self.names)


def load_family(csv_path=DEFAULT_CSV):
    """Read the semicolon-separated file and return a Family."""
    names = []
    ids = {}

    def id_of(name):
        if name not in ids:
            ids[name] = len(names)
            names.append(name)
        return ids[name]

    mother_pairs, father_pairs = [], []
    with open(csv_path, newline="", encoding="utf-8") as csv_file:
        for row in csv.DictReader(csv_file, delimiter=";"):
            child = id_of(row["name"])
            if row["mother"]:
                pair = (child, id_of(row["mother"]))
                if pair not in mother_pairs:
                    mother_pairs.append(pair)
            if row["father"]:
                pair = (child, id_of(row["father"]))
                if pair not in father_pairs:
                    father_pairs.append(pair)
    return Family(names, mother_pairs, father_pairs)


if __name__ == "__main__":
    family = load_family()
    print(f"{len(family)} characters")
    print(f"{len(family.mother_pairs)} child-mother pairs, {len(family.father_pairs)} child-father pairs")
    arya = family.ids["Arya Stark"]
    print(f"Arya Stark has id {arya}")
    print("First child-mother pairs:", [(family.names[c], family.names[m]) for c, m in family.mother_pairs[:3]])
