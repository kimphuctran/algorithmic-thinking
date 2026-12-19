(function () {
  'use strict';
  const $ = sel => document.querySelector(sel);
  const buttons = [...document.querySelectorAll('[data-demo]')];
  const panel = $('#play');
  const notebook = 'https://colab.research.google.com/github/kimphuctran/algorithmic-thinking/blob/master/labs/';
  const letters = 'ABCD';
  const chip = fresh => `<svg class="person${fresh?' new':''}" viewBox="0 0 32 32" aria-hidden="true">
    <g stroke="currentColor" stroke-width="2.1" stroke-linecap="round" fill="none">
      <path d="M9 2v5m7-5v5m7-5v5M9 25v5m7-5v5m7-5v5M2 9h5m-5 7h5m-5 7h5M25 9h5m-5 7h5m-5 7h5"/>
      <rect x="6" y="6" width="20" height="20" rx="3"/></g>
    <rect x="10" y="10" width="12" height="12" rx="1" fill="currentColor"/><circle cx="12.8" cy="12.8" r="1.25" fill="#103d34"/></svg>`;
  const base = (chapter,file) => `<div class="base"><span>${chapter}</span><button class="reset" data-action="reset">Reset</button><a href="${notebook+file}.ipynb" target="_blank" rel="noopener">Open in Colab <i class="out" aria-hidden="true"></i></a></div>`;
  const mode = (labels,selected) => `<div class="mode">${labels.map((label,i)=>`<button data-action="mode-${i}" aria-pressed="${selected===i}">${label}</button>`).join('')}</div>`;
  const start = [4,2,2];
  function sendSix(live) {
    const counts = start.slice(), order = [];
    let wait = 0;
    for(let i=0;i<6;i++) {
      const shown = live ? counts : start;
      const chosen = shown.indexOf(Math.min(...shown));
      wait += counts[chosen]++;
      order.push(letters[chosen]);
    }
    return {counts,order,wait};
  }
  function queue() {
    const {counts,wait,order} = state.mode===null ? {counts:start} : sendSix(state.mode===1);
    const answered = state.guess!==null;
    const prompt = answered ? `All six chips arrive before testing starts. Each sample ahead adds one minute of waiting at that station.` : `Six chips arrive from <b>automotive and avionics</b> plants. Pick the shortest test queue. Break ties from A to C.`;
    const rows = counts.map((n,i)=>`<button class="choice" data-action="queue-${i}" aria-label="Queue ${letters[i]}, ${n} waiting" aria-pressed="${state.mode===null && state.guess===i}" ${state.mode!==null?'disabled':''}>
      <span class="tag">${letters[i]}</span><span class="people">${Array.from({length:n},(_,j)=>chip(j>=start[i])).join('')}</span><span class="qty">${n}</span></button>`).join('');
    let note = 'Select a station for the first chip.';
    if(answered) note = `${state.guess===1?'Exactly. ':`You chose ${letters[state.guess]}. `}<strong>B</strong> wins the tie with C. Now assign all six chips using either policy.`;
    if(order) note = `<strong>${order.join(' · ')}</strong> &nbsp; ${wait} minutes of total waiting across six chips. ${state.mode===0?'Update the counts after each assignment.':'Compare this with a single snapshot.'}`;
    return `<h3>Which station tests the chip?</h3><p>${prompt}</p>
      ${answered?mode(['One snapshot','Update each time'],state.mode):''}
      <div class="diagram">${rows}</div><p class="feedback" aria-live="polite">${note}</p>${base('Ch. 1 & 12','First_Steps')}`;
  }
  const items = [[2,3],[3,4],[4,5],[5,5]];
  const sum = (indices,col) => indices.reduce((total,j)=>total+items[j][col],0);
  function packing() {
    const cap = 7, weight = sum(state.selected,0), points = sum(state.selected,1);
    let best = 0;
    for(let mask=0;mask<16;mask++) {
      const set = [0,1,2,3].filter(i=>mask & (1<<i));
      if(sum(set,0)<=cap) best=Math.max(best,sum(set,1));
    }
    let hint = `Select instruments to pack. Each is available once.`;
    if(weight>cap) hint=`Over by ${weight-cap} kg. Remove an instrument to make the load feasible.`;
    else if(points===best) hint=`Optimal. No other feasible subset among the 16 possibilities scores higher.`;
    else if(weight) hint=`There is a higher score. Can you reach it by giving up an item you chose?`;
    return `<h3>Pack the rucksack</h3><p>You have <b>7 kg</b> of space. Which instruments give the greatest scientific value?</p>
      <div class="diagram kit">${items.map(([w,v],i)=>`<button class="pick" data-action="item-${i}" aria-pressed="${state.selected.includes(i)}"><span class="tag">${letters[i]}</span>${w} kg<small>${v} pts</small></button>`).join('')}</div>
      <div class="meter"><div style="width:${Math.min(100,weight*100/cap)}%"></div></div>
      <p class="feedback" aria-live="polite"><strong>${weight} / 7 kg · ${points} points</strong><br>${hint}</p>${base('Ch. 4 · §4.13','Design_3_Packing')}`;
  }
  const facts = [[1,2,3,4],[1,2,5],[3,4,6]];
  function retrieval() {
    const score = new Set(state.selected.flatMap(i=>facts[i])).size;
    const hint = score===6?'All facts covered. Why does starting with the longest passage fall short?':state.selected.length<2?'Count a repeated fact only once.':'Try another pair. Selecting a third passage replaces your oldest choice.';
    return `<h3>How much evidence fits?</h3><p>Choose <b>two passages</b> for a model to read. The numbers identify facts. Can you cover all six?</p>
      <div class="diagram">${facts.map((row,i)=>`<button class="pick passage" data-action="item-${i}" aria-label="Passage ${letters[i]}, facts ${row.join(', ')}" aria-pressed="${state.selected.includes(i)}"><span class="tag">${letters[i]}</span>${[1,2,3,4,5,6].map(n=>row.includes(n)?`<span class="fact">${n}</span>`:'<span class="fact blank">·</span>').join('')}</button>`).join('')}</div>
      <p class="feedback" aria-live="polite"><strong>${score} / 6 distinct facts.</strong> ${hint}</p>${base('Ch. 9','Design_5_Retrieval')}`;
  }
  function decoding() {
    const wide = state.mode===1;
    const branches = [['A',.60,[.51,.49]],['B',.40,[.10,.90]]];
    let best = {p:-1};
    const leaves = branches.flatMap(([t,p,probs],i)=>probs.map((q,j)=>{
      const leaf = {i,j,path:t+'xy'[j],p:p*q,q,active:wide||i===0};
      if(leaf.active && leaf.p>best.p) best=leaf;
      return leaf;
    }));
    const color = x => x ? '#ffcc81':'#cfe1d7';
    const tree = branches.map(([t,p],i)=>{
      const y=44+84*i;
      return `<path d="M20 86 L100 ${y}" stroke="${color(t===best.path[0])}" fill="none" stroke-width="2"/><text x="32" y="${i?124:52}">${p.toFixed(2)}</text><circle cx="102" cy="${y}" r="15" fill="${color(t===best.path[0])}"/><text x="102" y="${y+5}" fill="#103d34" text-anchor="middle">${t}</text>`;
    }).join('') + leaves.map(({i,j,path,p,q,active})=>{
      const y = 44+84*i, row = y+(j?21:-21);
      const win = path===best.path;
      return `<g fill="${color(win)}" opacity="${active?1:.55}"><path d="M117 ${y} L190 ${row} H260" fill="none" stroke="${color(win)}" stroke-width="${win?2.5:1}"/><text x="186" y="${row+(j?16:-6)}">${q.toFixed(2)}</text><circle cx="260" cy="${row}" r="4"/><text x="275" y="${row+5}">${path}  ${p.toFixed(3)}</text></g>`;
    }).join('');
    return `<h3>Which prefix survives?</h3><p>Keep one or two prefixes after the first token. Multiply probabilities along each surviving path.</p>
      ${mode(['Width 1','Width 2'],wide?1:0)}
      <svg class="tree" role="img" aria-label="Joint probabilities Ax 0.306, Ay 0.294, Bx 0.040 and By 0.360" viewBox="0 0 365 172" fill="#ecf1e8"><circle cx="20" cy="86" r="7" fill="#ffcc81"/>${tree}</svg>
      <p class="feedback" aria-live="polite"><strong>${best.path} · ${best.p.toFixed(3)}.</strong> ${wide?'Keeping B reveals a more probable sequence.':'B is pruned before the second token. Try width 2.'}</p>${base('Ch. 6 & 9','Design_6_Decoding')}`;
  }
  const demos = [queue,packing,retrieval,decoding];
  let index = 0, state;
  function paint(focus) {
    panel.innerHTML = demos[index]();
    if(focus) (panel.querySelector(`[data-action="${focus}"]`) || panel.querySelector('.reset')).focus({preventScroll:true});
  }
  function change(n) {
    index = (n+demos.length)%demos.length;
    state = {guess:null,mode:null,selected:[]};
    buttons.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===index)));
    $('#counter').textContent = `0${index+1} / 04`;
    paint();
  }
  panel.addEventListener('click',event=>{
    const button = event.target.closest('[data-action]');
    if(!button) return;
    const action = button.dataset.action;
    const [kind,num] = action.split('-'), i=Number(num);
    if(kind==='reset') { change(index); panel.querySelector('.reset').focus({preventScroll:true}); return; }
    if(kind==='queue') state.guess=i;
    if(kind==='mode') state.mode=i;
    if(kind==='item') {
      if(state.selected.includes(i)) state.selected=state.selected.filter(j=>j!==i);
      else {
        if(index===2 && state.selected.length===2) state.selected.shift();
        state.selected.push(i);
      }
    }
    paint(action);
  });
  buttons.forEach((b,i)=>b.onclick=()=>change(i));
  $('#prev').onclick=()=>change(index-1);
  $('#next').onclick=()=>change(index+1);
  const requested = new URLSearchParams(location.search).get('lab');
  change(Math.max(0, buttons.findIndex(b => b.dataset.demo === requested)));
})();
