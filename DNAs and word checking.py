#!/usr/bin/env python
# -*- coding: utf-8 -*-

def are_chars(chars, string):
    """ Retourne 'True' si tous les caractères 'chars' appartiennent la chaine 'string'.
    False sinon."""
    for car in chars:
        if car not in string:
            return False
    return True

# Les 3 fonctions suivantes simulent un brin d'ADN sous la forme d'une chaîne de caractères combinant les lettres
# A, T, G et C pour représenter les bases susceptibles de le composer. L'Adénine (A) est la base complémentaire de la
# Thymine (T) et la Guanine (G) est la complémentaire de la Cytozine (C). Les bases ont également une masse molaire :
# - A pèse 135 g/mol
# - T pèse 126 g/mol
# - G pèse 151 g/mol
# - C pèse 111 g/mol

def is_dna(dna):
    """ Retourne 'True' si le brin 'dna' contient uniquement des bases A, T, G ou C (et au moins une).
    'False' sinon. Il faudra utiliser la fonction 'are_chars'."""
    if dna == '':
        return False
    return are_chars(dna, 'ATGCatgc')


def get_molar_mass(dna):
    """ Retourne 0 si dna n'est pas un brin. Sinon, retourne la masse molaire du brin 'dna'.
    Il faudra utiliser la fonction 'is_dna'."""
    if not is_dna(dna):
        return 0
    molar_mass = 0
    d = {'A': 135,'T': 126,'G': 151, 'C': 111}
    for car in dna:
        molar_mass += d[car.upper()]
    return molar_mass


def get_complementary(dna):
    """ Si 'dna' est un brin, retourne son complémentaire. Sinon retourne 'None'."""
    if not is_dna(dna):
        return None
    comp = ''
    d = {'A': 'T','T': 'A','G': 'C', 'C': 'G'}
    for car in dna:
        comp += (d[car.upper()]).upper()
    return comp


# Les 4 fonctions suivantes permettent de jouer avec des mots
def get_first_deleted(char, string):
    """ Retourne la chaine 'string' amputée de la première occurrence du caractère 'char'"""
    for car in string:
        if car == char:
            pos = string.index(car)
            return string[:pos] + string[pos+1:]


def is_scrabble(word, letters):
    """ Retourne True si le mot 'word' peut être construit comme au jeu du Scrabble à partir des lettres de la chaîne
    'letters' (les lettres répétées dans 'word' seront dont  également répétées au moins le même nombre de fois dans
    'letters'). False sinon. Il faudra obligatoirement utiliser 'get_first_deleted'."""
    for char in word:
        if char not in letters:
            return False
        letters = get_first_deleted(char, letters)
    return True

def is_anagram(word1, word2):
    """ Retourne 'True' si 'word1' et 'word2' sont deux anagrammes.
    'False' sinon. Il faudra obligatoirement utiliser 'is_scrabble'."""
    return is_scrabble(word1, word2) ==  is_scrabble(word2, word1)

if __name__ == "__main__":
    DNA_TEST = 'GTATTCTCA'
    NOT_DNA_TEST = 'GTAITCTCA'
    WORDS1_TEST = "test"
    WORDS2_TEST = "tester"
    WORDS3_TEST = "est"
    SCRABBLE_TEST = "aeeigmnrrrstuwz"
    WORDS4_TEST = "marguerites"
    WORDS5_TEST = "rose"
    WORDS6_TEST = "gewurztraminers"

    assert are_chars(WORDS1_TEST, WORDS3_TEST)
    assert not are_chars(WORDS2_TEST, WORDS3_TEST)
    assert not is_dna('')
    assert is_dna(DNA_TEST)
    assert is_dna(DNA_TEST.lower())
    assert not is_dna(NOT_DNA_TEST)
    assert get_molar_mass('') == 0
    assert get_molar_mass(DNA_TEST) == 1147
    assert get_molar_mass(NOT_DNA_TEST) == 0
    assert get_complementary('') == None
    assert get_complementary(DNA_TEST) == 'CATAAGAGT'
    assert get_complementary(NOT_DNA_TEST) == None
    assert get_first_deleted('r', SCRABBLE_TEST) == 'aeeigmnrrstuwz'
    assert is_scrabble(WORDS4_TEST, WORDS6_TEST)
    assert not is_scrabble(WORDS5_TEST, WORDS6_TEST)
    assert is_anagram(WORDS6_TEST, SCRABBLE_TEST)
    assert not is_anagram(WORDS4_TEST, SCRABBLE_TEST)
    print("All tests OK")
