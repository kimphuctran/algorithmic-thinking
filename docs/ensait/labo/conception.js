"use strict";

// Les décisions sont prises avant la lecture de l’étiquette de référence.
const apprentissage = [
  {id: "T01", retrait: 1, defaut: 0}, {id: "T02", retrait: 2, defaut: 0},
  {id: "T03", retrait: 3, defaut: 1}, {id: "T04", retrait: 4, defaut: 1},
  {id: "T05", retrait: 5, defaut: 0}, {id: "T06", retrait: 6, defaut: 1},
];
const validation = [
  {id: "V01", retrait: 1.5, defaut: 0}, {id: "V02", retrait: 3.2, defaut: 1},
  {id: "V03", retrait: 3.5, defaut: 0}, {id: "V04", retrait: 4.2, defaut: 0},
  {id: "V05", retrait: 5.1, defaut: 1},
];
const candidats = [1, 2, 3, 4, 5, 6, 7];
const seuilMetier = 4;

function signaler(lot, seuil) {
  return lot.retrait >= seuil;
}

function bilan(lots, seuil) {
  const signales = lots.filter(lot => signaler(lot, seuil));
  const fp = signales.filter(lot => lot.defaut === 0).length;
  const fn = lots.filter(lot => lot.defaut === 1 && !signaler(lot, seuil)).length;
  const defauts = lots.filter(lot => lot.defaut === 1).length;
  return {signales, fp, fn, defauts, detectes: defauts - fn, erreurs: fp + fn};
}

function choisirSeuil(lots, seuils) {
  const grille = seuils.map(seuil => ({seuil, erreurs: bilan(lots, seuil).erreurs}));
  const meilleur = grille.reduce((a, b) => (
    b.erreurs < a.erreurs || (b.erreurs === a.erreurs && b.seuil < a.seuil) ? b : a
  ));
  return {grille, meilleur};
}

function planifier(signales, capacite) {
  // Un tri stable conserve l’ordre d’arrivée entre deux retraits égaux.
  const ordre = [...signales].sort((a, b) => b.retrait - a.retrait);
  return {controles: ordre.slice(0, capacite), attente: ordre.slice(capacite)};
}

function decisionCoupe(longueur, inclusive) {
  if (longueur === null) return "attendre la mesure";
  const assezLong = inclusive ? longueur >= 300 : longueur > 300;
  return assezLong ? "autoriser la coupe" : "écarter le rouleau";
}

function ouvrirAtelier(doc) {
  const chercher = id => doc.getElementById(id);
  const francais = new Intl.NumberFormat("fr-FR");
  const pourcent = x => `${francais.format(x)} %`;
  const accord = (n, un, plusieurs) => `${n} ${n > 1 ? plusieurs : un}`;
  const noms = lots => lots.length ? lots.map(lot => lot.id).join(", ") : "aucun";
  const etiquette = lot => lot.defaut ? "1 · défaut" : "0 · conforme";
  const action = alerte => alerte ? "signaler" : "laisser passer";
  let seuilAppris;

  function element(balise, contenu, classe) {
    const el = doc.createElement(balise);
    if (contenu !== undefined) el.textContent = contenu;
    if (classe) el.className = classe;
    return el;
  }
  function ligne(valeurs, ecart = false) {
    const tr = element("tr");
    valeurs.forEach((v, i) => {
      const cellule = element(i === 0 ? "th" : "td", v, ecart && i === valeurs.length - 1 ? "ecart" : "");
      if (i === 0) cellule.scope = "row";
      tr.append(cellule);
    });
    return tr;
  }
  function carte(titre, details) {
    const bloc = element("div", undefined, "card");
    bloc.append(element("h4", titre), ...details.map(t => element("p", t)));
    return bloc;
  }
  function afficherEssai() {
    const seuil = Number(chercher("seuil").value);
    chercher("train-lots").replaceChildren(...apprentissage.map(lot => {
      const alerte = signaler(lot, seuil);
      const erreur = Number(alerte) !== lot.defaut;
      return ligne([lot.id, pourcent(lot.retrait), etiquette(lot), action(alerte), erreur ? "erreur" : "correct"], erreur);
    }));
    const score = bilan(apprentissage, seuil);
    chercher("train-score").textContent = `Seuil essayé ${pourcent(seuil)} · ${accord(score.erreurs, "erreur", "erreurs")} sur ${apprentissage.length} lots.`;
  }
  function apprendre() {
    const {grille, meilleur} = choisirSeuil(apprentissage, candidats);
    seuilAppris = meilleur.seuil;
    const tete = element("th", "Seuil"); tete.scope = "row";
    const err = element("th", "Erreurs"); err.scope = "row";
    chercher("seuil-tete").replaceChildren(tete, ...grille.map(c => element("th", pourcent(c.seuil))));
    chercher("seuil-erreurs").replaceChildren(err, ...grille.map(c => element("td", c.erreurs)));
    chercher("retenu").textContent = `Seuil retenu : ${pourcent(seuilAppris)}. Il donne ${accord(meilleur.erreurs, "erreur", "erreurs")} sur les six lots d’apprentissage.`;
    chercher("entrainement").hidden = false;
    chercher("appliquer").setAttribute("aria-expanded", "true");
  }
  function afficherCouts() {
    const coutFN = Number(chercher("cout-fn").value);
    const coutFP = Number(chercher("cout-fp").value);
    const capacite = Number(chercher("capacite").value);
    const politiques = [["Règle métier", seuilMetier], ["Seuil appris", seuilAppris]];
    chercher("atelier-bilan").replaceChildren(...politiques.map(([nom, seuil]) => {
      const score = bilan(validation, seuil);
      const file = planifier(score.signales, capacite);
      const traites = file.controles.filter(lot => lot.defaut === 1).length;
      const cout = score.fn * coutFN + score.fp * coutFP;
      return carte(`${nom} · ${pourcent(seuil)}`, [
        `Coût des décisions : ${score.fn} × ${coutFN} + ${score.fp} × ${coutFP} = ${accord(cout, "point", "points")}.`,
        `Lots contrôlés à temps (dans l’ordre) : ${noms(file.controles)}.`,
        `Lots signalés en attente : ${noms(file.attente)}.`,
        `Défauts contrôlés à temps : ${traites}/${score.defauts}. Places libres : ${capacite - file.controles.length}.`,
      ]);
    }));
  }
  function revelerValidation() {
    chercher("appris-seuil").textContent = `Appris · ${pourcent(seuilAppris)}`;
    chercher("valid-lots").replaceChildren(...validation.map(lot => ligne([
      lot.id, pourcent(lot.retrait), etiquette(lot), action(signaler(lot, seuilMetier)), action(signaler(lot, seuilAppris)),
    ])));
    const politiques = [["Règle métier", seuilMetier], ["Seuil appris", seuilAppris]];
    chercher("scores").replaceChildren(...politiques.map(([nom, seuil]) => {
      const s = bilan(validation, seuil);
      return carte(`${nom} · ${pourcent(seuil)}`, [
        `Erreurs : ${s.erreurs}/${validation.length}. Lots signalés : ${s.signales.length}/${validation.length}.`,
        `Défauts signalés : ${s.detectes}/${s.defauts}. Fausses alertes : ${s.fp}. Défauts manqués : ${s.fn}.`,
      ]);
    }));
    afficherCouts();
    chercher("validation").hidden = false;
    chercher("valider").setAttribute("aria-expanded", "true");
    chercher("comparer").focus();
  }
  function essayerBorne() {
    const inclusive = chercher("comparateur").value === "inclusif";
    const essais = [299, 300, 301, null];
    const table = element("table");
    const entete = element("thead");
    const enonce = element("tr");
    for (const nom of ["Longueur", "Attendu", "Résultat", "Essai"]) {
      const th = element("th", nom); th.scope = "col"; enonce.append(th);
    }
    entete.append(enonce); table.append(entete);
    const corps = element("tbody");
    let reussis = 0;
    for (const x of essais) {
      const obtenu = decisionCoupe(x, inclusive), attendu = decisionCoupe(x, true);
      const ok = obtenu === attendu;
      if (ok) reussis++;
      corps.append(ligne([x === null ? "absente" : `${x} cm`, attendu, obtenu, ok ? "réussi" : "échec"], !ok));
    }
    table.append(corps);
    const defilement = element("div", undefined, "table-wrap");
    defilement.tabIndex = 0; defilement.setAttribute("role", "region");
    defilement.setAttribute("aria-label", "Résultats des quatre essais"); defilement.append(table);
    const explication = inclusive ? "L’égalité à 300 cm est acceptée. Une mesure absente reste à mesurer." : "À exactement 300 cm, le test strict refuse à tort la coupe. En Python, >= inclut l’égalité.";
    chercher("retour-borne").replaceChildren(element("p", `${reussis}/4 essais réussis. ${explication}`, "result"), defilement);
  }
  chercher("seuil").addEventListener("change", afficherEssai);
  chercher("appliquer").addEventListener("click", apprendre);
  chercher("valider").addEventListener("click", revelerValidation);
  for (const id of ["cout-fn", "cout-fp", "capacite"]) chercher(id).addEventListener("change", afficherCouts);
  chercher("essayer-borne").addEventListener("click", essayerBorne);
  chercher("comparateur").addEventListener("change", () => chercher("retour-borne").replaceChildren());
  afficherEssai();
}

if (typeof document !== "undefined") ouvrirAtelier(document);
if (typeof module !== "undefined" && module.exports) {
  module.exports = {apprentissage, validation, candidats, signaler, bilan, choisirSeuil, planifier, decisionCoupe};
}
