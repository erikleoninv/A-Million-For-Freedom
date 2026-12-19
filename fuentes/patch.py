import re,sys
s=open('/home/claude/src/app.html',encoding='utf-8').read()
def R(a,b,cnt=1):
    global s
    n=s.count(a)
    assert n==cnt,(n,a[:80])
    s=s.replace(a,b)

# ---------- cabecera y meta
R('<title>Trading de cero a avanzado</title>','<title>A Million for Freedom</title>')
s=re.sub(r'<meta name="claude:search" content="[^"]*">','<meta name="claude:search" content="Juego para aprender finanzas desde cero hasta nivel experto, con tres módulos al estilo Duolingo: Fundamentos (ahorro, inflación, deuda, inversión básica), Trading (de cero a avanzado, con gráficos de velas y simulador de EUR/USD) y EFA (preparación de la certificación European Financial Advisor de EFPA España, con simulacro de examen). Lecciones con teoría y preguntas, desafíos con corona, calculadora de ejercicios, repaso de fallos y nivel global.">',s,count=1)
R('</svg>Trading 0 a 100</span>','</svg><span>A Million for Freedom<span class="by"> – por Erik Leon</span></span></span>')
R('.brand{display:flex;align-items:center;gap:10px;font-size:22px}','.brand{display:flex;align-items:center;gap:10px;font-size:22px;line-height:1.15}.brand .by{font-family:Nunito,sans-serif;font-weight:800;font-size:16px;white-space:nowrap}header .wrap{flex-wrap:nowrap!important}@media(max-width:560px){.brand{font-size:18px}.brand .by{font-size:13px;display:block}}')

# ---------- portada (hub) antes del menú de módulo
HUB='''<style>
.mods{display:grid;gap:18px}
.mcard{display:grid;grid-template-columns:auto minmax(0,1fr);gap:16px;align-items:center;text-align:start;padding:20px;background:var(--bc);color:#1d1a2e}
.mcard .ic{width:64px;height:64px;border-radius:18px;background:#fff;border:3px solid #1d1a2e;display:grid;place-items:center;font:700 30px Fredoka,sans-serif}
.mcard strong{font-family:Fredoka,sans-serif;font-size:26px;line-height:1.1;display:block}
.mcard small{font-weight:700;font-size:15px;display:block;margin:4px 0 8px}
.mcard .bar{display:block;height:12px;background:#fff}
.mcard em{font-style:normal;font-weight:800;font-size:13px;display:block;margin-top:6px}
.step{display:inline-block;background:#fff;border:2px solid #1d1a2e;border-radius:999px;padding:0 10px;font-weight:800;font-size:12px;margin-bottom:6px}
</style>
<section id="hub">
<h1 class="h">De cero a <span>experto</span> en finanzas</h1>
<p class="lead">Tres módulos con el mismo método: aprendes con tarjetas, lo pones a prueba y cada lección superada abre la siguiente. Empieza por Fundamentos si partes de cero.</p>
<div class="lvlbox chunk"><b id="gname"></b><div class="bar"><i id="gbar"></i></div><small id="gsub" style="font-weight:700;color:var(--mut)"></small></div>
<div class="mods" id="mods"></div>
</section>
'''
R('<section id="menu">',HUB+'<section id="menu">')
R('<h1 class="h">De cero a <span>experto</span></h1>\n<p class="lead">Avanza lección a lección: primero aprendes con tarjetas y gráficos, después lo pones a prueba. Cada lección superada desbloquea la siguiente.</p>',
  '<span class="tag" id="mtag"></span>\n<h1 class="h" id="mtitle"></h1>\n<p class="lead" id="mlead"></p>')
R('<strong>Teoría</strong><small id="mtsub">Camino de 10 unidades con lecciones, desafíos y coronas.</small>','<strong>Teoría</strong><small id="mtsub"></small>')
R('<button class="chunk" type="button" data-go="prac" style="--bc:#8ccfff">','<button class="chunk" type="button" data-go="prac" id="bprac" style="--bc:#8ccfff">')
R('<strong>Práctica</strong><small>Calculadora de ejercicios y simulador de operaciones sobre gráficos.</small>','<strong>Práctica</strong><small id="prsub"></small>')
R('<button class="chunk" type="button" data-go="glo" style="--bc:#ffb4d9">','<button class="chunk" type="button" data-go="exam" id="bexam" style="--bc:#ff8f7a"><svg viewBox="0 0 44 44" aria-hidden="true"><rect x="8" y="4" width="28" height="36" rx="4" fill="#fff" stroke="#1d1a2e" stroke-width="3"/><path d="M14 15l4 4 8-8M14 28h16" stroke="#1d1a2e" stroke-width="3" fill="none"/></svg><strong>Simulacro de examen</strong><small id="exsub"></small></button>\n<button class="chunk" type="button" data-go="glo" id="bglo" style="--bc:#ffb4d9">')
R('<strong>Glosario</strong><small>Todos los términos del juego, explicados en una frase y con buscador.</small>','<strong>Glosario</strong><small>Los términos del módulo, explicados en una frase y con buscador.</small>')
# volver a módulos desde el menú del módulo
R('</div>\n</section>\n\n<style>\n.unit{','</div>\n<button class="back" type="button" data-go="hub">Cambiar de módulo</button>\n</section>\n\n<style>\n.unit{')

# práctica: textos por módulo
R('<p class="lead">La calculadora entrena las cuentas que harás antes de cada operación. El simulador te pone delante de un gráfico: decides, pones el stop, calculas el tamaño y ves qué pasa después.</p>','<p class="lead" id="plead"></p>')
R('<button class="chunk" type="button" data-go="sim" style="--bc:#ff8f7a">','<button class="chunk" type="button" data-go="sim" id="bsim" style="--bc:#ff8f7a">')
R('<small>Ejercicios por unidad: pips, margen, tamaño de posición, drawdown, esperanza… Escribes el número y se corrige al momento.</small>','<small id="calcsub"></small>')
R('<h2 class="h">Diccionario del trader</h2>','<h2 class="h" id="gltitle">Glosario</h2>')
R('placeholder="Busca un término: pip, margen, RSI…"','placeholder="Busca un término…"')

# sección examen
EXAM='''<section id="exam">
<span class="tag" style="--c:#ff8f7a">Simulacro de examen</span>
<h2 class="h">Simulacro de examen</h2>
<p class="lead" id="exlead"></p>
<div class="card chunk"><strong class="f" style="font-size:20px">Reparto de preguntas</strong><div id="exdist"></div></div>
<button class="go chunk" id="exgo" type="button">Empezar examen</button>
<button class="back" type="button" data-go="menu" style="display:block">Volver al menú</button>
</section>
'''
R('<section id="fal">',EXAM+'<section id="fal">')
R('<div class="score chunk" id="sbox"><div class="ring" id="nota"></div><div><h2 id="verd"></h2><p id="sub"></p></div></div>\n<div id="list"></div>',
  '<div class="score chunk" id="sbox"><div class="ring" id="nota"></div><div><h2 id="verd"></h2><p id="sub"></p></div></div>\n<div class="card chunk" id="bymod" style="display:none"></div>\n<div id="list"></div>')

# ---------- JS: estado por módulo
OLD_STATE=s[s.index('// ---------- Banco de preguntas'):s.index('// ---------- Frases')]
NEW_STATE='''// ---------- Módulos: cada uno con sus unidades (U), ejercicios (P), glosario (GL) y, si toca, simulador (SIM) y examen (EX)
const KEY="finanzas-juego-v1",OLDKEY="trading-juego-v2";
let ST={m:{}};
try{ST=Object.assign(ST,JSON.parse(localStorage.getItem(KEY)||"{}"))}catch(e){}
MODS.forEach(m=>{const o=ST.m[m.id];ST.m[m.id]=Object.assign({done:{},crown:{},fal:[]},o&&(o.v||1)===(m.v||1)?o:{},{v:m.v||1})});
// Migración: el progreso del juego de trading anterior pasa al módulo Trading
if(!ST.mig){try{const o=JSON.parse(localStorage.getItem(OLDKEY)||"null");if(o){const t=ST.m.trading;Object.entries(o.done||{}).forEach(([k,v])=>t.done[k]=Math.max(t.done[k]||0,v));Object.assign(t.crown,o.crown||{});(o.fal||[]).forEach(id=>{if(!t.fal.includes(id))t.fal.push(id)})}}catch(e){}ST.mig=1}
const save=()=>{try{localStorage.setItem(KEY,JSON.stringify(ST))}catch(e){}};save();
const ids=m=>{const r={};m.U.forEach((u,ui)=>u.L.forEach((l,li)=>l.q.forEach((x,k)=>{r[`${ui}.${li}.${k}`]=1})));return r};
MODS.forEach(m=>{const ok=ids(m);ST.m[m.id].fal=ST.m[m.id].fal.filter(id=>ok[id])});
let MD=null,U=[],P=[],SIM=[],GL=[],S=null,BYID={},LES=[];
function useMod(id){
  MD=MODS.find(m=>m.id===id);U=MD.U;P=MD.P;SIM=MD.SIM||[];GL=MD.GL||[];S=ST.m[id];ST.last=id;
  BYID={};LES=[];
  U.forEach((u,ui)=>u.L.forEach((l,li)=>{LES.push([ui,li]);l.q.forEach((x,k)=>{const qid=`${ui}.${li}.${k}`;BYID[qid]={...x,id:qid,u:ui}})}));
}
const addF=id=>{if(!S.fal.includes(id))S.fal.push(id)},delF=id=>{S.fal=S.fal.filter(x=>x!==id)};
const lkey=(u,l)=>`${u}.${l}`;
const unlocked=k=>k===0||S.done[lkey(...LES[k-1])]>0||S.done[lkey(...LES[k])]>0;
const RK=["Novato","Aprendiz","Iniciado","Intermedio","Avanzado","Experto"];
const rank=(n,t)=>{const f=n/t;const i=f>=1?5:f>=.75?4:f>=.55?3:f>=.35?2:f>=.15?1:0;const th=[0,.15,.35,.55,.75,1];return [RK[i],i<5?Math.ceil(th[i+1]*t)-n:0,RK[i+1]]};
const nLes=m=>m.U.reduce((a,u)=>a+u.L.length,0);
const nDone=m=>Object.values(ST.m[m.id].done).filter(v=>v>0).length;

'''
s=s.replace(OLD_STATE,NEW_STATE)

# show/menu
R('function show(id){for(const s of document.querySelectorAll("main section"))s.style.display=s.id===id?"block":"none";$("home").style.display=id==="menu"?"none":"";if(id==="menu")menu();quote();window.scrollTo(0,0)}',
  'function show(id){for(const s of document.querySelectorAll("main section"))s.style.display=s.id===id?"block":"none";$("home").style.display=id==="hub"?"none":"";$("home").textContent=id==="menu"?"Módulos":"Menú";if(id==="menu")menu();if(id==="hub")hub();quote();window.scrollTo(0,0)}')
OLD_MENU=s[s.index('function menu(){'):s.index('// ---------- Camino')]
NEW_MENU='''function hub(){
  const t=MODS.reduce((a,m)=>a+nLes(m),0),n=MODS.reduce((a,m)=>a+nDone(m),0),[r,left,nx]=rank(n,t);
  $("gname").textContent=`Nivel global: ${r}`;$("gbar").style.width=`${n/t*100}%`;
  $("gsub").textContent=`${n} de ${t} lecciones en todos los módulos`+(left?` · ${left} para ${nx}`:"");
  $("mods").innerHTML=MODS.map((m,i)=>{const d=nDone(m),tl=nLes(m),f=ST.m[m.id].fal.length,cr=Object.keys(ST.m[m.id].crown).length;
    return `<button class="mcard chunk" type="button" data-mod="${m.id}" style="--bc:${m.c}"><span class="ic" aria-hidden="true">${m.ic}</span><span><span class="step">${m.lv}</span><strong>${esc(m.n)}</strong><small>${esc(m.d)}</small><span class="bar"><i style="width:${d/tl*100}%"></i></span><em>${d} de ${tl} lecciones · ${cr} de ${m.U.length} coronas · Nivel ${rank(d,tl)[0]}${f?` · ${f} ${f>1?"fallos":"fallo"} por repasar`:""}</em></span></button>`}).join("");
}
function menu(){
  const n=Object.values(S.done).filter(v=>v>0).length,cr=Object.keys(S.crown).length,[r,left,nx]=rank(n,LES.length);
  $("mtag").textContent=MD.n;$("mtag").style.setProperty("--c",MD.c);
  $("mtitle").innerHTML=MD.h;$("mlead").textContent=MD.lead;
  $("mtsub").textContent=`Camino de ${U.length} unidades con lecciones, desafíos y coronas.`;
  $("prsub").textContent=MD.SIM?"Calculadora de ejercicios y simulador de operaciones sobre gráficos.":"Ejercicios de cálculo por unidad: escribes el número y se corrige al momento.";
  $("bexam").style.display=MD.EX?"":"none";if(MD.EX)$("exsub").textContent=`${MD.EX.reduce((a,b)=>a+b,0)} preguntas de todas las unidades, sin pistas. Se aprueba con un 70%.`;
  $("bglo").style.display=GL.length?"":"none";
  $("lvname").textContent=`Nivel en ${MD.n}: ${r}`;
  $("lvbar").style.width=`${n/LES.length*100}%`;
  $("lvsub").textContent=`${n} de ${LES.length} lecciones · ${cr} de ${U.length} coronas`+(left?` · ${left} lecciones para ${nx}`:"");
  $("nfal").textContent=S.fal.length;
}

'''
s=s.replace(OLD_MENU,NEW_MENU)

# Examen
R('function startCalc(ui){','''function startExam(){
  setC("#ff8f7a");
  const items=shuf(MD.EX.flatMap((n,ui)=>shuf(Object.values(BYID).filter(x=>x.u===ui&&x.o)).slice(0,n))).map(prep);
  G={kind:"exam",title:`Simulacro · ${MD.n}`,cards:[],ci:0,items,i:0,first:{},retry:new Set,hints:false,xp:0};G.n=G.items.length;draw();
}
function openExam(){
  const t=MD.EX.reduce((a,b)=>a+b,0);
  $("exlead").textContent=`${t} preguntas tipo test de todas las unidades, sin pistas y sin repetir las falladas. Se aprueba con un 70% (${Math.ceil(t*.7)} aciertos). Al final verás tu nota por unidad. El reparto es el de este simulacro, no el oficial del examen.`;
  $("exdist").innerHTML=MD.EX.map((n,i)=>`<div style="display:grid;grid-template-columns:minmax(0,1fr) 28px;gap:10px;font-weight:700;font-size:14px;margin-top:6px"><span>${i+1}. ${esc(U[i].n)}</span><span>${n}</span></div>`).join("");
  show("exam");
}
function startCalc(ui){''')
R('  }else if(G.kind==="fal")sub=`Quedan ${S.fal.length} preguntas en tu lista.`;',
  '''  }else if(G.kind==="fal")sub=`Quedan ${S.fal.length} preguntas en tu lista.`;
  else if(G.kind==="exam")sub=r>=.7?`Aprobado: ${ok} aciertos de ${n}. Las falladas pasan a «Mis fallos».`:`Suspenso: hacían falta ${Math.ceil(n*.7)} aciertos. Mira tu nota por unidad y repasa las más flojas.`;
  if(G.kind==="exam"){const t=U.map(()=>[0,0]);G.items.forEach(q=>{t[q.u][1]++;if(G.first[q.id])t[q.u][0]++});
    $("bymod").innerHTML=`<strong class="f" style="font-size:20px;display:block;margin-bottom:8px">Nota por unidad</strong>`+t.map(([a,b],i)=>{const p=b?a/b:0;return b?`<div style="display:grid;grid-template-columns:minmax(0,1fr) minmax(70px,160px) 44px;gap:10px;align-items:center;font-weight:700;font-size:14px;padding:3px 0"><span>${i+1}. ${esc(U[i].n)}</span><span class="bar" style="height:12px"><i style="width:${p*100}%;background:${p>=.7?"var(--ok)":p>=.5?"var(--y)":"var(--ko)"}"></i></span><span>${a}/${b}</span></div>`:""}).join("");
    $("bymod").style.display="block"}else $("bymod").style.display="none";''')
R('$("verd").textContent=G.kind==="boss"&&r>=.8?"¡Corona!":m[1];','$("verd").textContent=G.kind==="boss"&&r>=.8?"¡Corona!":G.kind==="exam"?(r>=.7?"¡Aprobado!":"Suspenso"):m[1];')
R(':G.kind==="calc"?[["again","Otra ronda"],["calc","Otra unidad"]]',':G.kind==="calc"?[["again","Otra ronda"],["calc","Otra unidad"]]:G.kind==="exam"?[["again","Otro examen"],["fal","Ir a mis fallos"],["menu","Volver al menú"]]')
R('else if(k==="sim")startSim()}','else if(k==="sim")startSim();else if(k==="exam")startExam()}')
# en el examen, no se repiten las falladas (ya lo hace el motor para boss/fal): añadir exam
R('if(!ok&&!re&&G.kind!=="fal"&&G.kind!=="boss"){G.items.push(q);G.retry.add(G.items.length-1)}','if(!ok&&!re&&G.kind!=="fal"&&G.kind!=="boss"&&G.kind!=="exam"){G.items.push(q);G.retry.add(G.items.length-1)}')
R('q.e+(!ok&&!re&&G.kind!=="fal"&&G.kind!=="boss"?','q.e+(!ok&&!re&&G.kind!=="fal"&&G.kind!=="boss"&&G.kind!=="exam"?')
# El resultado de otras pantallas no debe mostrar la nota por unidad
R('function simNext(){','function simNext(){$("bymod").style.display="none";')

# calculadora: solo unidades con ejercicios
R('$("cgrid").innerHTML=U.map((u,i)=>`<button','$("cgrid").innerHTML=U.map((u,i)=>!P[i].length?"":`<button')
R('function openCalc(){','function openCalc(){$("calcsub")&&0;')
# Práctica: textos y simulador por módulo
R('function go(t){if(t==="menu"||t==="prac")return show(t);','''function openPrac(){
  $("plead").textContent=MD.SIM?"La calculadora entrena las cuentas que harás antes de cada operación. El simulador te pone delante de un gráfico: decides, pones el stop, calculas el tamaño y ves qué pasa después.":"La calculadora entrena los cálculos de cada unidad con ejercicios de respuesta numérica.";
  $("calcsub").textContent=MD.calc;$("bsim").style.display=MD.SIM?"":"none";show("prac");
}
function go(t){if(t==="hub")return show("hub");if(t==="menu")return show("menu");if(t==="prac")return openPrac();if(t==="exam")return openExam();''')
R('if(d.go)return go(d.go);','if(d.go)return go(d.go);\n  if(d.mod){useMod(d.mod);save();return show("menu")}')
R('$("home").addEventListener("click",()=>show("menu"));','$("home").addEventListener("click",()=>{const cur=[...document.querySelectorAll("main section")].find(x=>x.style.display==="block");show(cur&&cur.id==="menu"?"hub":"menu")});\n$("exgo").addEventListener("click",startExam);')
R('if(t==="glo"){$("gq").value="";glo();return show("glo")}','if(t==="glo"){$("gq").value="";$("gltitle").textContent=MD.glt||"Glosario";glo();return show("glo")}')
R('\nshow("menu");\n}\n</script>','\nshow("hub");\n}\n</script>')
# ---------- portada de bienvenida
INTRO='''<style>
#intro{text-align:center;padding-top:8vh}
#intro .logo{width:120px;height:120px;margin:0 auto 22px;border-radius:50%;background:#1d1a2e;border:4px solid var(--line);display:grid;place-items:center;font:700 46px Fredoka,sans-serif;color:var(--y);box-shadow:0 6px 0 var(--line)}
#intro .wel{font:700 20px Fredoka,sans-serif;color:var(--mut);margin:0 0 6px}
#intro h1{font-size:clamp(40px,10vw,72px);line-height:1;margin:0 0 14px}
#intro h1 span{background:var(--y);color:#1d1a2e;padding:0 12px;border-radius:12px;display:inline-block;transform:rotate(-2deg)}
#intro .sub{font-weight:800;font-size:18px;color:var(--mut);margin:0 0 34px}
#start{background:var(--y);color:#1d1a2e;font:700 24px Fredoka,sans-serif;padding:14px 56px;min-height:60px}
</style>
<section id="intro">
<div class="logo" aria-hidden="true">1M</div>
<p class="wel">Bienvenido a</p>
<h1>A MILLION <span>FOR FREEDOM</span></h1>
<p class="sub">Un juego de finanzas por Erik Leon</p>
<button class="chunk" id="start" type="button">Empezar</button>
</section>
'''
R('<section id="hub">',INTRO+'<section id="hub">')
R("$(\"home\").style.display=id===\"hub\"?\"none\":\"\";","$(\"home\").style.display=id===\"hub\"||id===\"intro\"?\"none\":\"\";")
R('\nshow("hub");\n}\n</script>','\n$("start").addEventListener("click",()=>show("hub"));\nshow("intro");\n}\n</script>')

open('/home/claude/build/app.html','w',encoding='utf-8').write(s)
print("ok",len(s))
