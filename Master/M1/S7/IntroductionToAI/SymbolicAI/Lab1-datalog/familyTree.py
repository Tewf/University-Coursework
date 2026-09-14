#!/usr/bin/env python3

import csv
from pyDatalog import pyDatalog 

class Character(pyDatalog.Mixin):
    def __init__(self, name, mother, father, house): 
        super(Character, self).__init__()
        self.name = name
        self.mother = mother
        self.father = father
        self.house = house

    def __repr__(self): # specifies how to display an Employee
        return self.name + ('' if self.house is None else f' ({self.house})')

def verify_characters(char_list):
    for char in char_list:
        if not isinstance(char, Character):
            print(f"{char} has type {type(char)}")
        else:
            if (char.mother is not None and not isinstance(char.mother, Character)):
                print(f"{char.name}'s mother has type {type(char.mother)}")
            if (char.father is not None and not isinstance(char.father, Character)):
                print(f"{char.name}'s father has type {type(char.father)}")

pyDatalog.create_terms('X, Y, Z, T, ancestor, dead, descendents, count_ancestors')

with open('got.csv', newline='') as csvfile:
    characters = {}
    csvreader = csv.DictReader(csvfile, delimiter=';')
    for row in csvreader:
        characters[row['name']] = Character(row['name'],
                                            None if row['mother'] == '' else row['mother'],
                                            None if row['father'] == '' else row['father'],
                                            None if row['house'] == '' else row['house'])                                           

characters_to_add = []
        
for character in characters.values():
    if character.mother is not None:
        if character.mother not in characters:
            characters_to_add.append(Character(character.mother, None, None, None))
            character.mother = characters_to_add[-1]
        else:
            character.mother = characters[character.mother]
    if character.father is not None:
        if character.father not in characters:
            characters_to_add.append(Character(character.father, None, None, None))
            character.father = characters_to_add[-1]
        else:
            character.father = characters[character.father]

for new_character in characters_to_add:
    characters[new_character.name] = new_character

verify_characters(characters.values())


