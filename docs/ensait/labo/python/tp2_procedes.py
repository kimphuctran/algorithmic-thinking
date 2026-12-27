"""Construire deux groupes de lots de textiles synthétiques avec les moyennes successives."""
import csv
from pathlib import Path
from statistics import mean


def normaliser(points):
    """Ramener chaque colonne entre 0 et 1 à partir des lots étudiés."""
    bornes = [(min(col), max(col)) for col in zip(*points)]
    return [tuple((x - bas) / (haut - bas) if haut > bas else 0.0
                  for x, (bas, haut) in zip(point, bornes)) for point in points]


def distance_carree(point, centre):
    return sum((x - y) ** 2 for x, y in zip(point, centre))


def deux_groupes(points, graines=(0, 5)):
    """Historique des affectations et des centres recalculés, dans l'ordre."""
    if len(set(graines)) != 2 or any(i < 0 or i >= len(points) for i in graines):
        raise ValueError("Choisir deux indices distincts du tableau.")
    centres = [points[i] for i in graines]
    precedent = None
    historique = []
    while True:
        groupes = [min(range(2), key=lambda g: distance_carree(p, centres[g]))
                   for p in points]
        nouveaux = []
        for g in range(2):
            membres = [p for p, groupe in zip(points, groupes) if groupe == g]
            # Si un groupe est vide, conserver son centre jusqu'au prochain tour.
            nouveaux.append(tuple(map(mean, zip(*membres))) if membres else centres[g])
        dispersion = sum(distance_carree(p, nouveaux[g]) for p, g in zip(points, groupes))
        historique.append((groupes, nouveaux, dispersion))
        if groupes == precedent:
            return historique
        precedent, centres = groupes, nouveaux


def lire_points(chemin):
    with open(chemin, encoding="utf-8", newline="") as fichier:
        lignes = list(csv.DictReader(fichier))
    return [(float(ligne["eau_L_kg"]), float(ligne["polyester_vierge_kg_100kg"])) for ligne in lignes]


if __name__ == "__main__":
    donnees = Path(__file__).resolve().parents[1] / "data"
    for tour, (groupes, centres, dispersion) in enumerate(
            deux_groupes(normaliser(lire_points(donnees / "procedes.csv"))), 1):
        print(tour, [g + 1 for g in groupes], centres, round(dispersion, 5))
