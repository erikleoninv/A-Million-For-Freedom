# Velas generadas (nunca capturas reales). Formato de cada gráfico:
# {"v":[[o,h,l,c],...], "h":[[precio,"etiqueta"]], "t":[[i1,p1,i2,p2,ext]], "vol":[...], "o":{"v":[...],"n":"RSI","lv":[30,70]}}
import random

def R(x): return round(x, 2)

def path(start, legs, seed=1, noise=0.22, wick=0.35):
    r = random.Random(seed); p = start; out = []
    for steps, target in legs:
        for k in range(steps):
            rem = steps - k
            d = (target - p) / rem
            o = p
            c = target if rem == 1 else p + d + r.uniform(-noise, noise)
            h = max(o, c) + r.uniform(0.08, wick); l = min(o, c) - r.uniform(0.08, wick)
            out.append([R(o), R(h), R(l), R(c)]); p = c
    return out

def tl(v, i1, i2, kind, ext=None):
    k = 1 if kind == "h" else 2
    t = [i1, v[i1][k], i2, v[i2][k]]
    if ext is not None: t.append(ext)
    return t

def interp(way, n, seed=3, jit=1.5):
    r = random.Random(seed); out = []
    for i in range(n):
        for (a, va), (b, vb) in zip(way, way[1:]):
            if a <= i <= b:
                out.append(round(va + (vb - va) * (i - a) / (b - a) + (r.uniform(-jit, jit) if i not in (a, b) else 0), 1)); break
    return out

def ch(v, h=None, t=None, vol=None, o=None, a=None):
    d = {"v": v}
    if a: d["a"] = a
    if h: d["h"] = h
    if t: d["t"] = t
    if vol: d["vol"] = vol
    if o: d["o"] = o
    return d

def vols(n, base=60, seed=5, spikes=None, trend=0):
    r = random.Random(seed)
    out = [max(8, round(base + trend * i + r.uniform(-12, 12))) for i in range(n)]
    for i, val in (spikes or {}).items(): out[i] = val
    return out

C = {}
# --- Módulo 3: velas
C["doji"] = ch(path(100, [(8, 106)], 11) + [[106, 107, 105.0, 106.03]])
C["martillo"] = ch(path(108, [(8, 101)], 12) + [[100.9, 101.45, 98.6, 101.3]])
C["envolvente_alc"] = ch(path(108, [(7, 102)], 13) + [[102, 102.25, 101.2, 101.4], [101.15, 103.4, 101.0, 103.2]])
C["estrella_fugaz"] = ch(path(100, [(8, 107)], 14) + [[107.2, 109.6, 106.8, 106.95]])
C["estrella_manana"] = ch(path(106, [(6, 102)], 15) + [[102, 102.2, 99.6, 99.8], [99.45, 99.95, 98.9, 99.55], [99.8, 102.6, 99.6, 102.3]])
C["tres_soldados"] = ch(path(104, [(5, 101), (3, 100.2)], 16) + [[100.2, 101.7, 100.0, 101.5], [101.3, 103.1, 101.2, 102.9], [102.7, 104.6, 102.6, 104.4]])
C["lapida"] = ch(path(100, [(8, 107)], 17) + [[107.1, 109.5, 107.0, 107.12]])
C["envolvente_baj"] = ch(path(100, [(8, 107)], 18) + [[107, 107.95, 106.8, 107.6], [107.9, 108.1, 105.4, 105.6]], h=[[108.1, "Resistencia"]])
C["estrella_vesp"] = ch(path(101, [(7, 106)], 19) + [[106, 108.6, 105.9, 108.4], [108.7, 109.3, 108.4, 108.8], [108.5, 108.6, 105.8, 106.1]])
C["tres_cuervos"] = ch(path(101, [(7, 108)], 20) + [[108, 108.15, 106.3, 106.5], [106.7, 106.85, 104.9, 105.1], [105.3, 105.45, 103.4, 103.6]])
C["penetrante"] = ch(path(108, [(7, 103)], 21) + [[103, 103.2, 100.6, 100.8], [100.3, 102.5, 100.1, 102.3]])
C["pinzas_techo"] = ch(path(100, [(8, 107)], 22) + [[107, 109.0, 106.9, 108.8], [108.8, 109.02, 107.0, 107.2]])
C["harami_alc"] = ch(path(109, [(7, 104)], 23) + [[104, 104.1, 100.8, 101], [101.6, 102.4, 101.3, 102.1]])

# --- Módulo 4: estructura
C["rango"] = ch(path(100.4, [(5, 104.6), (5, 100.4), (5, 104.6), (5, 100.4), (5, 104.5), (3, 102.4)], 31, 0.18, 0.3), h=[[105, "Resistencia"], [100, "Soporte"]])
C["alcista"] = ch(path(100, [(5, 104), (4, 102), (5, 107), (4, 105), (5, 110), (4, 108), (4, 112)], 32))
v = path(100.4, [(4, 104.6), (4, 100.5), (4, 104.6), (3, 103.4), (2, 104.7)], 33, 0.18, 0.28)
C["falsa_ruptura"] = ch(v + [[104.7, 106.3, 104.5, 105.6], [105.6, 105.8, 103.2, 103.5], [103.5, 103.9, 102.1, 102.3]], h=[[105, "Resistencia"]])
C["retesteo"] = ch(path(100, [(4, 104.7), (3, 102.5), (3, 104.8), (4, 108), (3, 105.25), (4, 109)], 34, 0.18, 0.28), h=[[105, "Nivel clave"]])
v = path(112, [(4, 108), (3, 110), (4, 105), (3, 107.5), (4, 102), (3, 104.5), (3, 101)], 35, 0.18, 0.28)
C["bajista_linea"] = ch(v, t=[tl(v, 6, 13, "h", 23)])
C["rotura_estructura"] = ch(path(100, [(5, 105), (4, 102.5), (5, 108), (4, 105), (4, 107), (5, 103.5)], 36, 0.18, 0.28), h=[[105, "Mínimo previo"]])
C["soporte_resist"] = ch(path(108, [(5, 104.2), (4, 106.5), (4, 104.2), (4, 106.3), (5, 101.5), (4, 103.9), (4, 100.5)], 37, 0.18, 0.28), h=[[104, "Soporte anterior"]])

# --- Módulo 5: patrones chartistas
v = path(100, [(4, 104), (3, 102), (4, 107), (4, 102), (3, 104), (3, 101.2), (2, 100)], 41, 0.15, 0.28)
C["hch"] = ch(v, t=[tl(v, 6, 14, "l", 22)])
C["doble_techo"] = ch(path(100, [(6, 107), (4, 103), (4, 107), (5, 101.5)], 42, 0.18, 0.28), h=[[103, ""]])
C["doble_suelo"] = ch(path(107, [(6, 100), (4, 104), (4, 100), (5, 105.5)], 43, 0.18, 0.28), h=[[104, ""]])
C["bandera"] = ch(path(100, [(5, 108), (2, 107.1), (2, 107.7), (2, 106.7), (2, 107.3), (3, 110.5)], 44, 0.12, 0.25))
v = path(107, [(4, 103), (3, 105), (4, 100), (4, 105), (3, 103), (3, 105.8), (2, 107)], 45, 0.15, 0.28)
C["hch_inv"] = ch(v, t=[tl(v, 6, 14, "h", 22)])
v = path(106, [(4, 100.2), (4, 105), (4, 100.2), (3, 103.6), (3, 100.2), (2, 102.4), (2, 100.6)], 46, 0.15, 0.25)
C["triangulo_desc"] = ch(v, h=[[100, ""]], t=[tl(v, 7, 14, "h", 21)])
v = path(100, [(4, 104), (3, 102.6), (4, 106), (3, 105), (3, 107), (2, 106.3), (2, 107.5)], 47, 0.12, 0.22)
C["cuna"] = ch(v, t=[tl(v, 6, 13, "l", 20), tl(v, 3, 10, "h", 20)], vol=vols(len(v), 95, 7, trend=-2.8))
v = path(100, [(4, 104.6), (4, 100.5), (4, 104.6), (4, 100.6), (4, 104.5)], 48, 0.15, 0.25) + [[104.5, 107.2, 104.4, 107.0], [107.0, 108.0, 106.6, 107.8]]
C["ruptura_vol"] = ch(v, h=[[105, "Resistencia"]], vol=vols(len(v), 55, 9, {20: 175, 21: 120}))

# --- Módulo 6: indicadores
v = path(100, [(5, 106), (4, 103.2), (7, 107.5), (3, 105.5)], 51, 0.12, 0.25)
C["div_baj"] = ch(v, o={"v": interp([(0, 48), (4, 76), (8, 45), (15, 57), (18, 48)], len(v)), "n": "RSI", "lv": [30, 70]})
v = path(107, [(5, 101), (4, 103.8), (7, 99.5), (3, 101.5)], 52, 0.12, 0.25)
C["div_alc"] = ch(v, o={"v": interp([(0, 52), (4, 24), (8, 55), (15, 43), (18, 50)], len(v)), "n": "RSI", "lv": [30, 70]})
v = path(110, [(18, 98)], 53, 0.3, 0.3)
C["rsi_bajo"] = ch(v, o={"v": interp([(0, 45), (6, 31), (10, 26), (13, 22), (17, 24)], len(v), 4, 1.2), "n": "RSI", "lv": [30, 70]})

# ======== Gráficos de teoría con etiquetas (las preguntas usan las versiones sin etiquetas)
def A(v, i, kind, text):
    if kind == "u": return [i, v[i][1], text, "u"]
    if kind == "d": return [i, v[i][2], text, "d"]
def lab(key, ann, **extra):
    d = dict(C[key]); d["a"] = ann; d.update(extra); return d

def sma(c, n): return [None if i < n-1 else round(sum(c[i-n+1:i+1])/n, 3) for i in range(len(c))]
def ema(c, n):
    k = 2/(n+1); out = []; e = None
    for i, x in enumerate(c):
        if i < n-1: out.append(None); continue
        e = sum(c[:n])/n if i == n-1 else x*k + e*(1-k); out.append(e)
    return out
def rsi(c, n=14):
    out = [None]*len(c); g = l = 0
    for i in range(1, n+1):
        d = c[i]-c[i-1]; g += max(d, 0); l += max(-d, 0)
    g /= n; l /= n; out[n] = 100-100/(1+g/l) if l else 100
    for i in range(n+1, len(c)):
        d = c[i]-c[i-1]; g = (g*(n-1)+max(d, 0))/n; l = (l*(n-1)+max(-d, 0))/n
        out[i] = round(100-100/(1+g/l), 1) if l else 100
    return out
def cut(x, k): return [None if y is None else round(y, 3) for y in x[k:]]

# Anatomía y temporalidades (None = hueco sin vela)
C["anatomia"] = {"v": [None, [100, 106, 97, 104], None, None, [104, 107, 97.5, 99.5], None],
  "a": [[1, 106, "Máximo", "r"], [1, 104, "Cierre", "r"], [1, 100, "Apertura", "r"], [1, 97, "Mínimo", "r"],
        [4, 107, "Máximo", "r"], [4, 104, "Apertura", "r"], [4, 99.5, "Cierre", "r"], [4, 97.5, "Mínimo", "r"],
        [4, 105.5, "Mecha", "l"], [4, 101.8, "Cuerpo", "l"], [1, 97, "Alcista", "d"], [4, 97.5, "Bajista", "d"]]}
C["temporalidades"] = {"v": [[100, 101.5, 99.6, 101], [101, 102.2, 100.5, 101.8], [101.8, 102, 100.2, 100.6], [100.6, 101.9, 100.1, 101.6], None, None, [100, 102.2, 99.6, 101.6], None],
  "a": [[1, 100.1, "4 velas H1", "d"], [6, 99.6, "1 vela H4", "d"], [6, 102.2, "Mismo máximo y mínimo", "u"]]}
C["martillo_ctx"] = lab("martillo", [[len(C["martillo"]["v"])-1, 98.6, "Martillo en soporte", "d"]], h=[[98.9, "Soporte"]])

v = C["alcista"]["v"]
C["alcista_a"] = lab("alcista", [A(v, 13, "u", "Máx. mayor"), A(v, 22, "u", "Máx. mayor"), A(v, 8, "d", "Mín. mayor"), A(v, 17, "d", "Mín. mayor"), A(v, 26, "d", "Mín. mayor")])
v = C["bajista_linea"]["v"]
C["bajista_a"] = {"v": v, "a": [A(v, 6, "u", "Máx. menor"), A(v, 13, "u", "Máx. menor"), A(v, 10, "d", "Mín. menor"), A(v, 17, "d", "Mín. menor")]}
C["rango_op"] = {"v": C["rango"]["v"], "h": [[105, "Resistencia"], [100.1, "Compra cerca del soporte"], [99.5, "Stop"]], "a": [[13, 104.8, "Vender cerca del techo", "u"]]}
v = path(100, [(4, 104), (3, 102.5), (4, 106.5), (3, 105), (4, 109), (3, 107.5), (3, 110)], 91, 0.12, 0.22)
C["canal"] = ch(v, t=[tl(v, 6, 20, "l", 23), tl(v, 3, 17, "h", 23)])
v = path(100, [(10, 110), (6, 106.2), (3, 108)], 92, 0.15, 0.25)
C["fibo"] = ch(v, h=[[110, "Máximo"], [106.18, "38,2%"], [105, "50%"], [103.82, "61,8%"], [100, "Mínimo"]])
v = C["rotura_estructura"]["v"]
C["rotura_a"] = {"v": v, "a": [A(v, 13, "u", "Último máximo"), A(v, 17, "d", "Mín. creciente"), A(v, 21, "u", "Máx. más bajo"), A(v, 26, "d", "Lo pierde")]}

v = C["hch"]["v"]
C["hch_a"] = lab("hch", [A(v, 3, "u", "Hombro"), A(v, 10, "u", "Cabeza"), A(v, 17, "u", "Hombro"), A(v, 14, "d", "Clavicular"), A(v, 21, "d", "Ruptura")])
v = C["hch_inv"]["v"]
C["hch_inv_a"] = lab("hch_inv", [A(v, 3, "d", "Hombro"), A(v, 10, "d", "Cabeza"), A(v, 17, "d", "Hombro"), A(v, 14, "u", "Clavicular"), A(v, 21, "u", "Ruptura")])
v = C["doble_techo"]["v"]
C["doble_techo_a"] = lab("doble_techo", [A(v, 5, "u", "Techo 1"), A(v, 13, "u", "Techo 2"), A(v, 9, "d", "Mínimo intermedio"), A(v, 17, "d", "Confirmación")])
v = C["doble_suelo"]["v"]
C["doble_suelo_a"] = lab("doble_suelo", [A(v, 5, "d", "Suelo 1"), A(v, 13, "d", "Suelo 2"), A(v, 9, "u", "Máximo intermedio"), A(v, 17, "u", "Confirmación")])
v = C["bandera"]["v"]
C["bandera_a"] = lab("bandera", [A(v, 2, "d", "Mástil"), A(v, 8, "d", "Bandera"), A(v, 14, "u", "Ruptura")])
v = path(100.4, [(4, 104.6), (4, 100.5), (4, 104.6), (4, 100.6), (3, 104.5), (3, 107.5)], 93, 0.15, 0.25)
C["rectangulo"] = ch(v, h=[[105, "Techo"], [100, "Suelo"]], a=[A(v, 21, "u", "Ruptura")])
v = path(108, [(6, 102), (4, 101.6), (6, 108), (3, 106.6), (3, 110.5)], 94, 0.15, 0.25)
C["taza"] = ch(v, h=[[108.3, "Borde"]], a=[A(v, 8, "d", "Taza"), A(v, 18, "d", "Asa"), A(v, 21, "u", "Ruptura")])
v = path(100, [(4, 105), (4, 101), (4, 105), (3, 102.5), (3, 105), (2, 103.6), (2, 104.8)], 95, 0.15, 0.25)
C["triangulo_asc"] = ch(v, h=[[105.2, "Techo plano"]], t=[tl(v, 7, 14, "l", 21)], a=[A(v, 14, "d", "Mínimos crecientes")])
C["triangulo_desc_a"] = lab("triangulo_desc", [A(C["triangulo_desc"]["v"], 14, "u", "Máximos decrecientes")], h=[[100, "Suelo plano"]])
v = path(100, [(4, 108), (4, 101), (4, 106.5), (3, 102.5), (3, 105.5), (2, 103.4), (2, 104.6)], 96, 0.15, 0.25)
C["triangulo_sim"] = ch(v, t=[tl(v, 3, 11, "h", 21), tl(v, 7, 14, "l", 21)])
C["cuna_a"] = lab("cuna", [A(C["cuna"]["v"], 16, "u", "Impulsos cada vez menores")])
v = path(110, [(14, 100.5)], 97, 0.25, 0.3) + [[100.5, 101.2, 96.8, 100.6], [100.6, 101.8, 100.2, 101.5], [101.5, 102.6, 101.1, 102.3]]
C["capitulacion"] = ch(v, vol=vols(len(v), 55, 98, {14: 190, 15: 110}), a=[A(v, 14, "d", "Capitulación")])

# Indicadores calculados de verdad sobre las velas generadas
v = path(100, [(22, 110), (14, 104.5), (24, 112)], 99, 0.35, 0.35); c = [x[3] for x in v]
s10, s20 = sma(c, 10), sma(c, 20); K = 20
d = [None if a is None or b is None else a-b for a, b in zip(s10, s20)]
cr = [i for i in range(K+1, len(c)) if d[i-1] is not None and d[i] is not None and (d[i-1] > 0) != (d[i] > 0)]
C["medias"] = {"v": v[K:], "ml": [[cut(s10, K), "#7c5cff", "Media de 10"], [cut(s20, K), "#ff8f3a", "Media de 20"]],
  "a": [[i-K, s10[i], "Cruce", "u" if d[i] > 0 else "d"] for i in cr[:2]]}
v = (path(100, [(12, 108), (8, 104)], 100, 0.45, 0.45) + path(104, [(18, 104.6)], 101, 0.1, 0.12)
     + path(104.6, [(12, 111)], 102, 0.3, 0.3)); c = [x[3] for x in v]
m = sma(c, 20); sd = [None if m[i] is None else (sum((x-m[i])**2 for x in c[i-19:i+1])/20)**.5 for i in range(len(c))]
up = [None if a is None else a+2*b for a, b in zip(m, sd)]; dn = [None if a is None else a-2*b for a, b in zip(m, sd)]
K = 19
C["bollinger"] = {"v": v[K:], "ml": [[cut(up, K), "#7c5cff", "Bandas (±2 desviaciones)"], [cut(m, K), "#ff8f3a", "Media de 20"], [cut(dn, K), "#7c5cff", "Bandas (±2 desviaciones)"]],
  "a": [[30-K+4, dn[34], "Estrechamiento", "d"]]}
v = path(100, [(25, 109), (15, 103), (22, 111), (12, 106)], 103, 0.35, 0.35); c = [x[3] for x in v]
e12, e26 = ema(c, 12), ema(c, 26); mac = [None if b is None else a-b for a, b in zip(e12, e26)]
st = 25; sig = [None]*len(c); k = 2/10
for i in range(st+8, len(c)):
    sig[i] = sum(mac[st:st+9])/9 if i == st+8 else mac[i]*k+sig[i-1]*(1-k)
K = 34
C["macd"] = {"v": v[K:], "m": {"l": cut(mac, K), "s": cut(sig, K), "hb": [None if a is None or b is None else round(a-b, 3) for a, b in zip(mac[K:], sig[K:])]}}
v = path(100, [(20, 106), (12, 101), (18, 107)], 104, 0.7, 0.4); c = [x[3] for x in v]
r = rsi(c); K = 14
C["rsi_real"] = {"v": v[K:], "o": {"v": cut(r, K), "n": "RSI 14", "lv": [30, 70]}}
assert all(x is not None for x in C["rsi_real"]["o"]["v"]) and C["medias"]["a"], "indicadores"
def last(key, n, text, kind="d"):
    v = C[key]["v"]; i = len(v) - n
    return lab(key, [[i, v[i][2] if kind == "d" else v[i][1], text, kind]])
C["doji_a"] = last("doji", 1, "Doji", "u")
C["martillo_a"] = last("martillo", 1, "Martillo")
C["estrella_fugaz_a"] = last("estrella_fugaz", 1, "Estrella fugaz", "u")
C["envolvente_alc_a"] = last("envolvente_alc", 1, "Envolvente alcista")
C["estrella_manana_a"] = last("estrella_manana", 2, "Estrella de la mañana")
C["penetrante_a"] = last("penetrante", 1, "Línea penetrante")

# ======== Indicadores reales para divergencias, estocástico y ATR
def find(make, ok, tries=400):
    for sd in range(1, tries):
        r = make(sd)
        if r and ok(r): return r
    raise SystemExit("sin semilla válida")

def div_bear(sd):
    v = path(100, [(16, 103), (6, 108), (4, 105.5), (9, 109)], 200+sd, 0.6, 0.35)
    c = [x[3] for x in v]; r = rsi(c); W = 14
    hi1 = max(range(18, 26), key=lambda i: v[i][1]); hi2 = max(range(28, len(v)), key=lambda i: v[i][1])
    return {"v": v, "r": r, "W": W, "i1": hi1, "i2": hi2}
def ok_bear(d):
    v, r = d["v"], d["r"]; return v[d["i2"]][1] > v[d["i1"]][1] + .3 and r[d["i2"]] < r[d["i1"]] - 8 and 65 < r[d["i1"]] < 92
def div_bull(sd):
    v = path(110, [(16, 107), (6, 102), (4, 104.5), (9, 101)], 400+sd, 0.6, 0.35)
    c = [x[3] for x in v]; r = rsi(c); W = 14
    lo1 = min(range(18, 26), key=lambda i: v[i][2]); lo2 = min(range(28, len(v)), key=lambda i: v[i][2])
    return {"v": v, "r": r, "W": W, "i1": lo1, "i2": lo2}
def ok_bull(d):
    v, r = d["v"], d["r"]; return v[d["i2"]][2] < v[d["i1"]][2] - .3 and r[d["i2"]] > r[d["i1"]] + 8 and 8 < r[d["i1"]] < 35
def pack(d, kind, labels):
    W = d["W"]; v = d["v"][W:]; o = {"v": cut(d["r"], W), "n": "RSI 14", "lv": [30, 70]}
    g = {"v": v, "o": o}
    if labels:
        k = 1 if kind == "u" else 2
        g["a"] = [[d["i1"]-W, d["v"][d["i1"]][k], "Máx. 1" if kind == "u" else "Mín. 1", kind], [d["i2"]-W, d["v"][d["i2"]][k], "Máx. 2" if kind == "u" else "Mín. 2", kind]]
        g["t"] = [[d["i1"]-W, d["v"][d["i1"]][k], d["i2"]-W, d["v"][d["i2"]][k]]]
        o["t"] = [d["i1"]-W, d["r"][d["i1"]], d["i2"]-W, d["r"][d["i2"]]]
    return g
DB = find(div_bear, ok_bear); DA = find(div_bull, ok_bull)
C["div_baj"] = pack(DB, "u", False); C["div_baj_a"] = pack(DB, "u", True)
C["div_alc"] = pack(DA, "d", False); C["div_alc_a"] = pack(DA, "d", True)

def strong_down(sd):
    v = path(112, [(34, 100)], 600+sd, 0.75, 0.35); r = rsi([x[3] for x in v]); return {"v": v, "r": r}
RB = find(strong_down, lambda d: all(x < 30 for x in d["r"][-6:]) and min(d["r"][14:]) > 10)
C["rsi_bajo"] = {"v": RB["v"][14:], "o": {"v": cut(RB["r"], 14), "n": "RSI 14", "lv": [30, 70]}}

v = path(100, [(18, 107), (10, 102), (16, 108)], 700, 0.5, 0.4); c = [x[3] for x in v]
K = [None if i < 13 else round((c[i]-min(x[2] for x in v[i-13:i+1]))/(max(x[1] for x in v[i-13:i+1])-min(x[2] for x in v[i-13:i+1]))*100, 1) for i in range(len(v))]
D = [None if i < 15 or K[i-2] is None else round(sum(K[i-2:i+1])/3, 1) for i in range(len(v))]
C["estocastico"] = {"v": v[15:], "o": {"v": cut(K, 15), "v2": cut(D, 15), "n": "Estocástico %K y %D", "lv": [20, 80]}}
v = path(100, [(18, 103, ), (16, 96)], 701, 0.25, 0.2) + path(96, [(16, 104)], 702, 1.1, 0.9)
tr = [v[0][1]-v[0][2]] + [max(v[i][1]-v[i][2], abs(v[i][1]-v[i-1][3]), abs(v[i][2]-v[i-1][3])) for i in range(1, len(v))]
atr = [None]*len(v); atr[13] = sum(tr[:14])/14
for i in range(14, len(v)): atr[i] = (atr[i-1]*13+tr[i])/14
C["atr"] = {"v": v[13:], "o": {"v": cut(atr, 13), "n": "ATR 14", "auto": 1}, "a": [[len(v)-13-8, v[-8][1], "Volatilidad en aumento", "u"]]}
C["estrella_vesp_a"] = last("estrella_vesp", 2, "Estrella vespertina", "u")
C["tres_cuervos_a"] = last("tres_cuervos", 2, "Tres cuervos negros", "u")
