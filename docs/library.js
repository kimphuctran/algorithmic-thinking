// The notebook files in labs/ are the source of the experiments.
// Chapters 1 and 12 share the opening loop and revisit its consequences.
(() => {
  "use strict";
  const entries = [
    ["First_Steps", [1, 12], "First steps in Python", "Two queues have the same minimum length. Which comparison keeps the first counter?", "loops cafeteria conditions chips semiconductor automotive avionics test stations"],
    ["Lab_01", [2], "Counting damaged units", "Two inspectors read the same orders. Why do their damage rates differ?", "denominator ratios coverage"],
    ["Design_1_Routes", [2, 4], "Routes and tickets", "You reach the same stop twice. What changes if you still hold a ticket?", "state shortest paths critical path graph network"],
    ["Lab_02", [3], "Approval under pressure", "Can an urgent request slip past an approval check if one bracket moves?", "boolean logic contract"],
    ["Design_2_Structures", [3], "When keys collide", "Delete the middle key in a chain of collisions. Can you still find the last one?", "hash tables probing heaps distinct counts"],
    ["Lab_03", [4], "Choosing the jobs", "When can taking fewer jobs on the same bench earn more points?", "scheduling greedy objectives intervals"],
    ["Design_3_Packing", [4, 5], "Packing a rucksack", "You know the best score for seven kilograms. How can you recover the instruments?", "knapsack dynamic programming edit distance approximation"],
    ["Scheduling", [4], "One bench, two objectives", "Which jobs fit together if one can start the instant another ends?", "intervals greedy"],
    ["Lab_04", [5], "What does a search cost?", "Can a faster lookup preserve repeated requests and their original order?", "index scan complexity comparisons"],
    ["Design_4_Scale", [5], "Selection at scale", "Each block keeps its 64 smallest entries. Can you recover the smallest 64 overall?", "top k streaming heap memory cache parallel"],
    ["Lab_05", [6], "Learning with late labels", "Which labels could you have used to fit a threshold at minute eight?", "data leakage statistical learning cutoff"],
    ["GenAI_1_Tokens", [6], "Tokens and attention", "How would a tokenizer trained on chip verification labels split a new query for a timing slip?", "BPE WordPiece transformer generative AI tokenization search index"],
    ["Lab_06", [7], "From flags to reviews", "How many errors will the team catch if it can review only the first few flags?", "capacity Brier score recall calibration evaluation"],
    ["Lab_07", [8], "An explanation you can act on", "Which of the changes suggested by the score can a person actually make?", "explainable AI recourse permissions human control"],
    ["Lab_08", [9], "Dispatch at minute 60", "Which parcel gets the only review slot if a report arrives after the decision?", "late data receipt replay"],
    ["Design_5_Retrieval", [9], "Searching a layered graph", "How many missing neighbours reappear when you widen the search, and at what cost?", "HNSW recall retrieval passage coverage"],
    ["Design_6_Decoding", [9], "Decoding a token path", "Can a checker favour a different answer even when the probabilities stay fixed?", "beam tree search attention generative AI reward"],
    ["GenAI_2_Retrieval", [9], "A manual and a draft", "Which manual should the system retrieve before it samples the next token?", "sampling generative AI retrieval"],
    ["Vision_Agent", [9], "Two scans left", "Which missing pixel would you read first to test whether four bright pixels connect?", "image vision agent"],
    ["Library_Desk", [9], "The camera loan", "Which library rule settles a request to borrow a camera for seven more days?", "retrieval budget evidence"],
    ["Gemini_Colab", [9], "A queue with Gemini", "Does the code stop the clock when service starts or when it ends?", "waiting times Colab generative AI assistant"],
    ["Lab_09", [10], "From orders to invoices", "Which mandatory request must go first even when an optional one is due sooner?", "transfer priority decisions validity"],
    ["Transfer", [10], "Moving a rule between sectors", "What happens when the same field means something different in a new setting?", "transfer assumptions"],
    ["Transfer_2", [10], "Wafer images and engineering training", "Did the wafer image lose contrast, or did the camera shift by one pixel?", "chips optical inspection engineering invitations training calibration semiconductor automotive avionics"],
    ["Lab_10", [11], "Pausing a service", "After a bad run, how much evidence would you need before restarting?", "deployment monitoring rollback"],
    ["Streams", [11], "Two museum doors", "Can you tell whether twelve visitors entered before both counters have reported?", "streaming late events bounds"]
  ];

  const books = entries.map(([file, chapters, title, question, keywords]) => {
    const [prefix, number] = file.split("_");
    const kind = prefix === "Lab" ? "Labs" : prefix === "Design" ? "Design" : "Workshops";
    const tag = kind === "Workshops" ? "Workshop" : prefix + " " + number;
    const search = [file, tag, title, question, keywords, ...chapters.map(c => "chapter " + c)].join(" ").toLowerCase();
    return { file, chapters, title, question, kind, tag, search };
  });

  const el = id => document.getElementById(id);
  const catalog = el("catalog"), query = el("query"), chapter = el("chapter");
  const expand = el("expand"), kinds = el("kinds");
  const key = "algorithmic-thinking:completed:v1";
  let selected = "All", expanded = false;
  const initial = 6;
  const completed = new Set();

  function memoryOnly() {
    el("saveNote").textContent = "Ticks are kept only until this page closes or reloads. Each notebook uses synthetic data and the Python standard library. The chat prompts are optional.";
  }
  try {
    const saved = JSON.parse(localStorage.getItem(key) || "[]");
    if (Array.isArray(saved)) {
      for (const book of books) if (saved.includes(book.file)) completed.add(book.file);
    }
  } catch {
    memoryOnly();
  }

  function progress() {
    el("progress").textContent = completed.size + " of " + books.length + " completed";
  }

  function node(tag, text, className) {
    const element = document.createElement(tag);
    if (text) element.textContent = text;
    if (className) element.className = className;
    return element;
  }

  function card(book) {
    const article = node("article", "", "notebook");
    const head = node("div", "", "card-head");
    const label = node("label");
    const tick = node("input");
    tick.type = "checkbox";
    tick.checked = completed.has(book.file);
    tick.setAttribute("aria-label", "Done · " + book.title);
    tick.addEventListener("change", () => {
      if (tick.checked) completed.add(book.file);
      else completed.delete(book.file);
      progress();
      try { localStorage.setItem(key, JSON.stringify([...completed])); }
      catch { memoryOnly(); }
    });
    label.append(tick, "Done");
    head.append(node("span", book.tag + " · Ch. " + book.chapters.join(" & ")), label);
    const actions = node("div", "", "card-actions");
    const path = "kimphuctran/algorithmic-thinking/blob/master/labs/" + book.file + ".ipynb";
    for (const [label, base] of [["Open in Colab", "https://colab.research.google.com/github/"], ["GitHub", "https://github.com/"]]) {
      const link = node("a", label + " ");
      const arrow = node("i", "", "out");
      arrow.setAttribute("aria-hidden", "true");
      link.append(arrow);
      link.href = base + path;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      link.setAttribute("aria-label", label + " · " + book.title + " (new tab)");
      actions.append(link);
    }
    article.append(head, node("h3", book.title), node("p", book.question), actions);
    return article;
  }

  function render() {
    const terms = query.value.toLowerCase().trim().split(/\s+/);
    const matches = books.filter(book =>
      (selected === "All" || selected === book.kind) &&
      (!chapter.value || book.chapters.includes(Number(chapter.value))) &&
      terms.every(term => book.search.includes(term) ||
        [book.title,book.question].some(text => (window.labTranslate?.(text) || text).toLowerCase().includes(term)))
    );
    for (const button of kinds.children) {
      button.setAttribute("aria-pressed", String(button.dataset.kind === selected));
    }
    const shown = expanded ? matches : matches.slice(0, initial);
    catalog.replaceChildren(...shown.map(card));
    el("count").textContent = matches.length
      ? "Showing " + shown.length + " of " + matches.length + (matches.length === 1 ? " notebook" : " notebooks")
      : "No matching notebooks";
    expand.hidden = matches.length > 0 && matches.length <= initial;
    expand.textContent = !matches.length ? "Clear filters" : expanded ? "Show fewer" : "Show all " + matches.length + " notebooks";
    progress();
  }

  function filter() {
    expanded = false;
    render();
  }

  for (const kind of ["All", "Labs", "Design", "Workshops"]) {
    const total = books.filter(book => kind === "All" || book.kind === kind).length;
    const button = node("button", kind + " (" + total + ")");
    button.type = "button";
    button.dataset.kind = kind;
    button.addEventListener("click", () => { selected = kind; filter(); });
    kinds.append(button);
  }
  for (let i = 1; i <= 12; i++) chapter.add(new Option(String(i), String(i)));
  chapter.addEventListener("change", filter);
  query.addEventListener("input", filter);
  // Refresh translated search results without collapsing an expanded list.
  query.addEventListener("languagechange", render);
  expand.addEventListener("click", () => {
    if (!catalog.childElementCount) {
      selected = "All";
      query.value = chapter.value = "";
      filter();
      query.focus();
      return;
    }
    const previous = catalog.childElementCount;
    expanded = !expanded;
    render();
    const target = expanded ? catalog.children[previous] : el("notebooks");
    target.scrollIntoView({ block: "start" });
    if (expanded) target.querySelector("input").focus({ preventScroll: true });
    else kinds.querySelector('[aria-pressed="true"]').focus({ preventScroll: true });
  });
  render();
})();
