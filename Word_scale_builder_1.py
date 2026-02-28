#!/usr/bin/env python
# -*- coding: utf-8 -*-

from config import *
from time import perf_counter

def get_hamming_distance(word1, word2):
    """ Retourne la distance de Hamming entre 'word1' et 'word2' ou -1 si son calcul n'est pas possible.
    La distance de Hamming entre deux chaines de même longueur correspond au nombre de positions auxquelles sont
    associés des caractères différents. """
    if len(word1) != len(word2):
        return -1
    c = 0
    for i in range(len(word1)):
        if word1[i] != word2[i]:
            c += 1
    return c

def get_words_from_dictionary(file_path, length=None):
    """ Retourne la liste des mots du fichier de nom 'file_name' si 'length' vaut 'None'.
        Sinon retourne la liste des mots de longueur 'length'."""
    with open(file_path, 'r', encoding='utf-8') as f:
        liste = f.read().splitlines()
        new = []
        if length == None:
            return liste
        for mot in liste:
            if len(mot) == length:
                new.append(mot)
        return new
                
def get_words_hamming(word, words, hamming_distance):
    """ Retourne une sous-liste de la liste de mots 'words' qui sont à une distance de Hamming
        'hamming_distance' du mot 'word'."""
    liste = []
    for mot in words:
        d = get_hamming_distance(mot, word)
        if d == hamming_distance:
            liste.append(mot)
    return liste

def is_scale(scale):
    taille = len(scale[0])
    for mot in scale:
        if len(mot) != taille:
            return False
    for mot1,mot2 in zip(scale, scale[1:]):
        d = get_hamming_distance(mot1,mot2)
        if d != 1:
            return False
    return True
    
def is_perfect_scale(scale):
    """Retourne 'True' si l'échelle de mots 'scale' est parfaite. 'False' sinon. Une échelle de mots est dite parfaite
    si le nombre d'étape pour passer du mot de départ au mot cible est égal à leur distance de hamming."""
    return get_hamming_distance(scale[0], scale[-1]) == len(scale) - 1


def get_removed_words(words_to_remove, all_words):
    """ Retourne une sous-liste des mots de 'all_words' en retirant ceux de 'words_to_remove'"""
    liste_finale = []
    for mot in all_words:
        if mot not in words_to_remove:
            liste_finale.append(mot)
    return liste_finale


def get_next_scales(scale, words):
    """ retourne la liste des échelles de mots possibles constituées par l'échelle de mot 'scale' et un mot de
    la liste 'words'"""
    liste_finale = []
    for mot in words:
        d = get_hamming_distance(scale[-1], mot)
        if d == 1 and mot not in scale:
            liste_finale.append(scale + [mot])
    return liste_finale


def get_scale(file_path, word1, word2):
    """ Retourne une échelle de mots entre 'word1' et 'word2' avec les mots du dictionnaire 'file_path'"""
    words = get_words_from_dictionary(file_path, len(word1))
    if len(word1) != len(word2):
        return None
    if word1 == word2:
        return [word1]
    scales = [[word1]]
    while scales:
        current_scale = scales.pop(0)
        next_scales = get_next_scales(current_scale, words)
        for scale in next_scales:
            if scale[-1] == word2:
                return scale
            scales.append(scale)
    return None


if __name__ == "__main__":
    DICT_NAME = PATH_DICTIONARIES + 'fr_long_dict_cleaned.txt'
    WORD6 = get_words_from_dictionary(DICT_NAME, 6)
    assert WORD6[:9] == ['A-T-IL', 'ABAQUE', 'ABATEE', 'ABATTE', 'ABATTU', 'ABBAYE', 'ABCEDE', 'ABERRE', 'ABETIE']
    assert get_words_hamming("ORANGE", WORD6, 0) == ['ORANGE']
    assert get_words_hamming("ORANGE", WORD6, 1) == ['FRANGE', 'GRANGE', 'ORANGS', 'ORANTE',
                                                     'ORONGE']
    assert get_words_hamming("ORANGE", WORD6, 2) == ['BRANDE', 'BRANLE', 'BRANTE', 'CHANGE',
                                                     'CRANTE', 'GRANDE', 'GRINGE', 'ORACLE', 'ORANTS', 'TRANSE',
                                                     'URANIE']
    assert  is_perfect_scale(['SUD', 'SUT', 'EUT', 'EST'])
    assert is_perfect_scale(['HOMME', 'COMME', 'COMTE', 'CONTE'])
    assert not is_perfect_scale(['HOMME', 'COMME', 'COMTE', 'CONTE', 'CONGE'])
    NEW_WORD6 = get_removed_words(['A-T-IL', 'ABATTU'], WORD6)
    assert WORD6[:9] == ['A-T-IL', 'ABAQUE', 'ABATEE', 'ABATTE', 'ABATTU', 'ABBAYE', 'ABCEDE', 'ABERRE', 'ABETIE']
    assert NEW_WORD6[:9] == ['ABAQUE', 'ABATEE', 'ABATTE', 'ABBAYE', 'ABCEDE', 'ABERRE', 'ABETIE', 'ABETIR', 'ABETIS']

    assert get_next_scales(['CHANGE', 'CHANTE'], WORD6) == [
        ['CHANGE', 'CHANTE', 'CHANCE'],
        ['CHANGE', 'CHANTE', 'CHANTA'],
        ['CHANGE', 'CHANTE', 'CHANTS'],
        ['CHANGE', 'CHANTE', 'CHARTE'],
        ['CHANGE', 'CHANTE', 'CHASTE'],
        ['CHANGE', 'CHANTE', 'CHATTE'],
        ['CHANGE', 'CHANTE', 'CRANTE']]

    t1 = perf_counter()
    assert get_scale(DICT_NAME, 'SUD', 'EST') == ['SUD', 'SUT', 'EUT', 'EST']
    t2 = perf_counter()
    print(t2 - t1)
    # Ne tester les assertions suivantes en commentaires uniquement sur un ordinateur puissant
    # assert get_scale(DICT_NAME, 'HOMME', 'SINGE') ==  ['HOMME', 'COMME', 'COMTE', 'CONTE', 'CONGE',
    #                                                    'SONGE', 'SINGE']
    # t3 = perf_counter()
    # print(t3 - t2)
    # assert get_scale(DICT_NAME, 'EXOS', 'MATH') == ['EXOS', 'EROS', 'GROS', 'GRIS', 'GAIS', 'MAIS',
    #                                                 'MATS', 'MATH']
    # t4 = perf_counter()
    # print(t4 - t3)
    # assert get_scale(DICT_NAME, 'TOUT', 'RIEN') == ['TOUT', 'BOUT','BRUT', 'BRUN', 'BREN', 'BIEN', 'RIEN']
    # t5 = perf_counter()
    # print(t5 - t4)
    print("All tests OK")
