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

# --- Logros ampliados (con niveles) y estadísticas por unidad
R('G.done=true;const re=G.retry.has(G.i);','G.done=true;const re=G.retry.has(G.i);track(q,ok,re);')
R('const okF=id=>{const f=FD(S)[id]||{n:0};if(f.n>=GAPS.length)delF(id);',
  'const okF=id=>{const f=FD(S)[id]||{n:0};if(f.n>=GAPS.length){delF(id);S.dom=(S.dom||0)+1;if(!S.fal.length)SX().vac=1}')
R('#ach .a.on{background:color-mix(in srgb,var(--y) 28%,transparent)}',
  '#ach .a.on{background:color-mix(in srgb,var(--y) 28%,transparent)}#ach details{border-top:2px solid color-mix(in srgb,var(--line) 15%,transparent);padding:8px 0}#ach summary{cursor:pointer;font-weight:800;font-size:15px;padding:4px 0}#ach summary span{color:var(--mut);font-weight:700}#ach .pb{height:6px;border:1.5px solid var(--line);border-radius:4px;margin-top:6px;overflow:hidden}#ach .pb i{display:block;height:100%;background:var(--y)}#ach .tr{display:inline-block;font-size:11px;font-weight:800;padding:1px 6px;border-radius:8px;border:1.5px solid var(--line);margin-left:4px}\n'
  '#ustat{background:var(--card);padding:16px 18px;margin:18px 0 0}#ustat h3{margin:0 0 4px;font:700 20px Fredoka,sans-serif}#ustat p{margin:0 0 10px;font-weight:700;color:var(--mut);font-size:14px}#ustat .r{display:grid;grid-template-columns:minmax(0,1fr) 90px 42px;gap:8px;align-items:center;font-weight:700;font-size:14px;padding:3px 0}#ustat .b{height:10px;border:2px solid var(--line);border-radius:6px;overflow:hidden}#ustat .b i{display:block;height:100%}')
R('<div class="big">\n<button class="chunk" type="button" data-go="path"','<div class="big">\n<button class="chunk" type="button" data-go="path"')
JS4 = r"""
// ---------- Seguimiento: rachas, cálculos y acierto por unidad
const SX=()=>ST.sx||(ST.sx={s:0,b:0,c:0});
function track(q,ok,re){
  if(G.h&&G.h.length)G.hu=1;if(re)return;const x=SX();
  x.s=ok?x.s+1:0;x.b=Math.max(x.b,x.s);if(!q.o&&ok&&G.kind==="calc")x.c++;
  if(q.id in G.first||G.kind==="calc"||G.kind==="sim")return;
  const st=q.mid?ST.m[q.mid]:S,id=q.qid||q.id,ui=q.u!=null?q.u:G.kind==="lesson"||G.kind==="boss"?G.ui:+String(id).split(".")[0];
  if(!st||isNaN(ui))return;const us=st.us||(st.us={}),a=us[ui]||(us[ui]=[0,0]);a[1]++;if(ok)a[0]++;
}
// ---------- Logros con niveles
const TIER=["Bronce","Plata","Oro"];
const EXP=(id,k)=>{const o=(ST.exm||{})[id]||{};if(id==="efa"&&k==="p"&&ST.exPass)return 1;if(id==="efa"&&k==="x"&&ST.ex85)return 1;return o[k]?1:0};
function achDefs(){const L=[],tot=MODS.reduce((a,m)=>a+nLes(m),0),all=MODS.reduce((a,m)=>a+nDone(m),0),x=SX(),
  dom=MODS.reduce((a,m)=>a+(ST.m[m.id].dom||0),0),plen=MODS.reduce((a,m)=>a+Object.values(ST.m[m.id].done).filter(v=>v>=3).length,0);
  MODS.forEach(m=>{const st=ST.m[m.id],d=nDone(m),n=nLes(m),c=Object.keys(st.crown).length,u=m.U.length;
    L.push(["Módulos",m.id+"_1",`Primeros pasos · ${m.n}`,"Supera la primera lección",d,[1]],["Módulos",m.id+"_h",`A mitad · ${m.n}`,"Supera la mitad de las lecciones",d,[Math.ceil(n/2)]],
      ["Módulos",m.id+"_d",`${m.n} completado`,"Todas las lecciones del módulo",d,[n],1],["Módulos",m.id+"_c",`Corona total · ${m.n}`,"Todas las coronas del módulo",c,[u],1])});
  L.push(["Dominio","dom","Memoria de acero","Preguntas falladas que acabas dominando tras sus repasos",dom,[10,50,200]],
    ["Dominio","vac","Sin cuentas pendientes","Vacía por completo «Mis fallos» de un módulo",x.vac?1:0,[1]],
    ...MODS.flatMap(m=>[["Dominio",m.id+"_ex",`Aprobado · ${m.n}`,"Aprueba el simulacro del módulo",EXP(m.id,"p"),[1],1],m.id==="trading"?["Dominio","trading_t","Teoría dominada · Trading","Todas las lecciones de Trading con tres estrellas",Object.values(ST.m.trading.done).filter(v=>v>=3).length,[nLes(m)],1]:["Dominio",m.id+"_x",`Nivel experto · ${m.n}`,"Saca un 85% o más en el simulacro",EXP(m.id,"x"),[1],1]]),
    ["Precisión","str","En racha","Aciertos seguidos sin fallar",x.b,[10,25,50]],["Precisión","plen","Plenos","Lecciones con tres estrellas",plen,[1,10,40]],
    ["Precisión","pl","Sin ayudas","Lección perfecta sin usar pistas",x.pl?1:0,[1]],["Precisión","rp","Reto perfecto","Acierta las 5 del reto del día",x.rp?1:0,[1]],
    ["Práctica","calc","Calculadora humana","Ejercicios de cálculo resueltos bien",x.c,[10,50,150]],
    ["Constancia","r1","Primer reto","Completa un reto del día",ST.nreto||0,[1]],["Constancia","ret","Hábito","Retos del día completados",ST.nreto||0,[7,30,100]],
    ["Constancia","les","Con ritmo","Lecciones superadas en todo el juego",all,[10,50,100]],["Constancia","fin","A Million for Freedom","Todas las lecciones del juego",all,[tot],1]);
  return L.map(([g,k,t,d,v,goals,big])=>{let lv=0;goals.forEach((q,i)=>{if(v>=q)lv=i+1});return{g,k,t,d,v,goals,big,lv}})}
function achCheck(silent){const got=ST.ach2||(ST.ach2={}),nw=[];
  achDefs().forEach(a=>{if(a.lv>(got[a.k]||0)){got[a.k]=a.lv;nw.push(a)}});
  if(!nw.length)return;save();if(silent)return;
  const a=nw.find(z=>z.big)||nw[nw.length-1],tier=a.goals.length>1?` (${TIER[a.lv-1]})`:"",more=nw.length>1?` +${nw.length-1} más`:"";
  setTimeout(()=>toast(`Logro: ${a.t}${tier}${more}`,a.big&&ST.name?`¡Enhorabuena, ${ST.name}! ${a.d}.`:`${a.d}.`),700)}
function achBox(){const D=achDefs(),pts=D.reduce((s,a)=>s+a.lv,0),max=D.reduce((s,a)=>s+a.goals.length,0),open=ST.achOpen||{};
  const groups=[...new Set(D.map(a=>a.g))];
  $("ach").innerHTML=`<h3>Logros · ${pts} de ${max}</h3>`+groups.map(g=>{const A=D.filter(a=>a.g===g),gp=A.reduce((s,a)=>s+a.lv,0),gm=A.reduce((s,a)=>s+a.goals.length,0);
    return `<details data-g="${g}"${open[g]?" open":""}><summary>${g} <span>· ${gp}/${gm}</span></summary><div class="g">`+A.map(a=>{const nx=a.goals[a.lv]||a.goals[a.goals.length-1],done=a.lv>=a.goals.length,
      tr=a.goals.length>1&&a.lv?`<span class="tr">${TIER[a.lv-1]}</span>`:"",pr=done?"":`<div class="pb"><i style="width:${Math.min(100,100*a.v/nx)}%"></i></div><small>${Math.min(a.v,nx)}/${nx}</small>`;
      return `<div class="a ${a.lv?"on":"off"}">${esc(a.t)}${tr}<small>${esc(a.d)}</small>${pr}</div>`}).join("")+"</div></details>"}).join("");
  $("ach").querySelectorAll("details").forEach(d=>d.addEventListener("toggle",()=>{const o=ST.achOpen||(ST.achOpen={});o[d.dataset.g]=d.open;save()}))}
{const _f=finish;finish=function(){
  const v=Object.values(G.first),ok=v.filter(Boolean).length,x=SX();
  if(G.kind==="lesson"&&v.length&&ok===v.length&&!G.hu)x.pl=1;
  if(G.kind==="reto"&&ok===5)x.rp=1;
  if(G.kind==="exam"&&v.length){const e=ST.exm||(ST.exm={}),o=e[MD.id]||(e[MD.id]={});if(ok/v.length>=.7)o.p=1;if(ok/v.length>=.85)o.x=1}
  _f();
  if(G.kind==="exam"&&MD.id==="trading"&&v.length&&ok/v.length>=.7)$("sub").textContent+=" Esto acredita la teoría, no la rentabilidad: el siguiente paso es una cuenta demo con un plan escrito y un diario de operaciones, no el dinero real."}}
// ---------- Puntos débiles por unidad (en el menú de cada módulo)
function uStats(){const us=S.us||{},rows=MD.U.map((u,i)=>[i,u.n,...(us[i]||[0,0])]).filter(r=>r[3]>=5);
  if(!rows.length){$("ustat").style.display="none";return}$("ustat").style.display="";
  const w=rows.filter(r=>r[2]/r[3]<.7).sort((a,b)=>a[2]/a[3]-b[2]/b[3])[0];
  $("ustat").innerHTML=`<h3>Tu acierto por unidad</h3><p>${w?`Donde más fallas: ${esc(w[1])} (${Math.round(100*w[2]/w[3])}%). Repasa su teoría y «Mis fallos».`:"Vas por encima del 70% en todas las unidades que has tocado."}</p>`+
    rows.map(([i,n,a,b])=>{const p=a/b,c=p>=.85?"#1fb86a":p>=.7?"#7cc0ff":"#ff8a5b";return `<div class="r"><span>${i+1}. ${esc(n)}</span><div class="b"><i style="width:${Math.round(100*p)}%;background:${c}"></i></div><span>${Math.round(100*p)}%</span></div>`}).join("")+
    `<p style="margin:8px 0 0;font-size:12px">Primer intento de cada pregunta en lecciones, desafíos, examen, reto y repasos.</p>`}
{const _m=menu;menu=function(){_m();uStats()}}
if(!ST.ach2)achCheck(true);
"""
R('\n$("start").addEventListener(', JS4 + '\n$("start").addEventListener(')
R('</div>\n<button class="back" type="button" data-go="hub">Cambiar de módulo</button>','</div>\n<div id="ustat" class="chunk" style="display:none"></div>\n<button class="back" type="button" data-go="hub">Cambiar de módulo</button>')
