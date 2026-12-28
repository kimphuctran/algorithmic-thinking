"""Rejouer les neuf essais fictifs du dossier « Du fil sensible à une décision vérifiable ».

Le CSV contient des observations d'un banc, en unités pédagogiques.
Depuis le dossier du cours : python labo/python/banc_textile_sante.py
"""
import csv
from pathlib import Path


def geste_glucose(temoin_ok, zone_alimentee, indice):
    """Décider si une lecture sur sueur artificielle peut être archivée."""
    if not temoin_ok:
        return "reprendre le témoin"
    if not zone_alimentee:
        return "réhumidifier le banc"
    if indice is None:
        return "reprendre la lecture"
    return "archiver la lecture du banc"


def geste_electrode(contact_ok, indice):
    """Comparer une électrode sur mannequin à un générateur de référence."""
    if not contact_ok:
        return "replacer l’électrode"
    if indice is None:
        return "relancer l’acquisition"
    if abs(indice - 10) > 2:
        return "vérifier le montage"
    return "archiver la lecture du banc"


def lire_oui_non(texte):
    """Une case vide est indéterminée pour un test qui exige oui ou non."""
    if texte not in ("oui", "non"):
        raise ValueError(f"Réponse attendue : oui ou non. Reçu : {texte!r}.")
    return texte == "oui"


def action(ligne):
    valeur = ligne["indice"].strip()
    indice = None if valeur == "" else int(valeur)
    if ligne["prototype"] == "fil":
        return geste_glucose(lire_oui_non(ligne["temoin_ok"]),
                             lire_oui_non(ligne["zone_alimentee"]), indice)
    if ligne["prototype"] == "electrode":
        return geste_electrode(lire_oui_non(ligne["contact_ok"]), indice)
    raise ValueError(f"Prototype inconnu : {ligne['prototype']!r}")


if __name__ == "__main__":
    donnees = Path(__file__).resolve().parents[1] / "data" / "banc_sante.csv"
    with donnees.open(encoding="utf-8", newline="") as fichier:
        for ligne in csv.DictReader(fichier):
            print(ligne["essai"], action(ligne), sep="  ")
    assert geste_glucose(True, True, 0) != geste_glucose(True, True, None)
    assert geste_electrode(True, 12) == geste_electrode(True, 8)
    assert geste_electrode(True, 13) != geste_electrode(True, 12)
