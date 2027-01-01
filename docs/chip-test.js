(function(){
  "use strict";
  // A replay at each cutoff starts with an idle tester. See code/chip_test.py.
  const jobs = [
    ["A","Battery current sensor IC",1,"Auto",6,9],
    ["B","Cockpit display driver IC",3,"Avionics",4,8],
    ["C","Display interface IC",4,"Avionics",5,10],
    ["D","Pilot lot with an incomplete record",5,null,2,6],
    ["E","Wheel speed sensor IC",6,"Auto",4,8],
    ["F","Display backlight controller IC",7,"Avionics",2,10]
  ].map(([id,name,received,program,minutes,points])=>({id,name,received,program,minutes,points}));
  const deadline=18, setupTime=2;
  const plans = {6:new Set(),7:new Set()};
  let at=6;
  const root=document.querySelector('#chip-testing');
  root.innerHTML=`
    <div class="wrap test-wrap">
      <div class="eyebrow"><span class="rule"></span>Automotive &amp; avionics · Capstone</div>
      <h2>Two plants, one chip tester</h2>
      <p class="brief">A sensor plant and an aircraft display plant share a test lab. Shift handover is at minute 18. Which lots earn the most priority points before then? Allow two minutes of setup for each distinct test program.</p>
      
<div class="lab-brief">
<div lang="en"><div class="lab-step"><span class="lab-label">Purpose</span>Schedule valuable lots before handover.</div><div class="lab-step"><span class="lab-label">Practical objective</span>Start at minute 6. Compare A + B with B + C, including setup time.</div><div class="lab-step"><span class="lab-label">Why it matters</span>Lots sharing a program need only one setup. Check both the deadline and the points.</div></div>
<div lang="fr"><div class="lab-step"><span class="lab-label">But</span>Planifier les lots prioritaires avant la relève.</div><div class="lab-step"><span class="lab-label">Objectif pratique</span>Commencez à la minute 6. Comparez A + B et B + C en comptant les réglages.</div><div class="lab-step"><span class="lab-label">Enjeu</span>Deux lots du même programme partagent un réglage. Vérifiez à la fois le délai et les points.</div></div>
<div lang="nl"><div class="lab-step"><span class="lab-label">Doel</span>Plan waardevolle partijen vóór de ploegwissel.</div><div class="lab-step"><span class="lab-label">Leerdoel</span>Begin op minuut 6. Vergelijk A + B en B + C inclusief insteltijd.</div><div class="lab-step"><span class="lab-label">Waarom dit telt</span>Partijen met hetzelfde programma vragen maar één instelling. Controleer zowel de eindtijd als de punten.</div></div>
<div lang="vi"><div class="lab-step"><span class="lab-label">Mục đích</span>Xếp lịch các lô ưu tiên trước khi giao ca.</div><div class="lab-step"><span class="lab-label">Mục tiêu thực hành</span>Bắt đầu ở phút thứ 6. So sánh A + B với B + C, kể cả thời gian chuẩn bị.</div><div class="lab-step"><span class="lab-label">Ý nghĩa</span>Các lô dùng chung chương trình chỉ cần chuẩn bị một lần. Hãy kiểm tra cả hạn hoàn thành và số điểm.</div></div>
</div>
<div class="decision">
        <div class="requests">
          <div class="cutoff" role="group" aria-label="Choose a test scenario">
            <button data-at="6">Start at minute 6</button>
            <button data-at="7">Wait until minute 7</button>
          </div>
          <div class="job-list"></div>
          <p>Each scenario starts from scratch. An unknown program puts the lot on hold for review.</p>
        </div>
        <div class="schedule">
          <header><span>Tester schedule</span><button class="clear">Reset picks</button></header>
          <div aria-live="polite" class="status"></div>
          <div class="plan-controls"><button class="baseline">Try receipt order</button><button class="compare">Check my plan</button></div>
          <div class="verdict" aria-live="polite"></div>
        </div>
      </div>
      <p class="scope">Fictional data for scheduling practice. Test results and shipment approvals are separate decisions.</p>
      <div class="test-links"><a href="https://github.com/kimphuctran/algorithmic-thinking/blob/master/guide/semester.md#chip-testing-capstone">Read the project brief <i class="out" aria-hidden="true"></i></a><a href="https://github.com/kimphuctran/algorithmic-thinking/blob/master/code/chip_test.py">Explore the Python code <i class="out" aria-hidden="true"></i></a></div>
    </div>`;
  const el=sel=>root.querySelector(sel);
  const visible=()=>jobs.filter(job=>job.received<=at);
  const known=job=>['Auto','Avionics'].includes(job.program);
  const eligible=()=>visible().filter(known);
  const selected=()=>eligible().filter(job=>plans[at].has(job.id));
  const sum=(list,field)=>list.reduce((v,j)=>v+j[field],0);
  function score(list) {
    const groups = new Set(list.map(j=>j.program));
    const blocks=[];
    for(const program of groups) {
      blocks.push({id:"Load", program, minutes:setupTime});
      blocks.push(...list.filter(j=>j.program===program));
    }
    return {blocks, minutes:sum(blocks,"minutes"), points:sum(list,"points"), ids:list.map(j=>j.id).join("")};
  }
  function bestFit() {
    const ready=eligible(), fits=[];
    for(let i=0;i<2**ready.length;i++) {
      const trial=score(ready.filter((_,k)=>i&(1<<k)));
      if(trial.minutes<=deadline-at) fits.push(trial);
    }
    fits.sort((a,b)=>b.points-a.points||a.minutes-b.minutes||a.ids.localeCompare(b.ids));
    return fits[0];
  }
  function show() {
    root.querySelectorAll('[data-at]').forEach(b=>b.setAttribute("aria-pressed",Number(b.dataset.at)===at));
    el('.job-list').innerHTML=visible().map(j=>`
      <label class="job${known(j)?'':' held'}">
        <input type="checkbox" value="${j.id}" ${known(j)?'':'disabled'} ${plans[at].has(j.id)?'checked':''}>
        <b>${j.id}</b><span>${j.name}<small>${known(j)?j.program:'On hold · program unknown'} · received at ${j.received}</small></span>
        <span>${j.minutes} min</span><span>${j.points} pts</span>
      </label>`).join('');
    update();
  }
  function update() {
    const plan=score(selected());
    const limit=deadline-at;
    const free=limit-plan.minutes;
    const segments=plan.blocks.slice();
    if(free>0) segments.push({id:'Idle',program:'Idle',minutes:free});
    const describe=s=>`${s.id==='Load'?'Load '+s.program:s.id} · ${s.minutes} min`;
    el('.status').innerHTML=`
      <div class="totals"><span><strong>${plan.minutes}</strong> / ${limit} min</span><span><strong>${plan.points}</strong> pts</span></div>
      <div class="timeline" aria-hidden="true">${segments.map(s=>`<span style="flex:${s.minutes}" class="seg ${s.program} ${s.id==='Load'?'warm':''}" title="${describe(s)}">${s.id==='Load'?'↻':s.id==='Idle'?'':s.id}</span>`).join('')}</div>
      <div class="scale"><span>Start ${at}</span><span>${free>=0?'Handover at 18':'Finish '+(at+plan.minutes)}</span></div>
      <p class="detail">${plan.blocks.map(describe).join(' → ')||'Select a lot to add it to the timeline.'}</p>
      <p class="fit${free<0?' over':''}">${free<0?`Over by ${-free} min. Defer a lot to finish on time.`:free===0?'Exact fit. All work finishes at minute 18.':`${free} min available before handover.`}</p>`;
    el('.verdict').textContent='If two plans tie on points, prefer the faster one, then the earliest list of IDs in alphabetical order.';
    el('.compare').disabled=free<0||!plan.ids;
    el('.clear').disabled=!plan.ids;
  }
  root.querySelectorAll('[data-at]').forEach(b=>b.onclick=()=>{at=Number(b.dataset.at);show();});
  el('.job-list').onchange=event=>{
    const box=event.target;
    if(box.checked) plans[at].add(box.value); else plans[at].delete(box.value);
    update();
  };
  el('.clear').onclick=()=>{plans[at].clear();show();};
  el('.baseline').onclick=()=>{
    plans[at].clear();
    for(const job of eligible()) {
      if(score([...selected(),job]).minutes<=deadline-at) plans[at].add(job.id);
    }
    show();
    el('.verdict').textContent='Receipt order takes each lot that still fits and skips the rest. Can another combination earn more points?';
  };
  el('.compare').onclick=()=>{
    const best=bestFit(), plan=score(selected());
    const delta=best.points-plan.points;
    el('.verdict').textContent=delta>0?`You can gain ${delta} more ${delta===1?'point':'points'}. Check which lots share a setup.`:
      plan.ids!==best.ids?'You reached the top score. Check the duration and ID tie rules.':
      `Best feasible plan at minute ${at}. The search checked all ${2**eligible().length} subsets. ${at===6?'Would waiting a minute pay off?':'Could you have justified waiting at minute 6?'}`;
  };
  show();
})();
