"use strict";

const mailles = {
  interlock: {charge: 120, retrait: 104},
  cote: {charge: 135, retrait: 103},
};

function cycle(charge, retrait) {
  if (!Number.isInteger(charge) || !Number.isInteger(retrait) ||
      charge < 100 || charge > 200 || retrait < 100 || retrait > charge) {
    throw new Error("Pour ce cycle simulé, choisissez une longueur sous charge de 100 à 200 mm et une longueur après retrait comprise entre 100 mm et la longueur sous charge.");
  }
  const initiale = 100;
  const extension = charge - initiale;
  return {
    allongement: 100 * extension / initiale,
    residuel: 100 * (retrait - initiale) / initiale,
    recuperation: extension === 0 ? null : 100 * (charge - retrait) / extension,
    action: retrait <= 105 ? "retenir" : "revoir",
  };
}

function ruban(lecture) {
  if (lecture === null) return {variation: null, action: "remesurer"};
  if (!Number.isFinite(lecture) || lecture < 0) throw new Error("Choisissez une lecture de résistance valide.");
  const variation = 100 * (lecture - 100) / 100;
  if (lecture === 0) return {variation, action: "connexion"};
  return {variation, action: variation >= 15 ? "remesurer" : "consigner"};
}

function commander(prevision, stock, reserve) {
  if (!Number.isFinite(prevision) || !Number.isInteger(stock) || !Number.isInteger(reserve) ||
      prevision < 0 || stock < 0 || reserve < 0) throw new Error("Indiquez un stock et une réserve entiers positifs ou nuls, et une prévision positive ou nulle.");
  const besoin = Math.max(0, prevision + reserve - stock);
  const colis = Math.ceil(besoin / 6);
  return {besoin, colis, pieces: colis * 6};
}

function ouvrirStudio(doc) {
  const champ = id => doc.getElementById(id);
  const form = champ("studio");
  const result = champ("output");
  const fr = value => new Intl.NumberFormat("fr-FR", {maximumFractionDigits: 2}).format(value);
  function elt(tag, text, cls = "") {
    const node = doc.createElement(tag);
    node.textContent = text;
    if (cls) node.className = cls;
    return node;
  }
  function attente() {
    result.replaceChildren(elt("h2", "Résultats de l’essai"), elt("p", "Préparez vos prévisions, puis calculez les trois résultats."));
  }
  function comparison(valeur, reponse) {
    if (valeur === "") return "";
    return String(valeur) === String(reponse) ? "Votre prévision est confirmée." : "Votre prévision diffère. Reprenez le calcul avec ces entrées.";
  }
  function fiche(titre, lignes, retour) {
    const carte = doc.createElement("article");
    carte.append(elt("h3", titre));
    for (const ligne of lignes) carte.append(elt("p", ligne));
    if (retour) carte.append(elt("p", retour, "answer"));
    return carte;
  }
  champ("knit").addEventListener("change", () => {
    const maille = mailles[champ("knit").value];
    if (maille) { champ("loaded").value = maille.charge; champ("after").value = maille.retrait; }
    attente();
  });
  for (const id of ["loaded", "after"]) {
    champ(id).addEventListener("input", () => { champ("knit").value = "libre"; });
  }
  form.addEventListener("input", attente);
  form.addEventListener("reset", attente);
  form.addEventListener("submit", evt => {
    evt.preventDefault();
    let materiau, capteur, ordre;
    const charge=champ("loaded").valueAsNumber, retrait=champ("after").valueAsNumber;
    const lecture=champ("reading").value === "absent" ? null : Number(champ("reading").value);
    const prevision=champ("forecast").valueAsNumber, stock=champ("inventory").valueAsNumber, reserve=champ("buffer").valueAsNumber;
    try {
      materiau=cycle(charge,retrait); capteur=ruban(lecture); ordre=commander(prevision,stock,reserve);
    } catch (error) {result.replaceChildren(elt("h2","Vérifier la fiche"),elt("p",error.message)); return;}
    const grille=doc.createElement("div");
    grille.className="studio-steps";
    const rec = materiau.recuperation === null
      ? "Sans allongement sous charge, la fraction récupérée est indéfinie."
      : `Récupération de l’allongement : (${charge} − ${retrait}) / (${charge} − 100) × 100 = ${fr(materiau.recuperation)} %.`;
    grille.append(fiche("Reprise de la maille", [
      `Allongement sous charge : (${charge} − 100) / 100 × 100 = ${fr(materiau.allongement)} %.`,
      `Allongement résiduel : (${retrait} − 100) / 100 × 100 = ${fr(materiau.residuel)} %.`,rec,
      materiau.action === "retenir" ? "Le retour entre dans la limite de 5 % : retenir cet essai pour le prototype." : "Le résiduel dépasse 5 % : revoir le choix matière ou le réglage avant un nouvel essai."
    ],comparison(champ("p-material").value,materiau.action)));
    const paragraphes=[];
    if (lecture === null) paragraphes.push("Le relevé manque. La variation est inconnue ; remesurer le ruban.");
    else {
      paragraphes.push(`Variation relative : (${lecture} − 100) / 100 × 100 = ${fr(capteur.variation)} %.`);
      if (capteur.action === "connexion") paragraphes.push("L’instrument a affiché 0 Ω. Vérifier la connexion et refaire la mesure avant d’attribuer cette valeur au ruban.");
      else if (capteur.action === "remesurer") paragraphes.push("La hausse atteint le seuil pédagogique de 15 %. Remesurer avec les contacts contrôlés.");
      else paragraphes.push("La hausse reste inférieure à 15 %. Consigner la lecture et les conditions du cycle.");
    }
    grille.append(fiche("Lecture sur mannequin",paragraphes,comparison(champ("p-sensor").value,capteur.action)));
    grille.append(fiche("Bon de réassort",[
      `Besoin net : maximum entre 0 et (${fr(prevision)} + ${reserve} − ${stock}). On obtient ${fr(ordre.besoin)} pièces.`,
      `Colis de 6 : arrondir ${fr(ordre.besoin)} / 6 à l’entier supérieur, soit ${ordre.colis} colis.`,
      `Commande : ${ordre.colis} × 6 = ${ordre.pieces} pièces.`
    ],comparison(champ("p-order").value,ordre.pieces)));
    result.replaceChildren(elt("h2","Résultats de l’essai"),grille);
  });
}

if (typeof document !== "undefined") ouvrirStudio(document);
if (typeof module !== "undefined" && module.exports) module.exports = {cycle, ruban, commander};
