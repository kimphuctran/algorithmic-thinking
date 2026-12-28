"use strict";

const id = name => document.getElementById(name);
const nombre = value => new Intl.NumberFormat("fr-FR", {maximumFractionDigits: 8}).format(value);

const fichesGlucose = {
  G01: {temoin: "ok", zone: "wet", valeur: 41},
  G02: {temoin: "ok", zone: "dry", valeur: 41},
  G03: {temoin: "ko", zone: "wet", valeur: 44},
  G04: {temoin: "ok", zone: "wet", valeur: null},
  G05: {temoin: "ok", zone: "wet", valeur: 0}
};
const fichesElectrodes = {
  "ECG-01": {contact: "ok", valeur: 12},
  "ECG-02": {contact: "ko", valeur: 10},
  "ECG-03": {contact: "ok", valeur: null},
  "ECG-04": {contact: "ok", valeur: 14}
};

function glucose(temoin, zone, valeur) {
  const etapes = [];
  if (temoin !== "ok") {
    etapes.push("Le témoin a échoué. Reprendre cette vérification avant d’examiner l’échantillon.");
    return ["Reprendre le témoin", etapes];
  }
  etapes.push("Le témoin est conforme.");
  if (zone !== "wet") {
    etapes.push("La zone sensible est sèche. Refaire l’essai sur le banc après réhumidification.");
    return ["Réhumidifier le banc", etapes];
  }
  etapes.push("La zone sensible est alimentée en liquide d’essai.");
  if (valeur === null) {
    etapes.push("Aucune valeur transmise. Reprendre la lecture de l’échantillon.");
    return ["Reprendre la lecture", etapes];
  }
  etapes.push("Le lecteur a transmis l’indice " + nombre(valeur) + ". L’archiver avec le textile et le montage.");
  return ["Archiver la lecture du banc", etapes];
}

function electrodes(contact, valeur) {
  const etapes = [];
  if (contact !== "ok") {
    etapes.push("Le contact est perdu. Replacer l’électrode avant de juger la valeur lue.");
    return ["Replacer l’électrode", etapes];
  }
  etapes.push("Le contact est établi sur le mannequin.");
  if (valeur === null) {
    etapes.push("La lecture est absente. Aucun écart au générateur ne peut être calculé.");
    return ["Relancer l’acquisition", etapes];
  }
  etapes.push("Le lecteur a transmis " + nombre(valeur) + " unités de banc.");
  const ecart = Math.abs(valeur - 10);
  if (ecart <= 2) {
    etapes.push("Écart absolu à 10 : " + nombre(ecart) + " ≤ 2. La mesure est dans la tolérance.");
    return ["Archiver la fenêtre", etapes];
  }
  etapes.push("Écart absolu à 10 : " + nombre(ecart) + " > 2. Revoir le montage avant de conserver cette fenêtre.");
  return ["Vérifier le montage", etapes];
}

function afficherTrace(prefixe) {
  const glucoseActif = prefixe === "g";
  const code = id(prefixe + "case").value;
  const original = (glucoseActif ? fichesGlucose : fichesElectrodes)[code];
  const absent = id(prefixe + "sent").value === "missing";
  const champ = id(prefixe + "value");
  champ.disabled = absent;
  const valeur = absent ? null : champ.valueAsNumber;
  const incomplet = !absent && !Number.isFinite(valeur);
  const temoin = glucoseActif ? id("gwitness").value : id("econtact").value;
  const zone = glucoseActif ? id("gzone").value : null;
  const modifie = valeur !== original.valeur || (glucoseActif
    ? temoin !== original.temoin || zone !== original.zone : temoin !== original.contact);
  id(prefixe + "variant").textContent = code + (modifie ? " · variante" : " · fiche initiale");
  let resultat = incomplet
    ? ["Compléter la saisie", ["Entrez la valeur transmise, ou choisissez « Valeur absente » si le lecteur n’a rien envoyé."]]
    : (glucoseActif ? glucose(temoin, zone, valeur) : electrodes(temoin, valeur));
  id(prefixe + "action").textContent = resultat[0];
  const lignes = resultat[1].map(texte => {
    const li = document.createElement("li");
    li.textContent = texte;
    return li;
  });
  id(prefixe + "trace").replaceChildren(...lignes);
  const lectureManquante = glucoseActif ? "absent" : "absente";
  const lecture = absent ? lectureManquante : (incomplet ? "à saisir" : nombre(valeur));
  id(prefixe + "journal").textContent = glucoseActif
    ? "Fiche brute · " + code + " · témoin " + (temoin === "ok" ? "conforme" : "en échec")
        + " · zone " + (zone === "wet" ? "alimentée" : "sèche") + " · indice " + lecture
    : "Fiche brute · " + code + " · contact " + (temoin === "ok" ? "établi" : "perdu")
        + " · lecture " + lecture + " · référence 10 · tolérance ±2";
}

function charger(prefixe) {
  const code = id(prefixe + "case").value;
  const cas = (prefixe === "g" ? fichesGlucose : fichesElectrodes)[code];
  if (prefixe === "g") {
    id("gwitness").value = cas.temoin;
    id("gzone").value = cas.zone;
  } else {
    id("econtact").value = cas.contact;
  }
  id(prefixe + "sent").value = cas.valeur === null ? "missing" : "present";
  id(prefixe + "value").value = cas.valeur === null ? "" : cas.valeur;
  afficherTrace(prefixe);
}

for (const prefixe of ["g", "e"]) {
  const form = id(prefixe + "form");
  form.addEventListener("submit", evenement => evenement.preventDefault());
  form.addEventListener("input", evenement => {
    if (evenement.target.id === prefixe + "case") charger(prefixe);
    else {
      if (evenement.target.id === prefixe + "sent" && evenement.target.value === "missing") {
        id(prefixe + "value").value = "";
      }
      afficherTrace(prefixe);
    }
  });
  id(prefixe + "reset").addEventListener("click", () => charger(prefixe));
  charger(prefixe);
}

const mailles = [
  ["T1", "Jersey uni", true, true], ["T2", "Côte fine", true, false],
  ["T3", "Piqué", false, true], ["T4", "Interlock", false, true],
  ["T5", "Jersey rayé", true, true], ["T6", "Côte large", false, false]
];
function changement(a, b) {
  if (a && !b) return "Perte";
  if (!a && b) return "Réparation";
  return a ? "Accord correct maintenu" : "Échec partagé";
}
for (const [code, maille] of mailles) {
  const label = document.createElement("label");
  label.className = "spec";
  const ligne = document.createElement("span");
  const check = document.createElement("input");
  check.type = "checkbox"; check.id = "choix-" + code;
  check.addEventListener("change", afficherCartes);
  ligne.append(check, " " + code + " · " + maille);
  const validite = document.createElement("b"); validite.id = "etat-" + code;
  const comment = document.createElement("small"); comment.id = "comparaison-" + code;
  label.append(ligne, validite, comment);
  id("tgrid").append(label);
}

function afficherCartes() {
  const avecB = id("procedure").value === "B";
  const choix = mailles.filter(([code]) => id("choix-" + code).checked);
  const correctes = mailles.filter(m => m[avecB ? 3 : 2]).length;
  id("tscore").textContent = correctes + " / " + mailles.length;
  id("tmeaning").textContent = avecB
    ? "Gain net de 1. Deux réparations (T3, T4) et une perte (T2) expliquent le passage de 3 à 4 bonnes décisions."
    : "A reconnaît correctement T1, T2 et T5. En passant à B, suivez chaque carte, même lorsque le total s’améliore.";
  for (const [code, nom, a, b] of mailles) {
    const check = id("choix-" + code);
    check.disabled = choix.length >= 2 && !check.checked;
    id("etat-" + code).textContent = (avecB ? "B" : "A") + ( (avecB ? b : a) ? " · correcte" : " · incorrecte");
    id("comparaison-" + code).textContent = avecB ? changement(a,b) : "Accord avec la fiche de référence : " + (a ? "oui" : "non");
  }
  id("tcount").textContent = "Fiches à rouvrir : " + choix.length + " / 2";
  if (!choix.length) {
    id("ttrace").textContent = "Aucune carte sélectionnée.";
  } else if (!avecB) {
    id("ttrace").textContent = choix.map(m => m[0] + " · " + m[1]).join(" / ") + ". Passez à B pour voir la nature des changements.";
  } else {
    const reste = mailles.filter(m => m[2] !== m[3] && !id("choix-" + m[0]).checked);
    const choixTxt = choix.map(m => m[0] + " (" + changement(m[2],m[3]).toLowerCase() + ")").join(" et ");
    const resteTxt = reste.map(m => m[0] + " (" + changement(m[2],m[3]).toLowerCase() + ")").join(", ");
    id("ttrace").textContent = "Choix : " + choixTxt + ". Changements encore à examiner : " + resteTxt + ".";
  }
}
id("procedure").addEventListener("change", afficherCartes);
id("treset").addEventListener("click", () => {
  for (const m of mailles) id("choix-" + m[0]).checked = false;
  id("procedure").value = "A"; afficherCartes();
});
afficherCartes();

const onglets = Array.from(document.querySelectorAll('[role="tab"]'));
function choisirOnglet(pos, focaliser) {
  onglets.forEach((tab, i) => {
    tab.setAttribute("aria-selected", String(i === pos));
    tab.tabIndex = i === pos ? 0 : -1;
    id(tab.getAttribute("aria-controls")).hidden = i !== pos;
  });
  if (focaliser) onglets[pos].focus();
}
onglets.forEach((tab, i) => {
  tab.addEventListener("click", () => choisirOnglet(i, false));
  tab.addEventListener("keydown", event => {
    const cible = {ArrowRight:(i+1)%3, ArrowLeft:(i+2)%3, Home:0, End:2}[event.key];
    if (cible !== undefined) {event.preventDefault();choisirOnglet(cible, true);}
  });
});
