/* Décision de réception d'une éprouvette textile. Les entrées sont les valeurs d'une fiche. */
"use strict";

const eprouvettes = {
  A3: {largeur: "10", validee: true},
  B2: {largeur: "12", validee: true},
  C7: {largeur: "11", validee: false},
  D1: {largeur: "12,5", validee: true},
  E4: {largeur: null, validee: true},
};

function lireMillimetres(saisie, unite) {
  const formatDecimal = /^(?:\d+(?:[.,]\d*)?|[.,]\d+)$/;
  const texte = String(saisie).trim();
  if (!formatDecimal.test(texte)) {
    throw new Error("Indiquez une largeur positive ou nulle, ou cochez « La mesure est absente ».");
  }
  if (unite !== "mm" && unite !== "m") {
    throw new Error("Choisissez une unité du formulaire.");
  }
  const valeur = Number(texte.replace(",", ".")) * (unite === "m" ? 1000 : 1);
  if (!Number.isFinite(valeur)) {
    throw new Error("La largeur est trop grande pour être représentée.");
  }
  return valeur;
}

function evaluerFiche(largeur, validee) {
  const trace = [];
  if (largeur === null) {
    trace.push("La mesure est absente. La largeur ne peut pas être comparée aux bornes.");
    return {action: "à mesurer", trace};
  }
  trace.push("La mesure est présente.");
  const valeur = new Intl.NumberFormat("fr-FR", {maximumSignificantDigits: 17}).format(largeur);
  if (largeur < 10 || largeur > 12) {
    trace.push(largeur < 10 ? `${valeur} mm est inférieur à 10 mm.` : `${valeur} mm dépasse 12 mm.`);
    trace.push("La règle s’arrête avant d’examiner l’état de validation.");
    return {action: "écarter", trace};
  }
  trace.push(`${valeur} mm est compris entre 10 et 12 mm, bornes incluses.`);
  if (!validee) {
    trace.push("La fiche est en attente de validation.");
    return {action: "attendre", trace};
  }
  trace.push("La fiche a été validée.");
  return {action: "accepter", trace};
}

function ouvrirAtelier(doc) {
  const formulaire = doc.querySelector("#logic-form");
  const largeur = doc.querySelector("#width");
  const unite = doc.querySelector("#unit");
  const absence = doc.querySelector("#missing");
  const validee = doc.querySelector("#valid");
  const prevision = doc.querySelector("#prediction");
  const resultat = doc.querySelector("#result");
  const fiches = [...doc.querySelectorAll("button[data-code]")];

  function texte(balise, contenu, classe = "") {
    const element = doc.createElement(balise);
    element.textContent = contenu;
    if (classe) element.className = classe;
    return element;
  }
  function basculerMesure() {
    largeur.disabled = absence.checked;
    unite.disabled = absence.checked;
  }
  function selectionner(code) {
    for (const bouton of fiches) {
      bouton.setAttribute("aria-pressed", String(bouton.dataset.code === code));
    }
  }
  function effacerTrace() {
    resultat.replaceChildren(texte("p", "Préparez votre prévision, puis déroulez la règle."));
  }
  for (const bouton of fiches) {
    bouton.addEventListener("click", () => {
      const fiche = eprouvettes[bouton.dataset.code];
      largeur.value = fiche.largeur ?? "";
      absence.checked = fiche.largeur === null;
      validee.checked = fiche.validee;
      unite.value = "mm";
      prevision.value = "";
      selectionner(bouton.dataset.code);
      basculerMesure();
      effacerTrace();
    });
  }
  selectionner("A3");
  for (const entree of [largeur, unite, absence, validee]) {
    entree.addEventListener("input", () => {
      basculerMesure();
      selectionner(null);
      effacerTrace();
    });
  }
  prevision.addEventListener("change", effacerTrace);
  formulaire.addEventListener("submit", evenement => {
    evenement.preventDefault();
    let mm;
    try {
      mm = absence.checked ? null : lireMillimetres(largeur.value, unite.value);
    } catch (erreur) {
      resultat.replaceChildren(texte("p", erreur.message));
      return;
    }
    const {action, trace} = evaluerFiche(mm, validee.checked);
    const liste = doc.createElement("ol");
    if (!absence.checked && unite.value === "m") {
      const mesure = new Intl.NumberFormat("fr-FR", {maximumSignificantDigits: 17}).format(mm);
      liste.append(texte("li", `Conversion en millimètres : ${largeur.value.trim()} m × 1 000 = ${mesure} mm.`));
    }
    for (const etape of trace) liste.append(texte("li", etape));
    resultat.replaceChildren(texte("p", "Décision"), texte("strong", action, "logic-state"), liste);
    if (prevision.value) {
      const retour = prevision.value === action
        ? "Votre prévision correspond à la décision."
        : `Votre prévision était « ${prevision.value} ». Repérez la première condition qui change la suite.`;
      resultat.append(texte("p", retour));
    }
  });
}

if (typeof document !== "undefined") ouvrirAtelier(document);
if (typeof module !== "undefined" && module.exports) {
  module.exports = {lireMillimetres, evaluerFiche, eprouvettes};
}
