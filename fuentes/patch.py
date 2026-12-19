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
#intro .logo{width:132px;height:132px;margin:0 auto 22px;border-radius:50%;background:#000;border:4px solid var(--line);box-shadow:0 6px 0 var(--line);display:block;object-fit:cover}
#intro .motto{font:600 italic 20px Fredoka,sans-serif;margin:0 0 22px}
#intro .wel{font:700 20px Fredoka,sans-serif;color:var(--mut);margin:0 0 6px}
#intro h1{font-size:clamp(40px,10vw,72px);line-height:1;margin:0 0 14px}
#intro h1 span{background:var(--y);color:#1d1a2e;padding:0 12px;border-radius:12px;display:inline-block;transform:rotate(-2deg)}
#intro .sub{font-weight:800;font-size:18px;color:var(--mut);margin:0 0 26px}
#start{background:var(--y);color:#1d1a2e;font:700 24px Fredoka,sans-serif;padding:14px 56px;min-height:60px}
</style>
<section id="intro">
<img class="logo" alt="Logo de Erik Leon" src="data:image/png;base64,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">
<p class="wel">Bienvenido a</p>
<h1>A MILLION <span>FOR FREEDOM</span></h1>
<p class="sub">Un juego de finanzas por Erik Leon</p>
<p class="motto">Mejor con un plan.</p>
<button class="chunk" id="start" type="button">Empezar</button>
</section>
'''
R('<section id="hub">',INTRO+'<section id="hub">')
R("$(\"home\").style.display=id===\"hub\"?\"none\":\"\";","$(\"home\").style.display=id===\"hub\"||id===\"intro\"?\"none\":\"\";")
R('\nshow("hub");\n}\n</script>','\n$("start").addEventListener("click",()=>show("hub"));\nshow("intro");\n}\n</script>')

# ---------- logo en la cabecera
s=re.sub(r'<span class="brand f"><svg width="36".*?</svg>','<span class="brand f"><img src="data:image/png;base64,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" alt="" width="36" height="36" style="border-radius:50%;border:2px solid #1d1a2e;flex:none">',s,count=1,flags=re.S)
# ---------- nombre del jugador
NAME='''<style>
#name{text-align:center;padding-top:8vh}
#name input{display:block;width:min(100%,360px);margin:0 auto 18px;min-height:56px;font:800 20px Nunito,sans-serif;padding:8px 16px;border:3px solid var(--line);border-radius:14px;background:var(--card);text-align:center}
#name .skip{background:none;border:0;font-weight:800;text-decoration:underline;color:var(--mut);min-height:44px;margin-top:10px;display:block;margin-inline:auto}
#hubname{background:none;border:0;font-weight:700;text-decoration:underline;color:var(--mut);min-height:44px;margin-top:18px}
</style>
<section id="name">
<h2 class="h">¿Cómo te llamas?</h2>
<p class="lead" style="margin-inline:auto">Lo usaremos de vez en cuando para felicitarte. Se guarda solo en este dispositivo.</p>
<form id="nform"><input id="nin" maxlength="24" autocomplete="given-name" placeholder="Tu nombre" aria-label="Tu nombre"><button class="go chunk" type="submit">Continuar</button></form>
<button class="skip" type="button" id="nskip">Prefiero no decirlo</button>
</section>
'''
R('<section id="hub">',NAME+'<section id="hub">')
R('<div class="mods" id="mods"></div>\n</section>','<div class="mods" id="mods"></div>\n<button id="hubname" type="button">Cambiar mi nombre</button>\n</section>')
R("$(\"home\").style.display=id===\"hub\"||id===\"intro\"?\"none\":\"\";","$(\"home\").style.display=id===\"hub\"||id===\"intro\"||id===\"name\"?\"none\":\"\";if(id===\"intro\")$(\"wel\").textContent=ST.name?`Hola de nuevo, ${ST.name}. Bienvenido a`:\"Bienvenido a\";")
R('<p class="wel">Bienvenido a</p>','<p class="wel" id="wel">Bienvenido a</p>')
R('$("start").addEventListener("click",()=>show("hub"));','$("start").addEventListener("click",()=>show(ST.name||ST.noname?"hub":"name"));\n$("nform").addEventListener("submit",e=>{e.preventDefault();const v=$("nin").value.trim().slice(0,24);if(!v){$("nin").focus();return}ST.name=v;delete ST.noname;save();show("hub")});\n$("nskip").addEventListener("click",()=>{ST.noname=1;delete ST.name;save();show("hub")});\n$("hubname").addEventListener("click",()=>{$("nin").value=ST.name||"";show("name")});')
# Felicitación con nombre solo en momentos destacados: pleno, corona o examen aprobado
R('$("verd").textContent=G.kind==="boss"&&r>=.8?"¡Corona!":G.kind==="exam"?(r>=.7?"¡Aprobado!":"Suspenso"):m[1];',
  '{let v=G.kind==="boss"&&r>=.8?"¡Corona!":G.kind==="exam"?(r>=.7?"¡Aprobado!":"Suspenso"):m[1];if(ST.name&&(v==="¡Corona!"||v==="¡Aprobado!"||(v==="¡Pleno!"&&G.kind==="lesson")))v=v.slice(0,-1)+", "+ST.name+"!";$("verd").textContent=v}')

exec(open('/home/claude/build/add_ux.py',encoding='utf-8').read())
exec(open('/home/claude/build/add_feat.py',encoding='utf-8').read())
open('/home/claude/build/app.html','w',encoding='utf-8').write(s)
print("ok",len(s))
