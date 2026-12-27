const slides=Array.from(document.querySelectorAll('.slide'));
const controls=id=>document.getElementById(id);
let index=0, showNotes=false;
function display(){
 const requested=document.getElementById(location.hash.slice(1));index=Math.max(0,slides.indexOf(requested));
 slides.forEach((s,i)=>s.classList.toggle('active',i===index));const active=slides[index];
 controls('counter').textContent=(index+1)+' / '+slides.length;controls('prev').disabled=index===0;controls('next').disabled=index===slides.length-1;
 controls('jump').value=active.id.split('-')[0];
 const notes=active.querySelector('details');controls('notes').disabled=!notes;if(notes)notes.open=showNotes;
 document.body.classList.toggle('shownotes',showNotes);controls('notes').setAttribute('aria-pressed',String(showNotes));
 document.title=active.querySelector('h1').textContent+' · INNO01';window.scrollTo({top:0,behavior:'instant'});
}
function move(step){let pos=Math.max(0,Math.min(index+step,slides.length-1));if(pos!==index)location.hash=slides[pos].id;}
controls('prev').onclick=()=>move(-1);controls('next').onclick=()=>move(1);controls('jump').onchange=e=>{location.hash=e.target.value};
controls('notes').onclick=()=>{showNotes=!showNotes;display()};
controls('fullscreen').onclick=async()=>{try{if(document.fullscreenElement)await document.exitFullscreen();else await document.documentElement.requestFullscreen()}catch{controls('fullscreen').hidden=true}};
document.addEventListener('fullscreenchange',()=>{controls('fullscreen').textContent=document.fullscreenElement?'Exit full screen':'Full screen'});
document.addEventListener('keydown',e=>{if(e.altKey||e.ctrlKey||e.metaKey||e.target.matches('input,select,textarea,button,summary,a'))return;if(e.key==='ArrowRight'||e.key==='PageDown'){e.preventDefault();move(1)}if(e.key==='ArrowLeft'||e.key==='PageUp'){e.preventDefault();move(-1)}});
addEventListener('hashchange',display);document.body.classList.add('enhanced');display();
