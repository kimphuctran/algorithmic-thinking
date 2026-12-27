"""Des ventes à la commande de T-shirts — support à compléter. Python 3, bibliothèque standard."""

from statistics import mean
import math
import csv
from io import StringIO

table = """semaine,ventes
1,18
2,20
3,22
4,24
5,23
6,25
7,27
8,26"""
lignes = list(csv.DictReader(StringIO(table)))
ventes = [int(r["ventes"]) for r in lignes]
print(ventes)

def previsions(passe, k):
    """Rendre la dernière vente puis la moyenne des k dernières ventes."""
    raise NotImplementedError("Compléter les deux estimations.")


def validation(ventes, k=3):
    lignes = []
    for i in range(4, len(ventes)):
        # N'utiliser pour l'estimation que ventes[:i].
        # Enregistrer (semaine, vente, dernière vente, moyenne).
        pass
    # Rendre les lignes, les deux erreurs moyennes absolues,
    # l'indice de la méthode retenue (0 ou 1) et la prévision suivante.
    raise NotImplementedError("Compléter la validation.")


def commande(prevision, stock, reserve=2, lot=6):
    """Rendre le besoin net, le nombre de colis et le nombre de pièces."""
    raise NotImplementedError("Compléter le calcul de commande.")


if __name__ == "__main__":
    try:
        for k in (2, 3, 4):
            lignes_test, erreurs, choix, suivante = validation(ventes, k)
            print("Fenêtre", k, "Erreurs", erreurs, "Prévision", suivante)
            for ligne in lignes_test:
                print(ligne)
            print("Commande", commande(suivante, 10))
        lignes_test, erreurs, choix, suivante = validation(ventes, 3)
        assert erreurs == [1.5, 1.75] and choix == 0 and suivante == 26
        assert commande(suivante, 10) == (18, 3, 18)
        assert commande(suivante, 9) == (19, 4, 24)
        assert commande(suivante, 40) == (0, 0, 0)
        print("Vérifications réussies.")
    except NotImplementedError as etape:
        print(etape)
