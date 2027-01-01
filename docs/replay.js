/* Appendix D. Keep student work in memory for the lifetime of the page. */
(() => {
  "use strict";

  const root = document.getElementById("audit");
  const cards = window.CARDS;
  const steps = [
    ["Think", "What result do you predict by hand?"],
    ["Request", "What change would you ask for?"],
    ["Analyse", "Where could the proposal first disagree with the rule?"],
    ["Check / STOP", "Which test did you run? What did you observe?"],
    ["Explain", "Give your verdict. What must wait, and who decides?"]
  ];
  const drafts = cards.map(() => ({ notes: steps.map(() => ""), revealed: false }));
  let index = 0;

  root.innerHTML = `
    <div class="audit-head">
      <div>
        <p class="audit-eyebrow">Appendix D · ${cards.length} cases</p>
        <h2>Audit a proposal</h2>
      </div>
      <div class="audit-picker">
        <button type="button" aria-label="Previous case">←</button>
        <select aria-label="Choose an audit case"></select>
        <button type="button" aria-label="Next case">→</button>
      </div>
    </div>
    <p class="audit-lead">Work out the answer using the sample records. Then uncover a classmate’s fictional proposal and try to find a counterexample.</p>
    
<div class="lab-brief">
<div lang="en"><div class="lab-step"><span class="lab-label">Purpose</span>Find the first point where a proposal violates a rule.</div><div class="lab-step"><span class="lab-label">Practical objective</span>Write a prediction before revealing the proposal. Test one boundary case.</div><div class="lab-step"><span class="lab-label">Why it matters</span>A single counterexample can justify pausing a decision and asking for review.</div></div>
<div lang="fr"><div class="lab-step"><span class="lab-label">But</span>Repérer la première étape où une proposition enfreint une règle.</div><div class="lab-step"><span class="lab-label">Objectif pratique</span>Écrivez votre prédiction avant de dévoiler la proposition. Testez un cas limite.</div><div class="lab-step"><span class="lab-label">Enjeu</span>Un seul contre-exemple peut justifier de suspendre la décision pour réexamen.</div></div>
<div lang="nl"><div class="lab-step"><span class="lab-label">Doel</span>Zoek de eerste stap waarop een voorstel een regel schendt.</div><div class="lab-step"><span class="lab-label">Leerdoel</span>Noteer je voorspelling vóór je het voorstel bekijkt. Test één grensgeval.</div><div class="lab-step"><span class="lab-label">Waarom dit telt</span>Eén tegenvoorbeeld kan volstaan om de beslissing uit te stellen en een beoordeling te vragen.</div></div>
<div lang="vi"><div class="lab-step"><span class="lab-label">Mục đích</span>Tìm bước đầu tiên khiến đề xuất vi phạm quy tắc.</div><div class="lab-step"><span class="lab-label">Mục tiêu thực hành</span>Ghi dự đoán trước khi mở đề xuất. Kiểm tra một trường hợp biên.</div><div class="lab-step"><span class="lab-label">Ý nghĩa</span>Một phản ví dụ có thể là căn cứ để tạm dừng quyết định và yêu cầu xem xét lại.</div></div>
</div>
<div class="audit-sheet">
      <div class="audit-problem">
        <p class="audit-eyebrow" id="audit-count"></p>
        <h3 id="audit-title" aria-live="polite"></h3>
        <p id="audit-role"></p>
        <p id="audit-rule"></p>
        <div id="audit-rows"></div>
        <div id="audit-predict"></div>
      </div>
      <div class="audit-notes">
        <div class="audit-disclosure">
          <button type="button" aria-controls="audit-claim" aria-expanded="false">
            <span>Reveal proposal and test</span><span aria-hidden="true">+</span>
          </button>
          <div id="audit-claim" hidden>
            <p class="audit-eyebrow">Claim to question</p>
            <blockquote></blockquote>
            <p class="audit-eyebrow">Independent test</p>
            <p id="audit-test"></p>
            <p class="audit-eyebrow">What to submit</p>
            <p id="audit-task"></p>
          </div>
        </div>
        <div id="audit-rest"></div>
        <div class="audit-save">
          <button type="button">Download TRACE ↓</button>
          <p>Save this case as Markdown. Notes stay in this tab until you reload or leave.</p>
        </div>
      </div>
    </div>`;

  const find = selector => root.querySelector(selector);
  const picker = find("select");
  const [back, next] = root.querySelectorAll(".audit-picker button");
  const reveal = find(".audit-disclosure button");
  const claim = find("#audit-claim");
  const rows = find("#audit-rows");

  function add(parent, tag, content) {
    const node = document.createElement(tag);
    node.textContent = content;
    parent.append(node);
    return node;
  }

  cards.forEach((card, i) => {
    const name = card.id === "CAPSTONE" ? "Capstone" : "Lab " + card.id.slice(-2);
    picker.add(new Option(name + " · " + card.title, i));
  });

  const fields = steps.map(([name, prompt], i) => {
    const label = add(find(i ? "#audit-rest" : "#audit-predict"), "label", "");
    add(label, "strong", name);
    add(label, "span", prompt);
    const field = add(label, "textarea", "");
    field.rows = 2;
    field.autocomplete = "off";
    field.addEventListener("input", () => { drafts[index].notes[i] = field.value; });
    return field;
  });

  function showTable(title, columns, records) {
    const holder = add(rows, "div", "");
    holder.className = "audit-data";
    holder.tabIndex = 0;
    holder.setAttribute("role", "region");
    holder.setAttribute("aria-label", title);
    const table = add(holder, "table", "");
    add(table, "caption", title);
    const head = table.createTHead().insertRow();
    columns.forEach(col => { add(head, "th", col).scope = "col"; });
    const body = table.createTBody();
    for (const record of records) {
      const row = body.insertRow();
      for (const field of record) {
        const cell = row.insertCell();
        cell.textContent = field === null ? "unknown" : String(field);
        if (field === null) cell.className = "audit-unknown";
      }
    }
  }

  function showData(data) {
    rows.replaceChildren();
    // Two cases use named columns or linked tables instead of a single record set.
    if (data.fields) {
      showTable("Scoring inputs", ["Input", "State", "Transfer"],
        data.fields.map((name, i) => [name, data.state[i], data.transfer_state[i]]));
    } else if (data.parcels) {
      showTable("Parcels", data.parcel_columns, data.parcels);
      showTable("Reports", data.report_columns, data.reports);
      showTable("Late report", data.report_columns, [data.late_report]);
    } else if (data.history) {
      showTable("History", data.columns, data.history);
      showTable("Later events", data.columns, data.later);
    } else if (data.rows) {
      showTable("Sample records", data.columns, data.rows);
    }
    const keys = ["snapshot", "queries", "cutoff", "cutoffs", "thresholds",
      "threshold", "capacity", "window_size", "hypothetical_hold_edit_cost"];
    const parameters = keys.filter(key => key in data);
    if (!parameters.length) return;
    const dl = add(rows, "dl", "");
    for (const key of parameters) {
      const value = data[key];
      add(dl, "dt", key.replaceAll("_", " "));
      add(dl, "dd", Array.isArray(value) ? value.join(", ") : String(value));
    }
  }

  function showClaim() {
    const open = drafts[index].revealed;
    claim.hidden = !open;
    reveal.setAttribute("aria-expanded", String(open));
    reveal.firstElementChild.textContent = open ? "Hide proposal and test" : "Reveal proposal and test";
    reveal.lastElementChild.textContent = open ? "−" : "+";
  }

  function select(i) {
    if (!cards[i]) return;
    index = i;
    const card = cards[i];
    picker.selectedIndex = i;
    back.disabled = i === 0;
    next.disabled = i === cards.length - 1;
    find("#audit-count").textContent = card.id.replace("-", " ") + "  /  " + (i + 1) + " of " + cards.length;
    find("#audit-title").textContent = card.title;
    find("#audit-role").textContent = card.role_cutoff;
    find("#audit-rule").textContent = card.contract;
    showData(card.fixture);
    find("blockquote").textContent = card.proposal;
    find("#audit-test").textContent = card.independent_test;
    find("#audit-task").textContent = card.deliverable;
    fields.forEach((field, j) => { field.value = drafts[i].notes[j]; });
    showClaim();
  }

  function download() {
    const card = cards[index];
    const draft = drafts[index];
    const t = window.labTranslate || (value => value);
    const parts = [
      "# " + card.id + " · " + t(card.title),
      t("Algorithmic Thinking in the Age of Generative AI · Appendix D · Kim Phuc Tran"),
      t(card.role_cutoff), "## " + t("Rule"), t(card.contract), "## " + t("Sample records"),
      "```json\n" + JSON.stringify(card.fixture, null, 2) + "\n```"
    ];
    steps.forEach(([name, prompt], i) => {
      if (i === 1 && draft.revealed) {
        parts.push("## " + t("Proposal under review"), t(card.proposal),
          "## " + t("Independent test"), t(card.independent_test), "## " + t("What to submit"), t(card.deliverable));
      }
      parts.push("## " + t(name), t(prompt), draft.notes[i].trim() || "_" + t("Pending") + "_");
    });
    const file = new Blob([parts.join("\n\n") + "\n"], { type: "text/markdown;charset=utf-8" });
    const link = document.createElement("a");
    link.href = URL.createObjectURL(file);
    link.download = "TRACE-" + card.id + ".md";
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(link.href), 30000);
  }

  picker.addEventListener("change", () => select(picker.selectedIndex));
  back.addEventListener("click", () => select(index - 1));
  next.addEventListener("click", () => select(index + 1));
  reveal.addEventListener("click", () => {
    drafts[index].revealed = !drafts[index].revealed;
    showClaim();
  });
  find(".audit-save button").addEventListener("click", download);
  select(0);
})();
