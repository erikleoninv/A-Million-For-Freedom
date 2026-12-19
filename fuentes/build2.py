import json, re
from content import MODS
from lessons import LES
from charts import C
from sims import SIM
from glossary import GL
import build  # reutiliza P (ya comprobado) y QT; genera también la versión anterior sin tocar nada más
P, QT = build.P, build.QT
COL = build.COL
for a,b in [(0.99**10,0.904),(0.9**10,0.349)]: assert abs(a-b)<1e-3

U=[]; used=[set() for _ in MODS]; nq=0
for ui,(name,easy,med,hard) in enumerate(MODS):
    bank={"e":easy,"m":med,"h":hard}; L=[]
    for ln,cards,refs in LES[ui]:
        qs=[]
        for r in refs:
            if isinstance(r,str) and r[0]=="p":
                t,res,u,d,e=P[ui][int(r[1:])]; qs.append({"t":t,"r":res,"u":u,"d":d,"e":e})
            else:
                if isinstance(r,str): x=bank[r[0]][int(r[1:])]; used[ui].add(r)
                else: x=r
                o={"t":x[0],"o":x[1],"e":x[2]}
                if len(x)>3: o["g"]=x[3]
                assert len(set(x[1]))==4
                qs.append(o)
        cs=[[c[0],c[1]]+([C[c[2]]] if len(c)>2 else []) for c in cards]
        L.append({"n":ln,"t":cs,"q":qs}); nq+=len(qs)
    missing=[f"{k}{i}" for k in "emh" for i in range(10) if f"{k}{i}" not in used[ui]]
    assert not missing,(ui,missing)
    U.append({"n":name,"c":COL[ui],"L":L})

# Resultado de cada escenario del simulador (comprobación)
for s in SIM:
    if s["d"]=="none": print("sim", s["n"], "no operar"); continue
    st=s["st"][s["ok"]][0]; b=s["d"]=="buy"; res="abierta"
    for o,h,l,c in s["f"]:
        if (l<=st if b else h>=st): res="stop"; break
        if (h>=s["tg"] if b else l<=s["tg"]): res="objetivo"; break
    pips=round(abs(st-s["e"])/1e-4); tp=round(abs(s["tg"]-s["e"])/1e-4)
    print("sim", s["n"], res, pips, tp, round(100/(pips*10),3))
    for p,_ in s["st"]: assert (p<s["e"]) == b

J=lambda o: json.dumps(o,ensure_ascii=False,separators=(",",":"))
data=f"""// ======== DATOS DEL JUEGO ========
// U: unidades -> lecciones {{n: nombre, t: tarjetas de teoría [título, texto, gráfico?], q: preguntas}}.
// Pregunta tipo test: {{t, o:[CORRECTA, falsa, falsa, falsa], e, g?}}; de cálculo: {{t, r, u, d, e}}.
// Los identificadores son unidad.lección.posición: añade las preguntas nuevas al final de cada lección.
// Gráficos: velas generadas para formar cada patrón, nunca capturas reales.
const U={J(U)};
const P={J(P)};
const SIM={J(SIM)};
const QT={J(QT)};
const GL={J(sorted(GL,key=lambda x:x[0].lower()))};
"""
s=open("app.html",encoding="utf-8").read().replace("/*DATA*/",data)
open("index.html","w",encoding="utf-8").write(s)
print("lecciones",sum(len(u["L"]) for u in U),"preguntas",nq,"tarjetas",sum(len(l["t"]) for u in U for l in u["L"]),"bytes",len(s))
