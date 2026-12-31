"use strict";
(() => {
  const keys = ["product","signal","inspection","forecast"];
  const locales = ["en","fr","nl","vi"];
  const defaults = {
    product:{revision:"A",yield:80}, signal:{mode:"moving",window:3,gate:"off"},
    inspection:{threshold:70,missCost:8}, forecast:{method:"last",buffer:0,test:false}
  };
  const state = Object.fromEntries(keys.map(k=>[k,{...defaults[k]}]));
  const el = id => document.getElementById(id);
  const esc = text => String(text).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
  let lab = keys.includes(location.hash.slice(1)) ? location.hash.slice(1) : "product";
  let locale = new URLSearchParams(location.search).get("lang") || "en";
  if(!locales.includes(locale)) locale="en";
  const l = (...variants) => variants[locales.indexOf(locale)];
  const brief = k => l(...Briefs[lab][k]);
  const fmt=(n,d=0)=>new Intl.NumberFormat(locale,{minimumFractionDigits:d,maximumFractionDigits:d}).format(n);
  const eur=(n,d=0)=>new Intl.NumberFormat(locale,{style:"currency",currency:"EUR",minimumFractionDigits:d,maximumFractionDigits:d}).format(n);
  const percent=(n,d=0)=>fmt(n,d)+"%";
  const paragraph = t => "<p>"+esc(t)+"</p>";
  const txt = (id,t) => {el(id).textContent=t;};
  let activeTable = {headers:[],rows:[]};
  const H = {
    rev:()=>l("Revision","Révision","Revisie","Phiên bản"),
    cost:()=>l("Cost","Coût","Kosten","Chi phí"),
    ref:()=>l("Reference","Référence","Referentie","Giá trị chuẩn"),
    est:()=>l("Estimate","Estimation","Schatting","Ước lượng"),
    threshold:()=>l("Score threshold","Seuil du score","Scoredrempel","Ngưỡng điểm"),
    defect:()=>l("Defect","Défaut","Defect","Có lỗi"),
    clear:()=>l("Clear","Conforme","Goedgekeurd","Đạt"),
    forecast:()=>l("Forecast","Prévision","Voorspelling","Dự báo"),
    order:()=>l("Order","Commande","Bestelling","Đơn hàng"),
    demand:()=>l("Demand","Demande","Vraag","Nhu cầu"),
    unit:()=>l("Units","Unités","Stuks","Đơn vị"),
    week:()=>l("Week","Semaine","Week","Tuần"),
    window:()=>l("Trailing window","Fenêtre glissante","Achterliggend venster","Cửa sổ trượt"),
    over:()=>l("Excess","Excédent","Overschot","Lượng dư"),
    under:()=>l("Shortage","Manque","Tekort","Lượng thiếu"),
    test:()=>l("Holdout","Test","Test","Kiểm tra"),
    validation:()=>l("Validation","Validation","Validatie","Xác thực"),
    on:()=>l("On","Activé","Aan","Bật"),off:()=>l("Off","Désactivé","Uit","Tắt")
  };
  const methods=()=>[
    ["last",l("Last week","Semaine précédente","Laatste week","Tuần trước")],
    ["mean",l("Mean of last 3","Moyenne des 3 dernières","Gemiddelde laatste 3","Trung bình 3 tuần")],
    ["season",l("Same week, 4 weeks ago","Décalage de 4 semaines","Vier weken terug","Cùng kỳ 4 tuần trước")]
  ];
  function choice(key,label,options) {
    return "<div class='control'><label for='c-"+key+"'>"+esc(label)+"</label><select id='c-"+key+"' data-key='"+key+"'>"+options.map(([v,t])=>"<option value='"+esc(v)+"'"+(String(state[lab][key])===String(v)?" selected":"")+">"+esc(t)+"</option>").join("")+"</select></div>";
  }
  function slider(key,label,min,max,step,toText) {
    const value=state[lab][key];
    return "<div class='control'><label for='c-"+key+"'>"+esc(label)+" <output id='o-"+key+"' for='c-"+key+"'>"+esc(toText(value))+"</output></label><input id='c-"+key+"' data-key='"+key+"' type='range' min='"+min+"' max='"+max+"' step='"+step+"' value='"+value+"' aria-valuetext='"+esc(toText(value))+"'><div class='range-ends'><span>"+esc(toText(min))+"</span><span>"+esc(toText(max))+"</span></div></div>";
  }
  function labelControls() {
    const specs={
      product:()=>choice("revision",H.rev(),[["A",l("A · Coated shell","A · Étoffe enduite","A · Gecoate buitenstof","A · Vải có lớp phủ")],["B",l("B · Sewn zip","B · Zip cousu","B · Ingestikte rits","B · Khóa may liền")],["C",l("C · Detachable zip","C · Zip détachable","C · Afneembare rits","C · Khóa tháo rời")]])+slider("yield",l("Marker efficiency","Rendement du placement","Snijrendement","Hiệu suất sơ đồ cắt"),70,90,5,percent),
      signal:()=>choice("mode",l("Test condition","Condition d’essai","Proefconditie","Điều kiện thử"),[["bench",l("Stable contact","Contact stable","Stabiel contact","Tiếp xúc ổn định")],["moving",l("Moving contact","Contact en mouvement","Bewegend contact","Tiếp xúc khi chuyển động")]])+choice("window",H.window(),[1,3,7].map(n=>[n,n+" "+l(n===1?"sample":"samples",n===1?"mesure":"mesures",n===1?"meting":"metingen","mẫu")]))+choice("gate",l("Contact quality gate","Contrôle du contact","Contactcontrole","Lọc theo cờ tiếp xúc"),[["off",H.off()],["on",H.on()]]),
      inspection:()=>slider("threshold",H.threshold(),30,90,5,v=>fmt(v/100,2))+slider("missCost",l("Cost per missed defect","Coût par défaut manqué","Kosten per gemist defect","Chi phí mỗi lỗi bỏ sót"),2,16,2,v=>eur(v)),
      forecast:()=>choice("method",l("Forecast rule","Règle de prévision","Voorspelregel","Phương pháp dự báo"),methods())+slider("buffer",l("Order buffer (units)","Marge de commande (unités)","Bestelbuffer (stuks)","Dự phòng đơn hàng"),0,30,5,v=>fmt(v))+"<button class='lock' id='lock' type='button'></button>"
    };
    el("controls").innerHTML=specs[lab]();
    if(lab==="forecast") el("lock").onclick=()=>{state.forecast.test=true;renderAnalysis();el("feedback").textContent="";};
    el("controls").oninput=e=>{
      const key=e.target.dataset.key;if(!key)return;
      const isNum=typeof defaults[lab][key]==="number";
      state[lab][key]=isNum?Number(e.target.value):e.target.value;
      if(lab==="forecast")state.forecast.test=false;
      const output=el("o-"+key);
      if(output){
        const value=state[lab][key];
        const shown=key==="threshold"?fmt(value/100,2):key==="missCost"?eur(value):key==="yield"?percent(value):fmt(value);
        output.textContent=shown;e.target.setAttribute("aria-valuetext",shown);
      }
      el("feedback").textContent=""; renderAnalysis();
    };
  }
  function metrics(items) {
    el("metrics").className="metrics";
    el("metrics").innerHTML=items.map(([v,label])=>"<div class='metric'><strong>"+esc(v)+"</strong>"+esc(label)+"</div>").join("");
  }
  function table(headers,rows) {
    return "<div class='tablewrap'><table><thead><tr>"+headers.map(t=>"<th scope='col'>"+esc(t)+"</th>").join("")+"</tr></thead><tbody>"+rows.map(row=>"<tr>"+row.map(v=>"<td>"+esc(v??"—")+"</td>").join("")+"</tr>").join("")+"</tbody></table></div>";
  }
  function setTable(headers,rows) {
    activeTable={headers,rows};
    el("data-body").innerHTML=table(headers,rows);
  }
  const graphColours={green:"#00675b",orange:"#a44e28",navy:"#394969",grey:"#7a857c"};
  function legend(items) {
    return "<div class='legend'>"+items.map(([name,color,style])=>"<span><i aria-hidden='true' class='"+(style||"")+"' style='--c:"+color+"'>"+(style==="cross"?"×":"")+"</i>"+esc(name)+"</span>").join("")+"</div>";
  }
  function lineGraph({series,xmin,xmax,ymax,yticks,xticks,xlabel,ylabel,marks=[],shade=null}) {
    const W=710,Ht=206,left=45,r=14,top=23,bot=34,pw=W-left-r,ph=Ht-top-bot;
    const X=x=>left+(x-xmin)/(xmax-xmin)*pw,Y=y=>top+ph-(y/ymax)*ph;
    const part=["<div class='chartWrap'><svg viewBox='0 0 "+W+" "+Ht+"' role='img' aria-label='"+esc(ylabel+" · "+xlabel)+"'><title>"+esc(ylabel+" · "+xlabel)+"</title>"];
    if(shade!==null)part.push("<rect x='"+X(shade)+"' y='"+top+"' width='"+(W-r-X(shade))+"' height='"+ph+"' fill='#edf1e8'/>");
    yticks.forEach(v=>part.push("<line class='gridline' x1='"+left+"' x2='"+(W-r)+"' y1='"+Y(v)+"' y2='"+Y(v)+"'/><text class='chartTick' x='"+(left-6)+"' y='"+(Y(v)+4)+"' text-anchor='end'>"+esc(fmt(v))+"</text>"));
    xticks.forEach(v=>part.push("<text class='chartTick' x='"+X(v)+"' y='"+(top+ph+17)+"' text-anchor='middle'>"+esc(fmt(v))+"</text>"));
    part.push("<text class='chartText' x='"+left+"' y='15'>"+esc(ylabel)+"</text><text class='chartText' x='"+(W-r)+"' y='"+(Ht-1)+"' text-anchor='end'>"+esc(xlabel)+"</text>");
    for(const s of series){
      let d="",pen=false;
      for(const [x,y] of s.p){
        if(y===null || !Number.isFinite(y)){pen=false;continue;}
        d+=(pen?" L":" M")+X(x).toFixed(2)+" "+Y(y).toFixed(2);pen=true;
      }
      part.push("<path fill='none' stroke='"+s.color+"' stroke-width='"+(s.width||2.6)+"'"+(s.dash?" stroke-dasharray='6 5'":"")+" d='"+d+"'/>");
      if(s.dots)s.p.filter(([x,y])=>y!==null).forEach(([x,y])=>part.push("<circle cx='"+X(x)+"' cy='"+Y(y)+"' r='3.2' fill='"+s.color+"'/>"));
    }
    marks.forEach(([x,y])=>part.push("<path d='M-3 -3L3 3 M3 -3L-3 3' transform='translate("+X(x)+" "+Y(y)+")' stroke='"+graphColours.orange+"' stroke-width='2'/>"));
    return part.join("")+"</svg></div>";
  }
  function bar(label, total, left, right, pct, rightClass){
    return "<div class='barhead'><strong>"+esc(label)+"</strong><span>"+esc(total)+"</span></div><div class='barstack' aria-hidden='true'><span class='used' style='width:"+pct+"%'></span><span class='"+rightClass+"' style='width:"+(100-pct)+"%'></span></div><div class='barlegend'><span>"+esc(left)+"</span><span>"+esc(right)+"</span></div>";
  }
  function product(){
    const s=state.product,m=StudioModels.product(s.revision,s.yield);
    el("figure").innerHTML="<div class='bars'>"+bar(l("Purchased shell","Étoffe achetée","Ingekochte buitenstof","Diện tích vải mua"),fmt(m.purchase,3)+" m²",fmt(1.6,2)+" m² · "+l("panels","pièces","patroondelen","chi tiết"),fmt(m.purchase-1.6,3)+" m² · "+l("offcuts","chutes","snijafval","vải vụn"),s.yield,"lost")+bar(l("Finished garment","Gilet terminé","Afgewerkt vest","Khối lượng áo"),fmt(m.totalG,0)+" g",fmt(m.eligibleG,0)+" g · "+l("PET stream","filière PET","PET-stroom","vào dòng PET"),fmt(m.totalG-m.eligibleG,0)+" g · "+l("outside stream","hors filière","andere stroom","ngoài dòng PET"),m.share,"other")+"</div>";
    metrics([[eur(m.cost,2),l("Material / vest","Matière / gilet","Materiaal / vest","Vật liệu / áo")],[percent(m.share,1),l("Eligible finished mass","Masse finale admissible","Geschikte eindmassa","Tỷ lệ khối lượng đạt")],[fmt(m.waste,2)+" m²",l("Offcuts / 1,000 vests","Chutes / 1 000 gilets","Snijafval / 1.000 vesten","Vải vụn / 1.000 áo")]]);
    const v=StudioModels.variants;
    setTable([H.rev(),"g/m²","€/m²",l("Zip (g)","Zip (g)","Rits (g)","Khóa (g)"),l("Zip (€)","Zip (€)","Rits (€)","Khóa (€)"),l("Separation (min)","Démontage (min)","Demontage (min)","Tháo (phút)")],Object.entries(v).map(([k,x])=>[k,x.gsm,x.perM2,x.zipG,x.zipEUR,x.eligible?x.minutes:l("Coated","Enduit","Gecoat","Có lớp phủ")]));
    const derived=[l("Marker yield (%)","Rendement (%)","Snijrendement (%)","Hiệu suất (%)"),l("Material / vest (€)","Matière / gilet (€)","Materiaal / vest (€)","Vật liệu / áo (€)"),l("Eligible mass (%)","Masse admissible (%)","Geschikte massa (%)","Khối lượng đạt (%)"),l("Offcuts / 1000 (m²)","Chutes / 1000 (m²)","Snijafval / 1000 (m²)","Vải vụn / 1000 (m²)")];
    activeTable={headers:[...activeTable.headers,...derived],rows:activeTable.rows.map(r=>{
      const result=StudioModels.product(r[0],s.yield);
      return [...r,s.yield,+result.cost.toFixed(5),+result.share.toFixed(5),+result.waste.toFixed(5)];
    })};
  }
  function signal(){
    const s=state.signal,m=StudioModels.signals(s.mode,s.window,s.gate==="on");
    el("figure").innerHTML=lineGraph({series:[{p:m.rows.map(r=>[r.t,r.actual]),color:graphColours.navy,dash:true},{p:m.rows.map(r=>[r.t,r.filtered]),color:graphColours.green,dots:true,width:2}],xmin:0,xmax:59,ymax:7,yticks:[0,2,4,6],xticks:[0,10,20,30,40,50,59],xlabel:l("Time (s)","Temps (s)","Tijd (s)","Thời gian (s)"),ylabel:l("Strain (%)","Allongement (%)","Rek (%)","Độ giãn (%)"),marks:m.rows.filter(r=>!r.contact).map(r=>[r.t,.2])})+legend([[H.ref(),graphColours.navy,"dash"],[H.est(),graphColours.green],[l("Contact fault","Défaut de contact","Contactfout","Lỗi tiếp xúc"),graphColours.orange,"cross"]]);
    metrics([[fmt(m.rmse,3),l("RMSE (percentage points)","RMSE (points de %)","RMSE (procentpunt)","RMSE (điểm phần trăm)")],[percent(m.coverage,1),l("Timestamp coverage","Couverture temporelle","Tijddekking","Độ phủ thời điểm")],[m.accepted+" / 60",l("Estimates emitted","Estimations émises","Schattingen","Số ước lượng")]]);
    setTable(["t (s)",H.ref()+" (%)","R (kΩ)",l("Contact OK (1/0)","Contact OK (1/0)","Contact OK (1/0)","Tiếp xúc tốt (1/0)"),H.est()+" (%)"],m.rows.map(r=>[r.t,+r.actual.toFixed(5),r.r===null?null:+r.r.toFixed(5),r.contact,r.filtered===null?null:+r.filtered.toFixed(5)]));
  }
  function inspection(){
    const s=state.inspection,m=StudioModels.inspect(s.threshold,s.missCost);
    const left=91,w=593,X=x=>left+x*w;
    let svg="<div class='chartWrap'><svg viewBox='0 0 710 131' role='img' aria-label='"+esc(brief("chart"))+"'><title>"+esc(brief("chart"))+"</title><rect x='"+X(s.threshold/100)+"' y='18' width='"+(w*(1-s.threshold/100))+"' height='79' fill='#e7eee2'/>";
    [0,.25,.5,.75,1].forEach(t=>{svg+="<line class='gridline' x1='"+X(t)+"' x2='"+X(t)+"' y1='19' y2='97'/><text class='chartTick' x='"+X(t)+"' y='117' text-anchor='middle'>"+esc(fmt(t,2))+"</text>";});
    [[H.defect(),45],[H.clear(),80]].forEach(([a,y])=>{svg+="<text class='chartText' x='"+(left-8)+"' y='"+(y+5)+"' text-anchor='end'>"+esc(a)+"</text><line x1='"+left+"' x2='"+X(1)+"' y1='"+y+"' y2='"+y+"' stroke='#b8c5b9'/>";});
    svg+="<line x1='"+X(s.threshold/100)+"' x2='"+X(s.threshold/100)+"' y1='17' y2='98' stroke='#933e23' stroke-width='2.3' stroke-dasharray='4 3'/>";
    m.rows.forEach(r=>{const y=r.defect?45:80, c=r.defect?graphColours.navy:graphColours.green;svg+="<circle cx='"+X(r.score)+"' cy='"+y+"' r='5' stroke='"+c+"' stroke-width='2' fill='"+(r.flag?c:"#fffef9")+"'><title>"+esc(r.id+" · "+fmt(r.score,2)+" · "+r.outcome)+"</title></circle>";});
    const names=[["TP",m.tp,l("correct flag","bien signalés","juist gemeld","báo đúng")],["FP",m.fp,l("false alarm","fausses alertes","vals alarm","báo giả")],["FN",m.fn,l("missed","manqués","gemist","bỏ sót")],["TN",m.tn,l("correct pass","bien acceptés","juist vrij","đạt đúng")]];
    el("figure").innerHTML=svg+"</svg></div><p class='figcaption'>"+esc(l("Filled dots at or beyond the dashed line are sent for review.","Les points pleins sur ou au-delà du seuil pointillé sont examinés.","Gevulde punten op of voorbij de stippellijn worden gecontroleerd.","Các điểm tô kín ở trên hoặc bên phải đường ngưỡng được chuyển kiểm tra."))+"</p><div class='confusion'>"+names.map(([abbr,n,label])=>"<div class='"+(abbr==="FP"||abbr==="FN"?"error":"")+"'><b>"+n+"</b><small>"+abbr+" · "+esc(label)+"</small></div>").join("")+"</div>";
    metrics([[m.flagged+" / 20",l("Swatches flagged","Échantillons signalés","Gemarkeerde stalen","Mẫu cần kiểm tra")],[eur(m.cost),l("Weighted error cost","Coût des erreurs","Gewogen foutkosten","Chi phí lỗi")],[percent(m.recall,1),l("Defect recall","Rappel des défauts","Sensitiviteit defecten","Độ thu hồi lỗi")]]);
    setTable([l("Swatch","Échantillon","Staal","Mẫu"),"Score",H.defect()+" (1/0)",l("Flag (1/0)","Signalé (1/0)","Gemeld (1/0)","Báo lỗi (1/0)"),l("Outcome","Résultat","Uitkomst","Kết quả")],m.rows.map(r=>[r.id,r.score,r.defect,+r.flag,r.outcome]));
  }
  function forecast(){
    const s=state.forecast,m=StudioModels.forecast(s.method,s.buffer,s.test);
    const lock=el("lock");lock.disabled=s.test;
    lock.textContent=s.test?l("Policy frozen · test open","Politique figée · test ouvert","Beleid vast · test geopend","Đã chốt · đã mở tập kiểm tra"):l("Freeze policy & reveal test","Figer et révéler le test","Leg vast en open test","Chốt và mở tập kiểm tra");
    txt("chart-meta",(s.test?H.test():H.validation())+" · "+(s.test?"13–18":"9–12"));
    const upto=m.end,rows=m.rows;
    el("figure").innerHTML=lineGraph({series:[{p:StudioModels.demand.slice(0,upto).map((v,i)=>[i+1,v]),color:graphColours.navy,dots:true},{p:rows.map(r=>[r.week,r.fc]),color:graphColours.orange,dash:true},{p:rows.map(r=>[r.week,r.order]),color:graphColours.green,dots:true}],xmin:1,xmax:upto,ymax:180,yticks:[0,50,100,150],xticks:s.test?[1,4,8,12,15,18]:[1,3,5,7,9,12],xlabel:H.week(),ylabel:H.unit(),shade:m.start+.5})+legend([[H.demand(),graphColours.navy],[H.forecast(),graphColours.orange,"dash"],[H.order(),graphColours.green]]);
    metrics([[eur(m.cost),l("Policy cost","Coût de la politique","Beleidskosten","Chi phí chính sách")],[m.over+" / "+m.under,l("Excess / shortage (units)","Excédent / manque (unités)","Overschot / tekort (stuks)","Dư / thiếu (đơn vị)")],[fmt(m.mae,2),l("Forecast MAE (units)","MAE de prévision (unités)","Voorspel-MAE (stuks)","MAE dự báo (đơn vị)")]]);
    setTable([H.week(),H.demand(),H.forecast(),H.order(),H.over(),H.under(),H.cost()+" (€)"],rows.map(r=>[r.week,r.obs,+r.fc.toFixed(3),r.order,r.excess,r.shortage,r.cost]));
    const all=[];
    methods().forEach(([method,name])=>{for(let buffer=0;buffer<=30;buffer+=5){const r=StudioModels.forecast(method,buffer,false);all.push([name,buffer,r.cost,+r.mae.toFixed(3)]);}});
    el("method-body").innerHTML=paragraph(brief("method"))+"<p class='tablecap'>"+esc(l("21 validation policies · weeks 9–12","21 politiques de validation · semaines 9–12","21 validatiekeuzen · week 9–12","21 chính sách xác thực · tuần 9–12"))+"</p>"+table([H.forecast(),l("Buffer","Marge","Buffer","Dự phòng"),H.cost()+" (€)","MAE"],all);
    const history=StudioModels.demand.slice(0,upto).map((v,i)=>[i+1,v]);
    el("data-body").innerHTML+="<p class='tablecap'>"+esc(l("Observed weekly demand","Demande hebdomadaire observée","Waargenomen weekvraag","Nhu cầu hằng tuần đã quan sát"))+"</p>"+table([H.week(),H.demand()],history);
    activeTable={headers:[H.week(),H.demand(),H.forecast(),H.order(),H.over(),H.under(),H.cost()+" (€)"],rows:history.map(([w,val])=>{const r=rows.find(x=>x.week===w);return r?[w,val,+r.fc.toFixed(3),r.order,r.excess,r.shortage,r.cost]:[w,val,null,null,null,null,null];})};
  }
  function renderAnalysis(){
    el("method-body").innerHTML=paragraph(brief("method"));
    ({product,signal,inspection,forecast})[lab]();
  }
  function check(){
    const s=state[lab];let success=false,message="";
    if(lab==="product"){
      const m=StudioModels.product(s.revision,s.yield);
      success=s.revision==="C"&&s.yield===85;
      message=m.share<82?l("The sorter accepts less than 82%. Check coating and disassembly time.","Le trieur accepte moins de 82 %. Vérifiez enduction et temps de démontage.","De sorteerder accepteert minder dan 82%. Controleer coating en demontagetijd.","Dòng PET nhận dưới 82%. Hãy xem lớp phủ và thời gian tháo."):m.cost>12.10?l("Eligibility passes. Improve the marker to bring material cost down.","La masse passe. Améliorez le placement pour réduire le coût.","De massa voldoet. Verbeter het snijrendement om de kosten te verlagen.","Khối lượng đã đạt. Hãy tăng hiệu suất sơ đồ cắt để giảm chi phí."):l("Both requirements pass. Check the immediately lower marker setting.","Les deux critères passent. Testez le rendement immédiatement inférieur.","Beide criteria gehaald. Test het direct lagere snijrendement.","Đạt hai điều kiện. Hãy thử mức hiệu suất ngay bên dưới.");
    } else if(lab==="signal"){
      const m=StudioModels.signals(s.mode,s.window,s.gate==="on");
      success=s.mode==="moving"&&m.coverage>=87&&m.rmse<=.22;
      message=s.mode!=="moving"?l("Switch to moving contact for this challenge.","Passez au contact en mouvement pour ce défi.","Kies bewegend contact voor deze opdracht.","Chọn tiếp xúc khi chuyển động cho bài này."):s.gate==="off"?l("Inspect the contact marks and reject compromised samples.","Observez les marques de contact et rejetez les mesures perturbées.","Bekijk de contactmarkeringen en verwerp verstoorde metingen.","Quan sát cờ tiếp xúc rồi loại các mẫu tiếp xúc kém."):l("Coverage passes. Compare the three windows for noise and lag.","La couverture passe. Comparez bruit et retard des trois fenêtres.","De dekking voldoet. Vergelijk ruis en vertraging voor de drie vensters.","Độ phủ đã đạt. So sánh nhiễu và độ trễ của ba cửa sổ.");
    } else if(lab==="inspection"){
      const m=StudioModels.inspect(s.threshold,s.missCost);
      success=s.threshold===55&&s.missCost===8;
      message=s.missCost!==8?l("Return the missed-defect cost to €8 for the initial comparison.","Revenez à 8 € par défaut manqué pour la comparaison initiale.","Zet de kosten per gemist defect terug naar € 8 voor de eerste vergelijking.","Đưa chi phí bỏ sót về 8 € cho lần so sánh ban đầu."):m.flagged>11?l("Capacity exceeded. Raise the threshold and inspect the new counts.","Capacité dépassée. Relevez le seuil et consultez les comptes.","Capaciteit overschreden. Verhoog de drempel en bekijk de aantallen.","Vượt năng lực kiểm tra. Hãy tăng ngưỡng và đọc lại số đếm."):l("Capacity passes. Test a lower threshold and compare the total error cost.","Capacité respectée. Testez un seuil inférieur et comparez le coût.","De capaciteit voldoet. Test een lagere drempel en vergelijk de foutkosten.","Không vượt năng lực. Thử ngưỡng thấp hơn rồi so sánh chi phí.");
    } else {
      success=s.method==="season"&&s.buffer===10&&s.test;
      message=s.method!=="season"||s.buffer!==10?l("Compare the 21 validation costs in the model details. Keep test outcomes out of policy selection.","Comparez les 21 coûts de validation dans les détails du modèle. Choisissez avec la validation.","Vergelijk de 21 validatiekosten onder de modeldetails. Gebruik alleen de validatie voor de keuze.","So sánh chi phí của 21 chính sách trong mục mô hình. Chỉ dùng tập xác thực để lựa chọn."):l("Validation choice found. Freeze it and inspect weeks 13–18.","Choix trouvé. Figez-le et examinez les semaines 13–18.","Keuze gevonden. Leg vast en inspecteer week 13–18.","Đã chọn đúng trên tập xác thực. Chốt và xem tuần 13–18.");
    }
    const ok=l("Criteria met. Record the displayed results and explain the tradeoff.","Critères atteints. Notez les résultats et expliquez le compromis.","Criteria gehaald. Noteer de resultaten en verklaar de afweging.","Đã đạt tiêu chí. Ghi lại kết quả và giải thích sự đánh đổi.");
    txt("feedback",success?ok:message);el("feedback").dataset.success=String(success);
  }
  function render(){
    document.querySelectorAll(".lab-brief[data-topic]").forEach(node => { node.hidden = node.dataset.topic !== lab; });
    document.documentElement.lang=locale;el("locale").value=locale;
    document.title=brief("title")+" · INNO01";
    txt("brand-course",l("Textile & Fashion Innovation","Innovation textile et mode","Innovatie in textiel en mode","Đổi mới trong dệt may và thời trang"));
    txt("locale-label",l("Language","Langue","Taal","Ngôn ngữ"));
    txt("intro-kicker",l("ENSAIT · International Semester","ENSAIT · Semestre international","ENSAIT · Internationaal semester","ENSAIT · Học kỳ quốc tế"));
    txt("studio-title",l("Practice studio","Atelier pratique","Practicumstudio","Xưởng thực hành"));
    txt("intro-sub",l("Four experiments in textile engineering and fashion decisions. Every dataset is synthetic and runs offline.","Quatre expériences sur les décisions textiles et mode. Les données synthétiques sont utilisables hors ligne.","Vier proeven over beslissingen in textiel en mode. Alle data zijn synthetisch en offline bruikbaar.","Bốn thí nghiệm về quyết định trong kỹ thuật dệt và thời trang. Tất cả dùng dữ liệu mô phỏng và chạy ngoại tuyến."));
    txt("skip",l("Skip to experiment","Aller à l’expérience","Ga naar de proef","Đến thí nghiệm"));
    el("nav").setAttribute("aria-label",l("Experiments","Expériences","Proeven","Các thí nghiệm"));
    el("nav").innerHTML=keys.map(k=>"<a href='#"+k+"'"+(k===lab?" aria-current='page'":"")+"><span aria-hidden='true' class='swatch "+k+"'></span>"+esc(l(...Briefs[k].short))+"</a>").join("");
    txt("lab-kicker",l("Experiment","Expérience","Proef","Thí nghiệm")+" "+(keys.indexOf(lab)+1)+" / 4");txt("lab-title",brief("title"));txt("scenario",brief("scenario"));
    txt("settings-title",l("Experiment settings","Réglages","Proefinstellingen","Thiết lập thí nghiệm"));txt("reset",l("Reset settings","Réinitialiser","Herstellen","Đặt lại"));
    txt("chart-title",brief("chart"));txt("chart-meta",brief("meta"));
    txt("challenge-label",l("Student task","Travail étudiant","Opdracht","Nhiệm vụ sinh viên"));txt("challenge-title",brief("challenge"));txt("task",brief("task"));
    txt("check",l("Check my settings","Vérifier mes réglages","Controleer mijn instellingen","Kiểm tra thiết lập"));txt("solution-summary",l("Worked answer","Correction détaillée","Uitgewerkte oplossing","Lời giải"));
    el("solution-body").innerHTML=paragraph(brief("answer"));txt("inspect-title",l("Model & evidence","Modèle et données","Model en gegevens","Mô hình và dữ liệu"));
    txt("limit",brief("limit"));txt("method-summary",l("Model details","Détails du modèle","Modeldetails","Chi tiết mô hình"));txt("data-summary",l("Inspect the data table","Consulter les données","Bekijk de gegevenstabel","Xem bảng dữ liệu"));txt("csv",l("Download data (.csv)","Télécharger les données (.csv)","Download gegevens (.csv)","Tải dữ liệu (.csv)"));
    txt("foot-course",l("Return to the course","Retour au cours","Terug naar de cursus","Về trang môn học"));
    txt("feedback","");document.querySelectorAll("details[open]").forEach(n=>n.open=false);
    labelControls();renderAnalysis();
  }
  el("locale").onchange=()=>{
    locale=el("locale").value;const url=new URL(location.href);url.searchParams.set("lang",locale);
    try{history.replaceState(null,"",url);}catch{/* Local file URLs can restrict history updates. */}
    render();
  };
  window.addEventListener("hashchange",()=>{
    if(!keys.includes(location.hash.slice(1)))return;
    lab=location.hash.slice(1);render();
  });
  el("nav").addEventListener("click",e=>{
    const anchor=e.target.closest("a");if(!anchor || e.ctrlKey||e.metaKey||e.shiftKey||e.altKey)return;
    const target=anchor.hash.slice(1);
    if(target===lab)return;
    e.preventDefault();location.hash=target;
  });
  el("reset").onclick=()=>{state[lab]={...defaults[lab]};render();el("reset").focus();};
  el("check").onclick=check;
  el("csv").onclick=()=>{
    const csv=[activeTable.headers,...activeTable.rows].map(row=>row.map(v=>'"'+String(v??"").replaceAll('"','""')+'"').join(",")).join("\r\n");
    const a=document.createElement("a");const url=URL.createObjectURL(new Blob(["\uFEFF"+csv],{type:"text/csv;charset=utf-8"}));
    a.href=url;a.download="INNO01-"+lab+(lab==="forecast"?(state.forecast.test?"-test":"-validation"):"")+".csv";
    document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),2000);
  };
  render();
})();
