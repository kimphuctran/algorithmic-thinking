"use strict";
const id = nom => document.getElementById(nom);
const rouleaux = [
  ["R04", "indigo", 320, "OK"], ["R02", "indigo", 300, "attente"],
  ["R06", "écru", 300, "OK"], ["R03", "indigo", 320, "OK"], ["R07", "indigo", 290, "OK"]
];
const colis = [
  ["C1", "robe", 90, true], ["C2", "chemise", 80, false], ["C3", "robe", 80, true],
  ["C4", "veste", 60, true], ["C5", "chemise", 40, false], ["C6", "veste", 30, true]
];
const fiches = [
  ["Jupe J8", "2 · en vigueur", "30 °C", "Champ absent"],
  ["Jupe J8", "1 · archivée", "40 °C", "Champ absent"],
  ["Robe R8", "1 · autre article", "Non utilisé ici", "Sèche-linge autorisé"]
];

function ligne(valeurs) {
  const tr = document.createElement("tr");
  for (const valeur of valeurs) {
    const td = document.createElement("td");
    td.textContent = valeur;
    tr.append(td);
  }
  return tr;
}

function coupe(verifier) {
  const besoin = Number(id("besoin").value);
  let meilleur = null;
  const traces = [];
  for (const [ref, teinte, cm, initial] of rouleaux) {
    const statut = ref === "R02" ? id("statut").value : initial;
    if (teinte === "indigo" && cm >= besoin && statut === "OK" &&
        (meilleur === null || cm < meilleur.cm || (cm === meilleur.cm && ref < meilleur.ref))) {
      meilleur = { ref, cm };
    }
    traces.push(ligne([ref, teinte, cm, statut, verifier ? (meilleur?.ref || "Aucun") : "…"]));
  }
  id("stock").replaceChildren(...traces);
  const resultat = meilleur ? meilleur.ref : "aucun";
  const retour = id("retour-coupe");
  if (!verifier) { retour.textContent = ""; return; }
  const exact = id("choix").value === resultat;
  retour.textContent = (exact ? "Votre réservation convient. " : "Comparez votre choix à la dernière case. ") +
    (meilleur ? meilleur.ref + " fournit " + besoin + " cm d’un seul tenant. Reste après coupe : " +
      (meilleur.cm - besoin) + " cm." : "Aucune pièce admise d’indigo ne fournit la longueur demandée d’un seul tenant.");
}
for (const nom of ["besoin", "statut", "choix"]) id(nom).addEventListener("change", () => coupe(false));
id("voir-coupe").addEventListener("click", () => {
  if (id("choix").value) coupe(true);
  else { id("retour-coupe").textContent = "Proposez d’abord la référence à réserver."; id("choix").focus(); }
});

const alertes = colis.filter(c => c[2] >= 60).sort((a,b) => b[2] - a[2]);
const noms = valeurs => valeurs.map(c => c[0]).join(", ") || "aucun";
function effacerAudit() {
  id("audit").hidden = true; id("bilan").textContent = "";
  id("voir-audit").disabled = true; id("retour-file").textContent = "";
}
for (const [ref, article, score] of colis) {
  const champ = document.createElement("input");
  champ.type = "checkbox"; champ.value = ref;
  const libelle = document.createElement("label");
  libelle.className = "col"; libelle.append(champ, ref + " · " + article + " · " + (score/100).toFixed(2).replace(".",","));
  id("colis").append(libelle);
}
id("places").addEventListener("change",effacerAudit);
id("colis").addEventListener("change",effacerAudit);
id("voir-file").addEventListener("click", () => {
  const places = Number(id("places").value);
  const proposes = [...id("colis").querySelectorAll(":checked")].map(c => c.value);
  const ouverts = alertes.slice(0,places);
  if (proposes.length !== ouverts.length) {
    id("retour-file").textContent = "Pour ce scénario, choisissez " + ouverts.length + " colis avant de figer la décision.";
    return;
  }
  const exact = ouverts.every(c => proposes.includes(c[0]));
  id("retour-file").textContent = (exact ? "Votre file convient. " : "Comparez votre proposition à la file de référence. ") +
    "Signalés : " + noms(alertes) + ". Ouverts selon la règle : " + noms(ouverts) + ". Signalés en attente : " + noms(alertes.slice(places)) + ".";
  id("voir-audit").disabled = false;
});
id("voir-audit").addEventListener("click", () => {
  const ouverts = alertes.slice(0,Number(id("places").value));
  const defauts = colis.filter(c => c[3]), signales = alertes.filter(c=>c[3]), traites = ouverts.filter(c=>c[3]);
  const lignes = ["Défauts établis après le départ : " + noms(defauts) + ".",
    "Défauts signalés parmi les défauts établis : " + signales.length + "/" + defauts.length + ".",
    "Défauts ouverts à temps parmi les défauts établis : " + traites.length + "/" + defauts.length + ".",
    ouverts.length ? "Défauts parmi les colis ouverts : " + traites.length + "/" + ouverts.length + "."
                   : "Défauts parmi les colis ouverts : proportion indéfinie, car aucun colis n’a été ouvert."];
  id("bilan").replaceChildren(...lignes.map(txt => {const p=document.createElement("p");p.textContent=txt;return p;}));
  id("audit").hidden = false;
});

function docs() {
  const choix = id("dossier").value;
  const dossiers = {complet: fiches, courante: [fiches[0]], inverse: [fiches[0], fiches[1]], ancienne: [fiches[1]], autre: [fiches[2]]};
  const lignes = choix === "complet" ? [fiches[1], fiches[0], fiches[2]] : dossiers[choix];
  id("documents").replaceChildren(...lignes.map(ligne));
  id("retour-etiquette").textContent = "";
}
id("dossier").addEventListener("change",docs);
id("temperature").addEventListener("change",docs);
id("voir-etiquette").addEventListener("click", () => {
  const reponse=id("temperature").value, courant=["complet", "courante", "inverse"].includes(id("dossier").value);
  if (!reponse) { id("retour-etiquette").textContent="Choisissez d’abord une consigne de lavage.";id("temperature").focus();return; }
  id("retour-etiquette").textContent = (reponse === (courant ? "30" : "attendre") ? "Votre décision de lavage convient. " : "Reprenez la référence et sa révision. ") +
    (courant ? "J8, révision 2, champ lavage : publier 30 °C. Le champ séchage est absent ; demander sa validation au service produit."
             : "La fiche en vigueur de J8 manque. Mettre les deux champs en attente et demander cette fiche au service produit.");
});
coupe(false);
docs();
