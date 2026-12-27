/* Le rang et le fil commencent à zéro. Un point haut montre le fil de chaîne. */
(() => {
  const panel = document.querySelector("#weave");
  const label = document.querySelector("#armure-name");
  const detail = document.querySelector("#armure-detail");
  const buttons = Array.from(document.querySelectorAll("button[data-weave]"));
  const motifs = {
    serge: {
      nom: "Sergé 2/2",
      texte: "La chaîne passe sur deux fils de trame, puis sous deux. Le motif se décale d’un fil à chaque rang.",
      chaineDessus: (rang, fil) => (fil - rang + 20) % 4 < 2,
    },
    toile: {
      nom: "Toile 1/1",
      texte: "La chaîne passe sur un fil de trame, puis sous le suivant. Au rang suivant, les positions s’inversent.",
      chaineDessus: (rang, fil) => (fil + rang) % 2 === 0,
    },
  };
  function afficher(nom) {
    const motif = motifs[nom];
    const tissu = document.createDocumentFragment();
    for (let rang = 0; rang < 19; rang++) {
      for (let fil = 0; fil < 30; fil++) {
        const croisement = document.createElement("span");
        if (motif.chaineDessus(rang, fil)) croisement.className = "warp";
        tissu.append(croisement);
      }
    }
    panel.replaceChildren(tissu);
    buttons.forEach(button => button.setAttribute("aria-pressed", String(button.dataset.weave === nom)));
    label.textContent = motif.nom;
    detail.textContent = motif.texte;
  }
  buttons.forEach(button => button.addEventListener("click", () => afficher(button.dataset.weave)));
  afficher("serge");
})();
