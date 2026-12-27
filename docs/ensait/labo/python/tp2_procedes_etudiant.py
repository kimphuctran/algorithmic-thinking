"""Comparer des procédés de textiles synthétiques — support à compléter. Python 3, bibliothèque standard."""

from statistics import mean
import math
import csv
from io import StringIO

table = """id,lot,eau_L_kg,polyester_vierge_kg_100kg
A,Doublure satin,42,12
B,Tulle souple,44,16
C,Polaire fine,48,14
D,Taffetas,68,36
E,Maille sport,72,40
F,Sergé,76,38"""
lignes = list(csv.DictReader(StringIO(table)))
points = [(float(r["eau_L_kg"]), float(r["polyester_vierge_kg_100kg"])) for r in lignes]
print([(r["id"], p) for r, p in zip(lignes, points)])

def normaliser(points):
    """Calculer min et max par colonne, puis les coordonnées de chaque point."""
    colonnes = list(zip(*points))
    # Une colonne constante reçoit la valeur zéro.
    raise NotImplementedError("Compléter la normalisation.")


def distance_carree(point, centre):
    x, y = point
    u, v = centre
    raise NotImplementedError("Compléter la distance.")


def deux_groupes(points, graines=(0, 5)):
    centres = [points[i] for i in graines]
    historique = []
    # 1. Calculer les deux distances de chaque point. Rendre 0 si égalité.
    # 2. Faire la moyenne des points de chaque groupe. Si vide, garder le centre.
    # 3. Ajouter (groupes, nouveaux_centres, dispersion) à l'historique.
    # 4. Quand les groupes ne bougent plus, rendre l'historique.
    raise NotImplementedError("Compléter les tours successifs.")


if __name__ == "__main__":
    try:
        assert distance_carree((0, 0), (3, 4)) == 25
        assert normaliser([(3, 7), (3, 9)]) == [(0.0, 0.0), (0.0, 1.0)]
        points_reduits = normaliser(points)
        for graines in ((0, 5), (0, 1)):
            historique = deux_groupes(points_reduits, graines)
            for tour, (groupes, centres, dispersion) in enumerate(historique, 1):
                print(graines, tour, [g + 1 for g in groupes], centres, round(dispersion, 5))
            assert groupes == [0, 0, 0, 1, 1, 1]
            assert abs(dispersion - 0.0642374597) < 1e-8
        print("Vérifications réussies.")
    except NotImplementedError as etape:
        print(etape)
