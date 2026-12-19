# Convierte las preguntas de cálculo de las lecciones (teoría) en preguntas de 4 opciones.
# Las de la sección Práctica siguen siendo de escribir el número.
import random, zlib
def fmt(x, d, u):
    s = f"{x:,.{d}f}".replace(",", "X").replace(".", ",").replace("X", ".")
    ent = s.split(",")[0].replace("-", "")
    if len(ent) == 4 and "." in s.split(",")[0]: s = s.replace(".", "", 1)
    s = s.replace("-", "−")
    if not u: return s
    return s + ("%" if u == "%" else " " + u)
def opts(q):
    r, d, u = q["r"], q["d"], q["u"]
    rng = random.Random(zlib.crc32(q["t"].encode()))
    k = rng.choice([0, 1, 1, 2, 2, 3])  # cuántas opciones quedan por debajo de la correcta
    cands = []
    if 1900 < r < 2100 and d == 0 and not u:          # años
        lo, hi = [r - 1, r - 2, r - 5], [r + 1, r + 2, r + 5]
    elif d >= 4 and 0.3 < abs(r) < 5:                 # precios de divisas
        steps = [0.0010, 0.0020, 0.0025, 0.0050, 0.0100]
        lo = [r - s for s in steps]; hi = [r + s for s in steps]
    elif r == 0:
        b = 1 if d == 0 else 10 ** -d * 5
        lo, hi = [-b, -2 * b, -3 * b], [b, 2 * b, 3 * b]
    elif d == 0 and abs(r) < 12 and float(r).is_integer():
        lo = [r - 1, r - 2, r - 3]; hi = [r + 1, r + 2, r + 3]
        if r > 0: lo = [x for x in lo if x >= 0]
    else:
        lo = [r * m for m in (0.5, 0.75, 0.8, 0.9)]; hi = [r * m for m in (1.1, 1.2, 1.25, 1.5, 2)]
        if r < 0: lo, hi = hi, lo
    rng.shuffle(lo); rng.shuffle(hi)
    k = min(k, len(lo)); pick = lo[:k] + hi[:3 - k]
    if len(pick) < 3: pick += hi[3 - k:3 - k + (3 - len(pick))]
    right = fmt(r, d, u); out = []
    for x in pick + lo[k:] + hi[3 - k:]:
        f = fmt(x, d, u)
        if f != right and f not in out: out.append(f)
        if len(out) == 3: break
    n = 3
    while len(out) < 3:                                 # por si el redondeo repite valores
        f = fmt(r * (1 + 0.37 * n), d, u); n += 1
        if f != right and f not in out: out.append(f)
    return [right] + out
def convert(U):
    for u in U:
        for l in u["L"]:
            for i, q in enumerate(l["q"]):
                if "r" in q:
                    nq = {"t": q["t"], "o": opts(q), "e": q["e"]}
                    l["q"][i] = nq
