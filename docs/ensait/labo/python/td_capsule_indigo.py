"""TD de deux heures : de la coupe au départ de la capsule Indigo, étudiants de première année de l’ENSAIT.

Les fonctions et les tests reprennent les quatre extraits du corrigé.
Exécuter avec Python 3 : python td_capsule_indigo.py
"""


def choisir(lignes, teinte, besoin):
    if type(besoin) is not int or besoin <= 0:
        raise ValueError("Le besoin doit être un entier positif en cm.")
    meilleur = None
    for reference, couleur, libre, statut in lignes:
        if couleur == teinte and statut == "OK" and libre >= besoin:
            candidat = (libre, reference)
            if meilleur is None or candidat < meilleur:
                meilleur = candidat
    if meilleur is None:
        return None
    return meilleur[1]


def piece(code, cm):
    return (code, "indigo", cm, "OK")


def premiere_longueur(longueurs, besoin):
    gauche, droite = 0, len(longueurs)
    while gauche < droite:
        milieu = (gauche + droite) // 2
        if longueurs[milieu] < besoin:
            gauche = milieu + 1
        else:
            droite = milieu
    if gauche == len(longueurs):
        return None
    return gauche


def organiser_controle(fiches, seuil, places):
    if type(places) is not int or places < 0:
        raise ValueError("La capacité est un entier positif ou nul.")
    retenues = []
    for code, score in fiches:
        if score >= seuil:
            retenues.append((code, score))
    def score_de(fiche):
        return fiche[1]
    retenues.sort(key=score_de, reverse=True)
    file = [fiche[0] for fiche in retenues]
    return file[:places], file[places:]


if __name__ == "__main__":
    stock = [
        ("R04", "indigo", 320, "OK"), ("R02", "indigo", 300, "attente"),
        ("R06", "écru", 300, "OK"),  ("R03", "indigo", 320, "OK"),
        ("R07", "indigo", 290, "OK"),
    ]
    assert choisir(stock, "indigo", 300) == "R03"
    assert choisir([piece("A", 300)], "indigo", 300) == "A"
    assert choisir([piece("B", 320), piece("A", 320)], "indigo", 300) == "A"
    assert choisir([], "indigo", 300) is None
    assert choisir([piece("A", 150), piece("B", 150)], "indigo", 300) is None
    try:
        choisir([], "indigo", 0)
    except ValueError:
        pass
    else:
        raise AssertionError("Une demande nulle aurait dû être refusée.")
    longueurs = [290, 300, 320, 320, 360]
    assert premiere_longueur(longueurs, 315) == 2
    assert premiere_longueur(longueurs, 320) == 2
    assert premiere_longueur(longueurs, 370) is None
    assert premiere_longueur([], 300) is None
    scores = [("C1", 90), ("C2", 80), ("C3", 80),
              ("C4", 60), ("C5", 40), ("C6", 30)]
    assert organiser_controle(scores, 60, 2) == (["C1", "C2"], ["C3", "C4"])
    assert organiser_controle(scores, 60, 0) == ([], ["C1", "C2", "C3", "C4"])
    assert organiser_controle([("X", 60)], 60, 1) == (["X"], [])
    print("Bon de coupe pour 300 cm :", choisir(stock, "indigo", 300))
    print("Première longueur suffisante pour 315 cm, indice :", premiere_longueur(longueurs, 315))
    ouverts, attente = organiser_controle(scores, 60, 2)
    print("Ouverts à 14 h :", ", ".join(ouverts))
    print("Signalés en attente :", ", ".join(attente))
