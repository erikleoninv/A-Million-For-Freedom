import json, sys, io, contextlib
# --- Trading: misma construcción que build2.py (sin tocar su contenido)
with contextlib.redirect_stdout(io.StringIO()):
    from content import MODS as TMODS
    from lessons import LES
    from charts import C
    from sims import SIM
    from glossary import GL
    import build
P_T, QT, COL_T = build.P, build.QT, build.COL
from quotes import QT
U_T=[]
for ui,(name,easy,med,hard) in enumerate(TMODS):
    bank={"e":easy,"m":med,"h":hard}; L=[]
    for ln,cards,refs in LES[ui]:
        qs=[]
        for r in refs:
            if isinstance(r,str) and r[0]=="p":
                t,res,u,d,e=P_T[ui][int(r[1:])]; qs.append({"t":t,"r":res,"u":u,"d":d,"e":e})
            else:
                x=bank[r[0]][int(r[1:])] if isinstance(r,str) else r
                o={"t":x[0],"o":x[1],"e":x[2]}
                if len(x)>3: o["g"]=x[3]
                qs.append(o)
        cs=[[c[0],c[1]]+([C[c[2]]] if len(c)>2 else []) for c in cards]
        L.append({"n":ln,"t":cs,"q":qs})
    U_T.append({"n":name,"c":COL_T[ui],"L":L})

# --- Ampliación de Trading: preguntas añadidas al final de lecciones existentes y lecciones nuevas al final de cada unidad
from trading2_a import TOP, NEW
from trading2_b import NEW_B
def cq(q):
    if q[0]=="c":
        _,t,r,u,d,e=q; return {"t":t,"r":round(float(r),max(d+2,4)),"u":u,"d":d,"e":e}
    t,c,f1,f2,f3,e=q; assert len({c,f1,f2,f3})==4,t; return {"t":t,"o":[c,f1,f2,f3],"e":e}
for (ui,li),qs in TOP.items():
    U_T[ui]["L"][li]["q"]+= [cq(q) for q in qs]
for ui,ls in list(NEW.items())+list(NEW_B.items()):
    for ln,cards,qs in ls:
        assert len(qs)==10,(ln,len(qs))
        U_T[ui]["L"].append({"n":ln,"t":cards,"q":[cq(q) for q in qs]})
for u in U_T:
    for l in u["L"]: assert len(l["q"])>=10,(u["n"],l["n"],len(l["q"]))
P_T=[list(p) for p in P_T]
for (ui,li),qs in TOP.items():
    P_T[ui]+=[[q[1],cq(q)["r"],q[3],q[4],q[5]] for q in qs if q[0]=="c"]
for ui,ls in list(NEW.items())+list(NEW_B.items()):
    for ln,cards,qs in ls: P_T[ui]+=[[q[1],cq(q)["r"],q[3],q[4],q[5]] for q in qs if q[0]=="c"]

# --- Módulos nuevos (EFA y Fundamentos)
from efa_u1 import U1,P1
from efa_u2_5 import U2,P2,U3,P3,U4,P4,U5,P5
from efa_u6_10 import U6,P6,U7,P7,U8,P8,U9,P9,U10,P10
from fund2_a import F1,F2,F3,F4
from fund2_b import F5,F6,F7,F8
COL=["#a8b8ff","#ffb4d9","#8fe3d6","#ffd23f","#c3a6ff","#ffb37a","#9ee59b","#ff9b9b","#8ccfff","#f3e57a"]
def rd(r,d): return round(float(r),max(d+2,4))
def conv(units):
    out=[]
    for ui,(name,lessons) in enumerate(units):
        L=[]
        for ln,cards,qs in lessons:
            Q=[]
            for q in qs:
                if q[0]=="c":
                    _,t,r,u,d,e=q; Q.append({"t":t,"r":rd(r,d),"u":u,"d":d,"e":e})
                else:
                    t,c,f1,f2,f3,e=q; assert len({c,f1,f2,f3})==4,t; Q.append({"t":t,"o":[c,f1,f2,f3],"e":e})
            assert all(len(c)==2 for c in cards),ln
            L.append({"n":ln,"t":cards,"q":Q})
        out.append({"n":name,"c":COL[ui%10],"L":L})
    return out
convP=lambda PS:[[[t,rd(r,d),u,d,e] for t,r,u,d,e in p] for p in PS]
from efa2_a import TOP as ETOP
from efa2_b import NEW as ENEW
_EU=[U1,U2,U3,U4,U5,U6,U7,U8,U9,U10]
_EU=[(n,[(ln,c,list(q)+ETOP.get((ui,li),[])) for li,(ln,c,q) in enumerate(ls)]+ENEW.get(ui,[])) for ui,(n,ls) in enumerate(_EU)]
U_E=conv(_EU); P_E=convP([P1,P2,P3,P4,P5,P6,P7,P8,P9,P10])
for u in U_E:
    for l in u["L"]: assert len(l["q"])>=10,(u["n"],l["n"],len(l["q"]))
U_F=conv([F1,F2,F3,F4,F5,F6,F7,F8]); P_F=[[] for _ in U_F]
for u in U_F:
    for l in u['L']: assert len(l['q'])==10,(u['n'],l['n'],len(l['q']))
# los ejercicios de cálculo de las lecciones también entran en la calculadora
for U,P in ((U_E,P_E),(U_F,P_F)):
    for ui,u in enumerate(U):
        for l in u["L"]:
            for q in l["q"]:
                if "r" in q: P[ui].append([q["t"],q["r"],q["u"],q["d"],q["e"]])
EX=[5]*10
for ui,u in enumerate(U_E): assert sum(1 for l in u["L"] for q in l["q"] if "o" in q)>=EX[ui]

from mcconv import convert
for _U in (U_F,U_T,U_E): convert(_U)
import importlib
def apply_fix(U,modname):
    try: F=importlib.import_module(modname).FIX
    except ModuleNotFoundError: return
    for k,v in F.items():
        ui,li,qi=map(int,k.split(".")); q=U[ui]["L"][li]["q"][qi]
        assert "o" in q and len(v)==3 and len({q["o"][0],*v})==4,(modname,k)
        q["o"]=[q["o"][0]]+v
apply_fix(U_F,"fix_fund"); apply_fix(U_T,"fix_trading"); apply_fix(U_E,"fix_efa")
import long_fe, gloss_fe
for _U,_D in ((U_F,long_fe.FUND),(U_E,long_fe.EFA)):
    for k,v in _D.items():
        ui,li,qi=map(int,k.split(".")); q=_U[ui]["L"][li]["q"][qi]
        assert "o" in q and v not in q["o"],k
        q["o"][1]=v
MODS=[
 {"id":"fund","v":2,"n":"Fundamentos","ic":"1","lv":"Empieza aquí","c":"#7ee2a8","d":"Ahorro, presupuesto, inflación, interés compuesto, deudas, bancos e inversión básica.",
  "h":"Tus <span>finanzas</span> desde cero","lead":"Lo que nadie te enseña en el colegio: controlar tu dinero, entender la inflación y el interés compuesto, usar bien la deuda y dar tus primeros pasos como inversor.",
  "calc":"Ejercicios de ahorro, inflación, interés compuesto, préstamos e inversión.","U":U_F,"P":P_F,"EX":[7,6,6,6,6,7,6,6],"glt":"Glosario de finanzas personales","GL":sorted(gloss_fe.GL_F,key=lambda x:x[0].lower())},
 {"id":"trading","n":"Trading","ic":"2","lv":"Especialidad","c":"#a8b8ff","d":"De cero a avanzado: velas, soportes, indicadores, forex, gestión del riesgo y simulador de EUR/USD.",
  "h":"Trading de cero a <span>avanzado</span>","lead":"Avanza lección a lección: primero aprendes con tarjetas y gráficos, después lo pones a prueba. Cada lección superada desbloquea la siguiente.",
  "calc":"Ejercicios por unidad: pips, margen, tamaño de posición, drawdown, esperanza… Escribes el número y se corrige al momento.","glt":"Diccionario del trader","U":U_T,"P":P_T,"EX":[5]*10,"SIM":SIM,"GL":sorted(GL,key=lambda x:x[0].lower())},
 {"id":"efa","n":"Certificación EFA","ic":"3","lv":"Nivel profesional","c":"#ffb37a","d":"Los 10 módulos de la guía EFA de EFPA España, con ejercicios de cálculo y simulacro de examen.",
  "h":"Prepara el <span>EFA</span>","lead":"Los 10 módulos de la certificación European Financial Advisor, basados en la guía V1/26. Las cifras normativas pueden cambiar: contrástalas con la guía vigente antes del examen.",
  "calc":"Ejercicios por módulo: capitalización, bonos, carteras, fondos, hipotecas, impuestos, jubilación…","U":U_E,"P":P_E,"glt":"Glosario EFA","GL":sorted(gloss_fe.GL_E,key=lambda x:x[0].lower()),"EX":EX},
]
J=lambda o: json.dumps(o,ensure_ascii=False,separators=(",",":"))
data=f"""// ======== DATOS DEL JUEGO ========
// MODS: módulos {{id, n, U: unidades, P: ejercicios, GL?: glosario, SIM?: simulador, EX?: preguntas por unidad en el simulacro}}.
// Unidad: {{n, c, L: lecciones {{n, t: tarjetas [título, texto, gráfico?], q: preguntas}}}}.
// Pregunta tipo test: {{t, o:[CORRECTA, falsa, falsa, falsa], e, g?}}; de cálculo: {{t, r, u, d, e}}.
// Identificadores: unidad.lección.posición dentro de cada módulo; añade preguntas nuevas al final de cada lección.
const MODS={J(MODS)};
const QT={J(QT)};
"""
s=open("app.html",encoding="utf-8").read().replace("/*DATA*/",data)
open("index.html","w",encoding="utf-8").write(s)
for m in MODS:
    nq=sum(len(l["q"]) for u in m["U"] for l in u["L"]); nl=sum(len(u["L"]) for u in m["U"])
    print(m["id"],"unidades",len(m["U"]),"lecciones",nl,"preguntas",nq,"tarjetas",sum(len(l["t"]) for u in m["U"] for l in u["L"]),"ejercicios",sum(len(p) for p in m["P"]))
print("bytes",len(s))
