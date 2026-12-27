"""Chronométrer les deux recherches complètes sur des catalogues déjà triés."""
from statistics import median
from timeit import repeat

from tp1_recherche import recherche_lineaire, recherche_dichotomique


def comparer_durees(lineaire, dichotomique, tailles=(32, 128, 1024), passages=200):
    """Renvoie (taille, méthode, lectures, durée médiane en µs par appel)."""
    lignes = []
    for taille in tailles:
        references = list(range(0, 2 * taille, 2))
        cible = 2 * taille + 1
        for methode, chercher in (("linéaire", lineaire), ("dichotomique", dichotomique)):
            def un_appel():
                return chercher(references, cible)

            indice, trace = un_appel()
            assert indice is None
            durees = repeat(un_appel, number=passages, repeat=5)
            us = 1_000_000 * median(durees) / passages
            lignes.append((taille, methode, len(trace), us))
    return lignes


if __name__ == "__main__":
    for taille, methode, lectures, duree in comparer_durees(
            recherche_lineaire, recherche_dichotomique):
        print(f"{taille:4d} | {methode:12s} | {lectures:4d} lectures | {duree:.2f} µs/appel")
