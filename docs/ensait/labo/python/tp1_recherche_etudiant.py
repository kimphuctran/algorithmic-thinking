"""Retrouver un article dans le nuancier — support à compléter. Python 3, bibliothèque standard."""

import csv
from io import StringIO

table = """reference,article
104,Voile écru
108,Popeline sauge
115,Jersey corail
126,Twill ardoise
133,Molleton sable
147,Satin prune
152,Denim indigo
168,Lin naturel"""
lignes = list(csv.DictReader(StringIO(table)))
references = [int(ligne["reference"]) for ligne in lignes]
articles = [ligne["article"] for ligne in lignes]
print(list(zip(references, articles)))

def recherche_lineaire(references, cible):
    """Rendre (indice ou None, trace des références consultées)."""
    trace = []
    for indice, reference in enumerate(references):
        # Ajouter la valeur lue puis comparer avec la cible.
        pass
    raise NotImplementedError("Compléter le parcours linéaire.")


def recherche_dichotomique(references, cible):
    """Les deux bornes sont incluses. Une fiche lue = une consultation."""
    gauche, droite = 0, len(references) - 1
    trace = []
    # Calculer le milieu, mémoriser la lecture, puis réduire la zone.
    raise NotImplementedError("Compléter la recherche dichotomique.")


if __name__ == "__main__":
    try:
        for chercher in [recherche_lineaire, recherche_dichotomique]:
            assert chercher([], 147) == (None, [])
            assert chercher(references, 104)[0] == 0
            assert chercher(references, 168)[0] == 7
            assert chercher(references, 146)[0] is None
            assert chercher([147], 147) == (0, [147])
            for cible in (104, 147, 168, 146, 999):
                indice, trace = chercher(references, cible)
                article = articles[indice] if indice is not None else "absent"
                print(chercher.__name__, cible, article, trace, len(trace))
        assert recherche_lineaire(references, 147)[1] == [104, 108, 115, 126, 133, 147]
        assert recherche_dichotomique(references, 147)[1] == [126, 147]
        print("Vérifications réussies.")
    except NotImplementedError as etape:
        print(etape)
