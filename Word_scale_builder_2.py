#!/usr/bin/env python
# -*- coding: utf-8 -*-

from Word_scale_builder_1 import *


def get_words_graph_from_dictionary(file_path, length):
    """ Retourne un graphe de mots bidirectionnel : dictionnaire Python dont les items sont chaque mot de 'dictionary'
    de longueur 'length' associé à la liste des mots qui sont à une distance de Hamming de 1."""
    words_l = get_words_from_dictionary(file_path, length)
    dico = {}
    for word in words_l:
        liste = get_words_hamming(word, words_l, 1)
        dico[word] = liste
    return dico

def get_length_words(words_graph):
    """ retourne la longueur des mots du graphe de mots 'words_graph'."""
    return len(list(words_graph.keys())[0])


def words_graph_to_file(path, words_graph):
    """ Sauve le graphe de mots 'words_graph' dans un fichier créé dans le dossier 'path' sous le nom 'n.wg' avec n la
    longueur des mots du graphe. Chaque ligne du fichier sera composée d'une liste de mots représentant une entrée de
     'words_graph' et la liste des mots à une distance de Hamming de 1."""
    n = get_length_words(words_graph)
    nom = str(f'{n}.wg')
    with open(path + nom,'w', encoding='utf-8') as f:
        for word  in words_graph:
            liste = words_graph[word]
            if liste:
                ligne = word + " "
                for elt in liste[:-1]:
                    ligne += elt + " "
                ligne += liste[-1] + '\n'
                f.write(ligne)
            else:
                f.write(word + '\n')
        
def get_words_graph_from_file(path, length):
    """ Reconstruit le graphe de mots de longueur 'length' à partir du fichier 'n.wg' sauvé dans le dossier 'path'."""
    dico = {}
    file_name = path + f'{length}.wg'
    with open(file_name, 'r', encoding='utf-8') as file:
        for line in file:
            infos = line.split()
            mot = infos[0]
            infos.remove(mot)
            dico[mot] = infos
    return dico

def insert_word(new_word, words_graph):
    """ Insère le nouveau mot 'new_word' dans le graphe de mots 'words_graph' s'il n'y est pas déjà. Une 'Exception'
    sera levée si le nouveau mot n'a pas la longueur adéquate. Attention à bien représenter toutes les nouvelles
    connexions (graphe bidirectionnel)"""
    if len(new_word) != get_length_words(words_graph):
        return "Exception : le mot n'a pas la taille adéquate"
    liste1 = []
    for mot in words_graph:
        liste1.append(mot)
        for elt in words_graph[mot]:
            liste1.append(elt)
        if get_hamming_distance(mot, new_word) == 1:
            words_graph[mot].append(new_word)
    liste2 = get_words_hamming(new_word, liste1, 1)
    words_graph[new_word] = sorted(list(set(liste2)))
    return words_graph


def get_shortest_scale(words_graph, starting_word, target_word):
    """ Retourner la liste des mots du plus court chemin dans le graphe 'words_graph' entre les mots 'starting_word' et
    'target_word'. Ces deux mots peuvent ne pas être dans le dictionnaire et doivent donc être insérer dans le graphe
    (avant la recherche d'une solution en parcourant le graphe en largeur d'abord). Il s'agit de maintenir pendant le
    parcours (1) un dictionnaire Python des éléments visités associés à leur prédécesseur et initialisé à
    {starting_word: None} ; (2) une liste des éléments qu'il reste à explorer initialisé à [starting_word].
    Tant qu'il reste des mots à explorer dans (2) :
    - si (2) est vide, il n'y a pas de solutions. None est retourné.
    - si le premier mot de (2) est 'target_word' la solution est trouvée
    - dans les autres cas, le premier mot est retiré et tous ses voisins non visités sont ajoutés en (1) avec
    ce mot comme prédécesseur et également en fin de (2) comme nouvelles solutions à explorer.
    Dès que 'target_word' est atteint, il suffit d'utiliser le dictionnaire (1) pour retrouver la solution en remontant
    de prédécesseur en prédécesseur jusqu'à None."""
    if starting_word not in words_graph:
        insert_word(starting_word, words_graph)
    if target_word not in words_graph:
        insert_word(target_word, words_graph)
    visited = {starting_word: None}
    unexplored = [starting_word]
    index = 0
    while index < len(unexplored):
        current_word = unexplored[index]
        index += 1

        # Si le mot actuel est la cible, on reconstruit et on retourne le chemin
        if current_word == target_word:
            path = []
            step = target_word
            while step is not None:
                path = [step] + path
                step = visited[step]
            return path

        # Exploration des voisins
        for voisin in words_graph[current_word]:
            if voisin not in visited:
                visited[voisin] = current_word
                unexplored.append(voisin)

    return None
    
if __name__ == "__main__":
    DICT_NAME = PATH_DICTIONARIES + 'fr_long_dict_cleaned.txt'
    # Les 4 lignes de code suivantes sont à commenter dès que la question 3 est résolue car la construction de
    # WORDS5_GRAPH peut être un peu longue
    WORDS5_GRAPH = get_words_graph_from_dictionary(DICT_NAME, 5)
    assert WORDS5_GRAPH['HOMME'] == ['COMME', 'GOMME', 'HOMIE', 'NOMME', 'POMME', 'SOMME', 'TOMME']
    assert get_length_words(WORDS5_GRAPH) == 5
    words_graph_to_file(PATH_OUT + 'WG/', WORDS5_GRAPH)

    with open(PATH_OUT + 'WG/5.wg', 'r', encoding='utf-8') as f_in:
        assert f_in.readlines()[:3] == ['ABACA AGACA\n', 'ABATS EBATS\n', 'ABBES ABCES ABLES AUBES\n']

    # Les deux lignes de code suivantes doivent toujours être commentées dans le TP car le processus est long.
    # Pour faire l'opération manuellement, une fois la question 3 résolue, il faut décompresser l'archive de ecampus
    # contenant les 25 fichiers de graphes 'n.wg' dans le répertoire '/OUT/WG' de votre arborescence
    # for i in range(1, 26):
    #     words_graph_to_file(PATH_OUT, get_words_graph_from_dictionary(PATH_DICT, i))

    WORDS_GRAPHS = {}
    for i in range(1, 26):
        WORDS_GRAPHS[i] = get_words_graph_from_file(PATH_OUT + 'WG/', i)
    assert WORDS_GRAPHS[5]['HOMME'] == ['COMME', 'GOMME', 'HOMIE', 'NOMME', 'POMME', 'SOMME', 'TOMME']
    assert WORDS_GRAPHS[3]['IRA'] == ['ARA', 'IRE']
    assert WORDS_GRAPHS[3]['OSA'] == ['OSE', 'OST', 'OTA', 'USA']
    assert WORDS_GRAPHS[3]['USA'] == ['OSA', 'USE', 'UVA']
    try:
        WORDS_GRAPHS[3]['ISA']
    except KeyError as e:
        assert e.args == ('ISA',)
    insert_word('ISA', WORDS_GRAPHS[3])
    assert WORDS_GRAPHS[3]['ISA'] == ['IRA', 'OSA', 'USA']
    assert WORDS_GRAPHS[3]['IRA'] == ['ARA', 'IRE', 'ISA']
    assert WORDS_GRAPHS[3]['OSA'] == ['OSE', 'OST', 'OTA', 'USA', 'ISA']
    assert WORDS_GRAPHS[3]['USA'] == ['OSA', 'USE', 'UVA', 'ISA']

    t1 = perf_counter()
    assert get_shortest_scale(WORDS_GRAPHS[5], 'HOMME', 'SINGE') == ['HOMME', 'COMME', 'COMTE',
                                                                     'CONTE', 'CONGE', 'SONGE', 'SINGE']
    t2 = perf_counter()
    print(t2 - t1)
    assert get_shortest_scale(WORDS_GRAPHS[4], 'TOUT', 'RIEN') == ['TOUT', 'BOUT', 'BRUT',
                                                                   'BRUN', 'BREN', 'BIEN', 'RIEN']
    t3 = perf_counter()
    print(t3 - t2)
    assert get_shortest_scale(WORDS_GRAPHS[4], 'RASE', 'PRES') == ['RASE', 'RAIE', 'PAIE',
                                                                   'PAIS', 'PRIS', 'PRES']
    t4 = perf_counter()
    print(t4 - t3)
    assert get_shortest_scale(WORDS_GRAPHS[4], 'MATH', 'PURE') == ['MATH', 'MATE', 'MARE',
                                                                   'MURE', 'PURE']
    t5 = perf_counter()
    print(t5 - t4)
    assert get_shortest_scale(WORDS_GRAPHS[3], 'SUD', 'EST') == ['SUD', 'SUT', 'EUT', 'EST']
    t6 = perf_counter()
    print(t6 - t5)
    assert get_shortest_scale(WORDS_GRAPHS[3], 'ISA', 'FAB') == ['ISA', 'OSA', 'OST', 'OIT',
                                                                 'FIT', 'FAT', 'FAB']
    t7 = perf_counter()
    print(t7 - t6)
    assert get_shortest_scale(WORDS_GRAPHS[5], 'AVANT', 'APRES') == ['AVANT', 'AVENT', 'AIENT',
                                                                     'LIENT', 'LIENS', 'LIEES', 'LIRES', 'AIRES',
                                                                     'APRES']
    t8 = perf_counter()
    print(t8 - t7)
    print("All tests OK")
