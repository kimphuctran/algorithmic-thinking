"""Comparer deux prévisions à un pas puis calculer une commande."""
import csv
import math
from pathlib import Path
from statistics import mean


def previsions(passe, k):
    return passe[-1], mean(passe[-k:])


def validation(ventes, k=3):
    """La première semaine à prévoir est la semaine 5 (indice 4)."""
    if len(ventes) < 5 or not 2 <= k <= 4:
        raise ValueError("Il faut au moins cinq semaines et k entre 2 et 4.")
    lignes = []
    for i in range(4, len(ventes)):
        derniere, moyenne = previsions(ventes[:i], k)
        lignes.append((i + 1, ventes[i], derniere, moyenne))
    erreurs = [mean(abs(ligne[1] - ligne[col]) for ligne in lignes)
               for col in (2, 3)]
    gagnant = 0 if erreurs[0] <= erreurs[1] else 1
    prochaine = previsions(ventes, k)[gagnant]
    return lignes, erreurs, gagnant, prochaine


def commande(prevision, stock, reserve=2, lot=6):
    if lot <= 0 or min(stock, reserve, prevision) < 0:
        raise ValueError("Vérifier le stock, la réserve et la taille du lot.")
    besoin = max(0, prevision + reserve - stock)
    colis = math.ceil(besoin / lot)
    return besoin, colis, colis * lot


if __name__ == "__main__":
    chemin = Path(__file__).resolve().parents[1] / "data" / "ventes.csv"
    with open(chemin, encoding="utf-8", newline="") as fichier:
        ventes = [int(ligne["ventes"]) for ligne in csv.DictReader(fichier)]
    lignes, erreurs, gagnant, prochaine = validation(ventes)
    for ligne in lignes:
        print(ligne)
    print("Erreurs moyennes :", erreurs, "Prévision suivante :", prochaine)
    print("Besoin, nombre de colis, pièces à commander :", commande(prochaine, 10))
