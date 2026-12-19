# Reto del día, repaso espaciado de fallos, logros y aviso de datos (lo ejecuta patch.py)

# --- Repaso espaciado: cada fallo vuelve a 1, 3 y 7 días tras acertarlo
R('const addF=id=>{if(!S.fal.includes(id))S.fal.push(id)},delF=id=>{S.fal=S.fal.filter(x=>x!==id)};',
  'const FD=s=>s.fd||(s.fd={}),DAY=864e5,GAPS=[1,3,7];\n'
  'const addF=id=>{if(!S.fal.includes(id))S.fal.push(id);FD(S)[id]={n:0,t:0}},delF=id=>{S.fal=S.fal.filter(x=>x!==id);delete FD(S)[id]};\n'
  'const okF=id=>{const f=FD(S)[id]||{n:0};if(f.n>=GAPS.length)delF(id);else FD(S)[id]={n:f.n+1,t:Date.now()+GAPS[f.n]*DAY}};\n'
  'const dueF=(s=S)=>s.fal.filter(id=>!(FD(s)[id]&&FD(s)[id].t>Date.now()));')
R('if(G.kind==="fal")delF(q.id)','if(G.kind==="fal")okF(q.id)')
R('shuf(S.fal.map(id=>BYID[id]))','shuf(dueF().map(id=>BYID[id]))')
R('else if(G.kind==="fal")sub=`Quedan ${S.fal.length} preguntas en tu lista.`;',
  'else if(G.kind==="fal"){const d=dueF().length,w=S.fal.length-d;sub=(d?`Te quedan ${d} para hoy.`:"Nada más para hoy.")+(w?` ${w} volverán más adelante para afianzarlas.`:"")}')
R('[S.fal.length?["again","Seguir repasando"]:null,','[dueF().length?["again","Seguir repasando"]:null,')
R('<small>Las preguntas que fallas se guardan aquí. Acierta y desaparecen.</small>',
  '<small>Las preguntas que fallas vuelven a 1, 3 y 7 días hasta que las domines.</small>')

# --- Reto del día: sin preguntas repetidas entre módulos y sin que el fallo se repita al final
R('if(BYID[q.id]){if(ok)','if(q.mid){const s=ST.m[q.mid];if(!ok){if(!s.fal.includes(q.qid))s.fal.push(q.qid);FD(s)[q.qid]={n:0,t:0}}}else if(BYID[q.id]){if(ok)')
R('G.kind!=="exam"','G.kind!=="exam"&&G.kind!=="reto"',2)

R('<div class="mods" id="mods"></div>',
  '<button id="reto" class="chunk" type="button"><small id="retok">Reto del día</small><strong id="retot">5 preguntas variadas</strong><span id="retos"></span></button>\n'
  '<div class="mods" id="mods"></div>\n'
  '<div id="ach" class="chunk"></div>\n'
  '<p id="datos">Cifras fiscales y normativas revisadas a 2026. Pueden cambiar: contrástalas antes de tomar decisiones.</p>')
R('<section id="hub">','<style>\n'
  '#reto{display:flex;flex-direction:column;align-items:flex-start;gap:2px;width:100%;text-align:start;background:var(--card);color:var(--ink);padding:14px 20px;margin-bottom:18px;border-left:10px solid var(--y)}\n'
  '#reto small{font-weight:800;font-size:13px;color:var(--mut)}#reto strong{font:700 20px Fredoka,sans-serif}#retos{font-weight:700;font-size:13px;color:var(--mut)}\n'
  '#ach{background:var(--card);padding:16px 18px;margin:18px 0 10px}#ach h3{margin:0 0 10px;font:700 20px Fredoka,sans-serif}\n'
  '#ach .g{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:8px}\n'
  '#ach .a{border:2px solid var(--line);border-radius:12px;padding:8px 10px;font-weight:800;font-size:13px;line-height:1.25}#ach .a small{display:block;font-weight:700;color:var(--mut);font-size:12px}#ach .a.off{opacity:.38;border-style:dashed}#ach .a.on{background:color-mix(in srgb,var(--y) 28%,transparent)}\n'
  '#datos{font-size:13px;font-weight:700;color:var(--mut);margin:8px 0 0}\n'
  '#toast{position:fixed;left:50%;bottom:22px;transform:translate(-50%,140%);transition:transform .35s ease;z-index:50;background:var(--y);color:#0f1f3a;border:3px solid #0f1f3a;border-radius:14px;padding:12px 18px;font-weight:800;max-width:min(92vw,420px);box-shadow:0 5px 0 #0f1f3a}#toast.on{transform:translate(-50%,0)}#toast small{display:block;font-weight:700}\n'
  '</style>\n<div id="toast" role="status" aria-live="polite"></div>\n<section id="hub">')

JS2 = r"""
// ---------- Reto del día
const today=()=>{const d=new Date();return `${d.getFullYear()}-${String(d.getMonth()+1).padStart(2,"0")}-${String(d.getDate()).padStart(2,"0")}`};
const seedR=str=>{let h=1779033703^str.length;for(let i=0;i<str.length;i++){h=Math.imul(h^str.charCodeAt(i),3432918353);h=h<<13|h>>>19}return()=>{h=Math.imul(h^h>>>16,2246822507);h=Math.imul(h^h>>>13,3266489909);return((h^=h>>>16)>>>0)/4294967296}};
function retoPool(){const pool=[];MODS.forEach(m=>{const st=ST.m[m.id];m.U.forEach((u,ui)=>u.L.forEach((l,li)=>{if(st.done[`${ui}.${li}`]>0)l.q.forEach((q,k)=>{if(q.o&&!q.g)pool.push([m,ui,li,k])})}))});
  if(pool.length<5)MODS.forEach(m=>m.U[0].L[0].q.forEach((q,k)=>{if(q.o&&!q.g)pool.push([m,0,0,k])}));return pool}
function startReto(){
  if(!S)useMod(ST.last||MODS[0].id);setC("#7cc0ff");
  const rnd=seedR(today()),pool=retoPool();for(let i=pool.length-1;i>0;i--){const j=Math.floor(rnd()*(i+1));[pool[i],pool[j]]=[pool[j],pool[i]]}
  const items=pool.slice(0,5).map(([m,ui,li,k])=>{const qid=`${ui}.${li}.${k}`;return prep({...m.U[ui].L[li].q[k],id:`${m.id}:${qid}`,qid,mid:m.id,u:ui})});
  G={kind:"reto",title:"Reto del día",cards:[],ci:0,items,i:0,first:{},retry:new Set,hints:false,xp:0};G.n=items.length;draw();
}
function retoBtn(){const r=ST.reto,n=ST.nreto||0;
  if(r&&r.d===today()){$("retot").textContent=`Hecho hoy: ${r.ok} de 5`;$("retos").textContent=`Mañana tendrás uno nuevo · ${n} reto${n===1?"":"s"} completado${n===1?"":"s"}`}
  else{$("retot").textContent="5 preguntas variadas de lo que ya has estudiado";$("retos").textContent=n?`${n} reto${n===1?"":"s"} completado${n===1?"":"s"}`:"Un par de minutos al día para no olvidar lo aprendido"}}
$("reto").addEventListener("click",startReto);

// ---------- Logros
const ACH=[["l1","Primer paso","Supera tu primera lección"],["p1","Pleno","Lección con tres estrellas"],["c1","Coronado","Gana tu primera corona"],["r1","Constancia","Completa un reto del día"],["l25","Con ritmo","25 lecciones superadas"],["r7","Hábito","7 retos del día"],["l75","Imparable","75 lecciones superadas"],["m1","Módulo completo","Termina todas las lecciones de un módulo"],["ex","Aprobado","Aprueba el simulacro EFA"],["l191","A Million for Freedom","Todas las lecciones del juego"]];
const BIG={m1:1,ex:1,l191:1};
function achState(){const all=MODS.reduce((a,m)=>a+nDone(m),0),tot=MODS.reduce((a,m)=>a+nLes(m),0),vals=MODS.flatMap(m=>Object.values(ST.m[m.id].done));
  return {l1:all>=1,p1:vals.some(v=>v>=3),c1:MODS.some(m=>Object.keys(ST.m[m.id].crown).length),r1:(ST.nreto||0)>=1,l25:all>=25,r7:(ST.nreto||0)>=7,l75:all>=75,m1:MODS.some(m=>nDone(m)>=nLes(m)),ex:!!ST.exPass,l191:all>=tot}}
let toastT=null;
function toast(h,sub){const t=$("toast");t.innerHTML=`${esc(h)}<small>${esc(sub)}</small>`;t.classList.add("on");clearTimeout(toastT);toastT=setTimeout(()=>t.classList.remove("on"),4200)}
function achCheck(){const st=achState(),got=ST.ach||(ST.ach={}),nw=ACH.filter(([k])=>st[k]&&!got[k]);nw.forEach(([k])=>got[k]=Date.now());
  if(nw.length){save();const [k,n,d]=nw[nw.length-1];setTimeout(()=>toast(`Logro: ${n}`,BIG[k]&&ST.name?`¡Enhorabuena, ${ST.name}! ${d}.`:`${d}.`),700)}}
function achBox(){const got=ST.ach||{},n=ACH.filter(([k])=>got[k]).length;
  $("ach").innerHTML=`<h3>Logros · ${n} de ${ACH.length}</h3><div class="g">`+ACH.map(([k,t,d])=>`<div class="a ${got[k]?"on":"off"}">${esc(t)}<small>${esc(d)}</small></div>`).join("")+"</div>"}

{const _f=finish;finish=function(){
  if(G.kind==="reto"){const ok=Object.values(G.first).filter(Boolean).length;if(!(ST.reto&&ST.reto.d===today()))ST.nreto=(ST.nreto||0)+1;ST.reto={d:today(),ok:Math.max(ok,ST.reto&&ST.reto.d===today()?ST.reto.ok:0)};save()}
  if(G.kind==="exam"&&MD.id==="efa"){const v=Object.values(G.first);if(v.length&&v.filter(Boolean).length/v.length>=.7){ST.exPass=1;save()}}
  _f();
  if(G.kind==="reto"){const ok=Object.values(G.first).filter(Boolean).length;$("sub").textContent=ok===5?"Reto perfecto. Mañana, otro.":"Las falladas pasan a «Mis fallos» de su módulo para repasarlas.";$("acts").innerHTML=`<button class="chunk" type="button" data-a="hub">Volver al inicio</button>`}
  achCheck()}}
{const _h=hub;hub=function(){_h();retoBtn();achBox()}}
{const _m=menu;menu=function(){_m();$("nfal").textContent=dueF().length}}
{const _o=openFal;openFal=function(){_o();const n=S.fal.length,d=dueF().length,w=n-d;
  if(n){$("falh").textContent=d?`Tienes ${d} pregunta${d>1?"s":""} para hoy`:"Todo repasado por hoy";
    $("fall").textContent=(d?"Rondas de hasta 10 preguntas. Si aciertas, la pregunta vuelve a 1, 3 y 7 días; tras el último acierto sale de la lista. Si fallas, empieza de nuevo.":"Vuelve otro día: las preguntas acertadas reaparecen a 1, 3 y 7 días para que no se olviden.")+(w?` Programadas para más adelante: ${w}.`:"");
    $("falgo").disabled=!d}}}
"""
R('\n$("start").addEventListener(', JS2 + '\n$("start").addEventListener(')

# --- «Continuar» dentro de cada módulo, no en la pantalla principal
R('<button id="cont" class="chunk" type="button" style="display:none"><small id="contk"></small><strong id="contt"></strong></button>\n<button id="reto"','<button id="reto"')
R('<small id="lvsub" style="font-weight:700;color:var(--mut)"></small></div>\n<div class="big">',
  '<small id="lvsub" style="font-weight:700;color:var(--mut)"></small></div>\n<button id="cont" class="chunk" type="button" style="display:none"><small id="contk"></small><strong id="contt"></strong></button>\n<div class="big">')
R('border-left:10px solid var(--y)}','background:linear-gradient(90deg,var(--y) 10px,var(--card) 10px)}')
JS3 = r"""
contBtn=function(){};
{const _m=menu;menu=function(){_m();const n=nextLes(MD),started=Object.keys(S.done).length>0;
  if(n){$("contk").textContent=started?"Continuar donde lo dejaste":"Empezar el módulo";$("contt").textContent=`Unidad ${n[0]+1} · ${MD.U[n[0]].L[n[1]].n}`;$("cont").dataset.c=`${MD.id}|${n[0]}|${n[1]}`;$("cont").style.display=""}
  else $("cont").style.display="none"}}
"""
R('\n$("start").addEventListener(', JS3 + '\n$("start").addEventListener(')
