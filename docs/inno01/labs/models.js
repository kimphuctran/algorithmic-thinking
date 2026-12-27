"use strict";
// Fixed pedagogical data; all monetary units are EUR.
const StudioModels = (() => {
  const panelArea = 1.60;
  const trimsMass = 10;
  const trimsCost = 0.35;
  const variants = {
    A: {gsm:240, perM2:4.20, zipG:52, zipEUR:1.65, minutes:0, eligible:false},
    B: {gsm:210, perM2:4.60, zipG:42, zipEUR:1.85, minutes:8, eligible:true},
    C: {gsm:190, perM2:4.95, zipG:52, zipEUR:2.20, minutes:3, eligible:true}
  };
  function product(revision, yieldPercent) {
    const v = variants[revision];
    const purchase = panelArea / (yieldPercent / 100);
    const shellG = v.gsm * panelArea;
    const totalG = shellG + v.zipG + trimsMass;
    const eligibleG = v.eligible && v.minutes <= 6 ? shellG : 0;
    return {purchase, shellG, totalG, eligibleG, share:100*eligibleG/totalG, cost:purchase*v.perM2+v.zipEUR+trimsCost, waste:1000*(purchase-panelArea)};
  }
  const packetLoss = [18,19,43];
  const contactFailures = [12,13,35,47];
  function signals(mode, window, gate) {
    const reference = t => 2 + 1.15*Math.sin(2*Math.PI*t/24) + (t >= 32 ? 0.55 : 0);
    const rows = [];
    let sse = 0, accepted = 0;
    for (let t = 0; t < 60; t++) {
      const bad = mode === "moving" && contactFailures.includes(t);
      const lost = packetLoss.includes(t);
      const perturbation = (mode === "moving" ? 0.30 : 0.10)*Math.sin(2.4*t) + 0.06*Math.cos(0.9*t) + (bad ? 2 : 0);
      const actual = reference(t), r = lost ? null : 20 + 0.8*actual + perturbation;
      const reading = r === null || (gate && bad) ? null : (r-20)/0.8;
      const row = {t, actual, r, contact:bad ? 0 : 1, reading, filtered:null};
      rows.push(row);
      if (reading === null) continue;
      const points = rows.slice(-window).map(x=>x.reading).filter(x=>x!==null);
      row.filtered = points.reduce((a,b)=>a+b,0)/points.length;
      sse += (row.filtered-actual)**2;
      accepted++;
    }
    return {rows, accepted, coverage:100*accepted/rows.length, rmse:Math.sqrt(sse/accepted)};
  }
  const scores = [
    [96,1],[68,0],[34,0],[75,1],[21,0],[62,0],[38,1],[89,1],[53,0],[15,0],
    [63,1],[85,0],[41,0],[70,1],[29,0],[82,1],[57,0],[55,1],[8,0],[45,0]
  ];
  function inspect(threshold, missCost) {
    let tp=0, fp=0, fn=0, tn=0;
    const rows=scores.map(([score, defect],i)=>{
      const flag=score>=threshold;
      let outcome;
      if(defect && flag){tp++;outcome="TP";}
      else if(!defect && flag){fp++;outcome="FP";}
      else if(defect){fn++;outcome="FN";}
      else{tn++;outcome="TN";}
      return {id:"S"+String(i+1).padStart(2,"0"),score:score/100,defect,flag,outcome};
    });
    return {rows,tp,fp,fn,tn,flagged:tp+fp,cost:2*fp+missCost*fn,recall:100*tp/(tp+fn)};
  }
  const demand = [90,98,95,108,102,110,104,121,112,118,116,124,122,130,148,136,124,140];
  function forecast(method, buffer, test) {
    const start=test?12:8,end=test?18:12;
    const rows=[];
    let over=0,under=0,ae=0;
    for(let i=start; i<end; i++){
      const obs=demand[i];
      const fc=method==="last"?demand[i-1]:method==="mean"?(demand[i-1]+demand[i-2]+demand[i-3])/3:demand[i-4];
      const order=Math.round(fc)+buffer, excess=Math.max(order-obs,0), shortage=Math.max(obs-order,0);
      rows.push({week:i+1,fc,order,obs,excess,shortage,cost:2*excess+7*shortage});
      ae+=Math.abs(fc-obs);over+=excess;under+=shortage;
    }
    return {rows,over,under,mae:ae/rows.length,cost:2*over+7*under,start,end};
  }
  return {variants,product,signals,inspect,forecast,demand};
})();
