"""Comparer deux seuils de contrôle de lots de jersey. Python 3, sans dépendance.

Exécution : python cm_conception.py
Toutes les mesures sont fictives. T : lots d'apprentissage. V : lots réservés.
Le pourcentage de retrait rapide est disponible avant l'essai de référence.
"""

# Chaque ligne de T contient la référence du lot, son retrait en %, puis le
# résultat indépendant de l'essai complet (1 = défaut, 0 = conforme).
LOTS_T = [
    ("T01", 1.0, 0), ("T02", 2.0, 0), ("T03", 3.0, 1),
    ("T04", 4.0, 1), ("T05", 5.0, 0), ("T06", 6.0, 1),
]
MESURES_V = [
    ("V01", 1.5), ("V02", 3.2), ("V03", 3.5),
    ("V04", 4.2), ("V05", 5.1),
]
# Le protocole pédagogique autorise sept réglages entiers de 1 à 7 % inclus.
SEUILS_CANDIDATS = range(1, 8)
SEUIL_ATELIER = 4
# Ces résultats sont cachés jusqu'à l'évaluation des deux règles figées.
REFERENCES_V = {"V01": 0, "V02": 1, "V03": 0, "V04": 0, "V05": 1}


def classe(retrait, seuil):
    """1 demande un contrôle complet. L'égalité déclenche le contrôle."""
    return int(retrait >= seuil)


def compter_erreurs(lots, seuil):
    nombre = 0
    for lot, retrait, reference in lots:
        if classe(retrait, seuil) != reference:
            nombre += 1
    return nombre


def apprendre_seuil(lots, candidats):
    """Minimiser les erreurs sur T, puis le seuil en cas d'égalité."""
    erreurs = {seuil: compter_erreurs(lots, seuil) for seuil in candidats}
    meilleur = min(erreurs, key=lambda seuil: (erreurs[seuil], seuil))
    return meilleur, erreurs


def predire(mesures, seuil):
    return {lot: classe(retrait, seuil) for lot, retrait in mesures}


def evaluer(decisions, references):
    if decisions.keys() != references.keys():
        raise ValueError("Il faut une référence pour chaque décision et réciproquement.")
    issues = {(1, 1): "VP", (1, 0): "FP", (0, 1): "FN", (0, 0): "VN"}
    groupes = {nom: [] for nom in issues.values()}
    for lot, decision in decisions.items():
        issue = issues[decision, references[lot]]
        groupes[issue].append(lot)
    return groupes


def cout(groupes, cout_manque, cout_fausse_alerte):
    return cout_manque * len(groupes["FN"]) + cout_fausse_alerte * len(groupes["FP"])


def planifier(mesures, decisions, places):
    """Priorité au retrait décroissant. À égalité, conserver l'ordre d'arrivée."""
    signales = [(lot, retrait) for lot, retrait in mesures if decisions[lot] == 1]
    signales.sort(key=lambda mesure: mesure[1], reverse=True)
    file = [lot for lot, retrait in signales]
    return file[:places], file[places:]


def main():
    ids_t = [lot for lot, retrait, reference in LOTS_T]
    ids_v = [lot for lot, retrait in MESURES_V]
    assert len(set(ids_t)) == len(ids_t) and len(set(ids_v)) == len(ids_v)
    assert set(ids_t).isdisjoint(ids_v)
    seuil, erreurs = apprendre_seuil(LOTS_T, SEUILS_CANDIDATS)
    assert list(erreurs.values()) == [3, 2, 1, 2, 3, 2, 3] and seuil == 3
    assert apprendre_seuil([("Z", 6, 1)], [3, 2])[0] == 2  # départage explicite
    assert classe(3, 3) == 1
    print("Seuils candidats (%) et erreurs sur T :", erreurs)
    print("Seuil appris sur T :", seuil, "%")

    atelier = predire(MESURES_V, SEUIL_ATELIER)
    appris = predire(MESURES_V, seuil)
    assert list(atelier.values()) == [0, 0, 0, 1, 1]
    assert list(appris.values()) == [0, 1, 1, 1, 1]
    print("\nLot   Retrait (%)   Atelier   Appris   Référence")
    for lot, retrait in MESURES_V:
        print(f"{lot}      {retrait:.1f}          {atelier[lot]}        {appris[lot]}         {REFERENCES_V[lot]}")

    for nom, decisions in [("Règle d'atelier", atelier), ("Seuil appris", appris)]:
        groupes = evaluer(decisions, REFERENCES_V)
        controles, attente = planifier(MESURES_V, decisions, places=3)
        atteints = sum(REFERENCES_V[lot] for lot in controles)
        defauts = sum(REFERENCES_V.values())
        print(f"\n{nom} :", groupes)
        print("Erreurs :", len(groupes['FP']) + len(groupes['FN']), "/", len(decisions))
        print("Coût si FN=3, FP=1 :", cout(groupes, 3, 1))
        print("Coût si FN=1, FP=3 :", cout(groupes, 1, 3))
        print("Contrôlés :", controles, "| En attente :", attente)
        print("Défauts effectivement contrôlés à temps :", atteints, "/", defauts)

    groupes_atelier = evaluer(atelier, REFERENCES_V)
    groupes_appris = evaluer(appris, REFERENCES_V)
    assert groupes_atelier == {"VP": ["V05"], "FP": ["V04"], "FN": ["V02"], "VN": ["V01", "V03"]}
    assert groupes_appris == {"VP": ["V02", "V05"], "FP": ["V03", "V04"], "FN": [], "VN": ["V01"]}
    assert (cout(groupes_atelier, 3, 1), cout(groupes_appris, 3, 1)) == (4, 2)
    assert (cout(groupes_atelier, 1, 3), cout(groupes_appris, 1, 3)) == (4, 6)
    assert planifier(MESURES_V, appris, 3) == (["V05", "V04", "V03"], ["V02"])
    assert planifier(MESURES_V, atelier, 3) == (["V05", "V04"], [])
    assert planifier([("Z", 3), ("A", 3)], {"Z": 1, "A": 1}, 1) == (["Z"], ["A"])


if __name__ == "__main__":
    main()
