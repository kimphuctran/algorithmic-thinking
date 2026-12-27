"""Rechercher une référence. Exécuter avec Python 3."""
import csv
from pathlib import Path


def recherche_lineaire(references, cible):
    """Renvoie l'indice ou None, puis la liste des références consultées."""
    trace = []
    for indice, reference in enumerate(references):
        trace.append(reference)
        if reference == cible:
            return indice, trace
    return None, trace


def recherche_dichotomique(references, cible):
    """La liste fournie est déjà triée par ordre croissant."""
    gauche, droite = 0, len(references) - 1
    trace = []
    while gauche <= droite:
        milieu = (gauche + droite) // 2
        reference = references[milieu]
        trace.append(reference)
        if reference == cible:
            return milieu, trace
        if reference < cible:
            gauche = milieu + 1
        else:
            droite = milieu - 1
    return None, trace


def lire_catalogue(chemin):
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lignes = list(csv.DictReader(fichier))
    references = [int(ligne["reference"]) for ligne in lignes]
    if references != sorted(set(references)):
        raise ValueError("Le catalogue doit être trié et sans doublon.")
    return references, [ligne["article"] for ligne in lignes]


if __name__ == "__main__":
    donnees = Path(__file__).resolve().parents[1] / "data"
    references, articles = lire_catalogue(donnees / "references.csv")
    for trouver in [recherche_lineaire, recherche_dichotomique]:
        indice, trace = trouver(references, 147)
        print(trouver.__name__, articles[indice] if indice is not None else "absent",
              trace, len(trace))
        assert trouver([], 147) == (None, [])
        assert trouver(references, 104)[0] == 0
        assert trouver(references, 168)[0] == 7
        assert trouver(references, 146)[0] is None
