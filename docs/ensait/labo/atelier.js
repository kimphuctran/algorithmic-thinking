"use strict";

const byId = id => document.getElementById(id);
const showNumber = (n, digits = 2) => n.toLocaleString("fr-FR", {maximumFractionDigits: digits});
const catalogue = [
  [104, "Voile écru", "#e7d8b7"], [108, "Popeline sauge", "#98aa91"],
  [115, "Jersey corail", "#d88b78"], [126, "Twill ardoise", "#758390"],
  [133, "Molleton sable", "#c5ac8b"], [147, "Satin prune", "#89566d"],
  [152, "Denim indigo", "#486382"], [168, "Lin naturel", "#bbaf85"]
];
const lots = [
  ["A", "Doublure satin", 42, 12], ["B", "Tulle souple", 44, 16],
  ["C", "Polaire fine", 48, 14], ["D", "Taffetas", 68, 36],
  ["E", "Maille sport", 72, 40], ["F", "Sergé", 76, 38]
];
const ventes = [18, 20, 22, 24, 23, 25, 27, 26];

function table(headers, rows) {
  const tab = document.createElement("table");
  const head = tab.createTHead().insertRow();
  for (const title of headers) {
    const th = document.createElement("th");
    th.scope = "col";
    th.textContent = title;
    head.append(th);
  }
  const body = tab.createTBody();
  for (const values of rows) {
    const row = body.insertRow();
    for (const value of values) row.insertCell().textContent = value;
  }
  return tab;
}

function tracesRecherche(cible) {
  const lineaire = [], dichotomique = [];
  for (const [ref] of catalogue) {
    lineaire.push(ref);
    if (ref === cible) break;
  }
  let gauche = 0, droite = catalogue.length - 1;
  while (gauche <= droite) {
    const milieu = Math.floor((gauche + droite) / 2);
    const ref = catalogue[milieu][0];
    dichotomique.push(ref);
    if (ref === cible) break;
    if (ref < cible) gauche = milieu + 1;
    else droite = milieu - 1;
  }
  return [lineaire, dichotomique];
}

function afficherRecherche() {
  const cible = byId("cible").valueAsNumber;
  const indice = catalogue.findIndex(([ref]) => ref === cible);
  byId("sresult").textContent = indice < 0 ? "Référence " + cible + " absente du catalogue."
    : cible + " · " + catalogue[indice][1] + " · position " + indice + " (la première position vaut 0).";
  const fiches = catalogue.map(([ref, nom, couleur]) => {
    const box = document.createElement("div");
    box.className = "swatch" + (ref === cible ? " hit" : "");
    const chip = document.createElement("span");
    chip.className = "chip";
    chip.style.backgroundColor = couleur;
    const label = document.createElement("b");
    label.textContent = ref;
    const name = document.createElement("small");
    name.textContent = nom;
    box.append(chip, label, name);
    return box;
  });
  byId("catalogue").replaceChildren(...fiches);
  const traces = tracesRecherche(cible);
  byId("straces").replaceChildren(...traces.map((trace, j) => {
    const box = document.createElement("div");
    box.className = "trace";
    const title = document.createElement("strong");
    title.textContent = ["Linéaire", "Dichotomique"][j] + " · " + trace.length + " lecture" + (trace.length > 1 ? "s" : "");
    const track = document.createElement("span");
    track.className = "track";
    track.textContent = trace.join(" → ");
    box.append(title, track);
    return box;
  }));
}

byId("searchform").addEventListener("submit", e => {
  e.preventDefault();
  afficherRecherche();
});

const axes = [2, 3].map(col => {
  const values = lots.map(lot => lot[col]);
  return [Math.min(...values), Math.max(...values)];
});
const pts = lots.map(lot => axes.map(([min, max], i) => max > min ? (lot[i + 2] - min) / (max - min) : 0));
const squareDistance = (p, q) => (p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2;
const mean = a => a.reduce((s, v) => s + v, 0) / a.length;
let tours = [], actuel = 0;

function groupements(g1, g2) {
  let centres = [pts[g1], pts[g2]], precedent = null;
  const calcul = [];
  while (true) {
    const groupes = pts.map(p => squareDistance(p, centres[0]) <= squareDistance(p, centres[1]) ? 0 : 1);
    const nouveaux = centres.map((centre, g) => {
      const membres = pts.filter((_, i) => groupes[i] === g);
      return membres.length ? [0, 1].map(c => mean(membres.map(p => p[c]))) : centre;
    });
    const dispersion = pts.reduce((s, p, i) => s + squareDistance(p, nouveaux[groupes[i]]), 0);
    calcul.push({groupes, centres: nouveaux, dispersion});
    if (precedent && precedent.every((g, i) => g === groupes[i])) return calcul;
    precedent = groupes;
    centres = nouveaux;
  }
}

function nuage({groupes, centres}) {
  const canvas = byId("scatter"), ctx = canvas.getContext("2d");
  const w = canvas.width, h = canvas.height, left = 64, top = 29, right = 18, bottom = 48;
  const x = v => left + (v - 38) / 42 * (w - left - right);
  const y = v => h - bottom - (v - 8) / 36 * (h - top - bottom);
  const colours = ["#006558", "#a3432f"];
  ctx.clearRect(0, 0, w, h);
  ctx.font = "14px sans-serif";
  ctx.fillStyle = "#324b49"; ctx.textAlign = "left";
  ctx.fillText("Polyester vierge (kg/100 kg)", 14, 18);
  for (const tick of [10, 20, 30, 40]) {
    ctx.strokeStyle = "#d8dcd4"; ctx.beginPath(); ctx.moveTo(left, y(tick)); ctx.lineTo(w - right, y(tick)); ctx.stroke();
    ctx.fillStyle = "#405955"; ctx.textAlign = "right"; ctx.fillText(tick, left - 7, y(tick) + 4);
  }
  for (const tick of [40, 50, 60, 70, 80]) {
    ctx.fillStyle = "#405955"; ctx.textAlign = "center"; ctx.fillText(tick, x(tick), h - bottom + 19);
  }
  ctx.fillText("Eau (L/kg)", w / 2, h - 6);
  lots.forEach(([id, , eau, plastique], i) => {
    const px=x(eau), py=y(plastique), g=groupes[i];
    ctx.fillStyle = colours[g]; ctx.beginPath();
    if (g === 0) ctx.arc(px, py, 5, 0, 2 * Math.PI);
    else {ctx.moveTo(px, py - 7); ctx.lineTo(px + 7, py); ctx.lineTo(px, py + 7); ctx.lineTo(px - 7, py); ctx.closePath();}
    ctx.fill(); ctx.textAlign = "left"; ctx.fillText(id, px + 8, py - 4);
  });
  for (const [g, point] of centres.entries()) {
    const [eau, plastique] = point.map((v, i) => axes[i][0] + v * (axes[i][1] - axes[i][0]));
    const px = x(eau), py = y(plastique);
    ctx.strokeStyle = colours[g]; ctx.lineWidth = 2; ctx.beginPath();
    ctx.moveTo(px - 5, py - 5); ctx.lineTo(px + 5, py + 5); ctx.moveTo(px + 5, py - 5); ctx.lineTo(px - 5, py + 5); ctx.stroke();
  }
  ctx.lineWidth = 1;
}

function afficherTour() {
  const t = tours[actuel];
  byId("cstate").textContent = "Tour " + (actuel + 1) + " sur " + tours.length + " · dispersion " + showNumber(t.dispersion, 5) +
    (actuel === tours.length - 1 ? " · affectations stables." : " · centres recalculés.");
  byId("prev").disabled = actuel === 0;
  byId("next").disabled = actuel === tours.length - 1;
  byId("ctable").replaceChildren(table(["Lot", "Eau (L/kg)", "Vierge (kg/100 kg)", "Groupe"], lots.map(([id,,eau,virge], i) => [id, eau, virge, t.groupes[i] + 1])));
  nuage(t);
}
for (const name of ["seed1", "seed2"]) {
  lots.forEach(([id, nom], i) => byId(name).add(new Option(id + " · " + nom, String(i))));
}
byId("seed2").value = "5";
function lancerGroupes() {
  const g1 = Number(byId("seed1").value), g2 = Number(byId("seed2").value);
  if (g1 === g2) {
    byId("cerror").textContent = "Choisissez deux lots de départ différents. Le tableau conserve le dernier calcul valide.";
    return;
  }
  byId("cerror").textContent = "";
  tours = groupements(g1, g2);
  actuel = 0;
  afficherTour();
}
byId("clusterform").addEventListener("submit", e => {e.preventDefault(); lancerGroupes();});
byId("prev").addEventListener("click", () => {if (actuel > 0) {actuel--; afficherTour();}});
byId("next").addEventListener("click", () => {if (actuel < tours.length - 1) {actuel++; afficherTour();}});

function afficherCommande() {
  const k = Number(byId("win").value), stock = byId("stock").valueAsNumber, reserve = byId("reserve").valueAsNumber;
  const rows = ventes.slice(4).map((vente, j) => {
    const i = j + 4, derniere = ventes[i - 1], moyenne = mean(ventes.slice(i - k, i));
    return [i + 1, vente, derniere, Math.abs(vente - derniere), moyenne, Math.abs(vente - moyenne)];
  });
  const errors = [3, 5].map(i => mean(rows.map(r => r[i])));
  const utiliserDerniere = errors[0] <= errors[1];
  const futur = utiliserDerniere ? ventes[ventes.length - 1] : mean(ventes.slice(-k));
  const besoin = Math.max(0, futur + reserve - stock), colis = Math.ceil(besoin / 6);
  byId("oresult").textContent = "Semaine 9 · prévision " + showNumber(futur) + " pièces · besoin net " + showNumber(besoin) +
    " · commande " + colis + " colis de 6, soit " + colis * 6 + " pièces.";
  byId("otable").replaceChildren(table(["Semaine","Ventes","Dernière vente","Écart absolu","Moyenne sur " + k,"Écart absolu"], rows.map(r => r.map(v => showNumber(v)))));
  byId("omethod").textContent = "Erreurs moyennes absolues : " + showNumber(errors[0], 3) + " pièce(s) pour la dernière vente et " +
    showNumber(errors[1], 3) + " pour la moyenne mobile. Méthode retenue : " + (utiliserDerniere ? "dernière vente connue." : "moyenne mobile.");
}
byId("orderform").addEventListener("submit", e => {e.preventDefault(); afficherCommande();});
byId("sales").replaceChildren(...ventes.map((n, i) => {
  const box = document.createElement("div"); box.className = "bar";
  const label = document.createElement("b"); label.textContent = n;
  const bar = document.createElement("i"); bar.style.height = (n / 30 * 66) + "px";
  const week = document.createElement("small"); week.textContent = "S" + (i + 1);
  box.setAttribute("aria-label", "Semaine " + (i + 1) + " : " + n + " pièces");
  box.append(label, bar, week); return box;
}));

const tabs = Array.from(document.querySelectorAll('[role="tab"]'));
function choisir(id, focus = false) {
  const target = tabs.find(tab => tab.getAttribute("aria-controls") === id) || tabs[0];
  for (const tab of tabs) {
    const active = tab === target;
    tab.setAttribute("aria-selected", String(active));
    tab.tabIndex = active ? 0 : -1;
    byId(tab.getAttribute("aria-controls")).hidden = !active;
  }
  if (focus) target.focus();
}
for (const [i, tab] of tabs.entries()) {
  tab.addEventListener("click", () => {
    const id = tab.getAttribute("aria-controls");
    choisir(id);
    history.replaceState(null, "", "#" + id);
  });
  tab.addEventListener("keydown", e => {
    const positions = {ArrowLeft: (i + 2) % 3, ArrowRight: (i + 1) % 3, Home: 0, End: 2};
    if (Object.hasOwn(positions, e.key)) {
      e.preventDefault();
      const next = tabs[positions[e.key]], id = next.getAttribute("aria-controls");
      choisir(id, true); history.replaceState(null, "", "#" + id);
    }
  });
}
window.addEventListener("hashchange", () => choisir(location.hash.slice(1)));
afficherRecherche();
lancerGroupes();
afficherCommande();
choisir(location.hash.slice(1));
