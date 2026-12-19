# Escenarios del simulador (EUR/USD con velas generadas). Escala interna: 100 = 1,0800; 1 unidad = 10 pips.
# Cada plantilla se escribe en versión alcista; la bajista se obtiene reflejando los precios (x -> 200 - x).
from charts import path, vols, rsi, find

def fx(x): return round(1.08 + (x - 100) / 1000, 5)
def pr(x): return f"{fx(x):.4f}".replace(".", ",")
SWAP = {"Soporte": "Resistencia", "Resistencia": "Soporte", "Máximo anterior": "Mínimo anterior", "Clavicular": "Clavicular"}

def flip(c): return [200 - c[0], 200 - c[2], 200 - c[1], 200 - c[3]]
def build(n, ctx, vis, fut, d, why, E=None, stop=None, tg=None, sw=None, lines=(), vol=None, osc=None, bear=False):
    if bear:
        vis = [flip(c) for c in vis]; fut = [flip(c) for c in fut]
        E, tg = (None if E is None else 200 - E), (None if tg is None else 200 - tg)
        stop = None if stop is None else [(200 - p, w) for p, w in stop]
        lines = [(200 - p, SWAP.get(t, t)) for p, t in lines]
        d = {"buy": "sell", "sell": "buy"}.get(d, d)
        if osc: osc = {**osc, "v": [None if x is None else round(100 - x, 1) for x in osc["v"]]}
    s = {"n": n, "ctx": ctx, "v": [[fx(a) for a in c] for c in vis], "f": [[fx(a) for a in c] for c in fut], "d": d, "why": why}
    if lines: s["h"] = [[fx(p), f"{t} {pr(p)}"] for p, t in lines]
    if vol: s["vol"] = vol
    if osc: s["o"] = osc
    if d != "none": s.update(e=fx(E), tg=fx(tg), ok=0, st=[[fx(p), w] for p, w in stop])
    return s

def W(bear, a, b): return b if bear else a  # texto alcista / bajista
SIM = []

def pullback(sd, win, bear):
    v = path(100, [(5, 105), (3, 103), (5, 108), (4, 105.2)], sd, 0.15, 0.25) + [[105.1, 105.6, 104.2, 105.5]]
    f = path(105.5, [(3, 106.6), (2, 106), (5, 110.2)], sd+1, 0.15, 0.25) if win else path(105.5, [(2, 106.3), (5, 102.6)], sd+1, 0.15, 0.25)
    SIM.append(build(W(bear, "Retroceso a un soporte en tendencia alcista", "Rebote a una resistencia en tendencia bajista"),
      W(bear, "Tendencia alcista en H4. El precio ha vuelto a la antigua resistencia, ahora soporte, y ha dejado un martillo.", "Tendencia bajista en H4. El precio ha rebotado hasta el antiguo soporte, ahora resistencia, y ha dejado una vela de rechazo con mecha superior larga."),
      v, f, "buy", W(bear, "Tendencia alcista, retroceso a un soporte que antes fue resistencia y vela de rechazo: compra a favor de tendencia.", "Tendencia bajista, retesteo de un soporte roto y vela de rechazo: venta a favor de tendencia."),
      105.5, [(103.5, W(bear, "Bajo el mínimo del martillo con margen: si cae ahí, la idea queda invalidada.", "Por encima de la mecha de rechazo con margen: si sube ahí, la idea queda invalidada.")), (105.3, "A 2 pips de la entrada: dentro del ruido normal, saltará casi seguro."), (99.5, "60 pips: tan lejos que la relación beneficio/riesgo queda pésima.")],
      109.5, lines=[(105, "Soporte")], bear=bear))

def midrange(sd, bear):
    SIM.append(build("En mitad del rango", "El precio lleva semanas entre un soporte y una resistencia, y ahora está justo en medio.",
      path(100.4, [(5, 104.6), (5, 100.4), (5, 104.6), (4, 102.5)], sd, 0.18, 0.28), path(102.5, [(4, 104.4), (5, 100.6)], sd+1, 0.18, 0.28), "none",
      "En mitad del rango no hay ventaja: el stop natural queda lejos y el objetivo, cerca. Se espera a que el precio llegue a un extremo.",
      lines=[(105, "Resistencia"), (100, "Soporte")], bear=bear))

def rng(sd): return path(100.4, [(4, 104.6), (4, 100.5), (4, 104.6), (4, 100.6), (4, 104.5)], sd, 0.15, 0.25)
def breakout(sd, win, bear):
    v = rng(sd) + [[104.5, 106.2, 104.4, 106.0]]
    f = path(106, [(2, 105.4), (5, 110.4)], sd+1, 0.15, 0.25) if win else path(106, [(2, 106.6), (4, 103.4)], sd+1, 0.15, 0.25)
    SIM.append(build(W(bear, "Ruptura con volumen", "Ruptura bajista con volumen"),
      W(bear, "Rango de varias semanas. La última vela cierra por encima de la resistencia con el mayor volumen del periodo.", "Rango de varias semanas. La última vela cierra por debajo del soporte con el mayor volumen del periodo."),
      v, f, "buy", W(bear, "Cierre fuera del rango con un volumen muy superior a la media: ruptura con participación detrás.", "Cierre por debajo del rango con mucho volumen: ruptura bajista con participación detrás.") + ("" if win else " Aun así, muchas rupturas fallan."),
      106, [(104.0, "Dentro del rango, al otro lado de la vela de ruptura: si vuelve ahí, la ruptura ha fallado."), (105.8, "A 2 pips: el retesteo normal lo sacaría."), (99.0, "Al otro lado de todo el rango: 70 pips de riesgo.")],
      110, lines=[(105, "Resistencia")], vol=vols(21, 55, sd, {20: 170}), bear=bear))

def fakeout(sd, bear):
    SIM.append(build("¿Ruptura o trampa?", W(bear, "Rango de varias semanas. La última vela ha superado la resistencia, pero cierra dentro del rango, con una mecha larga y poco volumen.", "Rango de varias semanas. La última vela ha perforado el soporte, pero cierra dentro del rango, con una mecha larga y poco volumen."),
      rng(sd) + [[104.5, 106.3, 104.3, 104.9]], path(104.9, [(3, 103), (4, 100.8)], sd+1, 0.15, 0.25), "none",
      "No hay cierre fuera del nivel, la mecha muestra rechazo y el volumen es bajo: tiene más pinta de falsa ruptura que de ruptura. Mejor esperar.",
      lines=[(105, "Resistencia")], vol=vols(21, 55, sd, {20: 40}), bear=bear))

def double(sd, win, bear):
    v = path(107, [(6, 100), (4, 104), (4, 100), (4, 104.4)], sd, 0.15, 0.25)
    f = path(104.4, [(2, 103.7), (5, 108.8)], sd+1, 0.15, 0.25) if win else path(104.4, [(2, 105), (4, 101.8)], sd+1, 0.15, 0.25)
    SIM.append(build(W(bear, "Doble suelo roto", "Doble techo roto"),
      W(bear, "Dos mínimos casi iguales y el precio acaba de cerrar por encima del máximo intermedio.", "Dos máximos casi iguales y el precio acaba de cerrar por debajo del mínimo intermedio."),
      v, f, "buy", W(bear, "Doble suelo confirmado al cerrar sobre el máximo intermedio: señal de compra.", "Doble techo confirmado al cerrar bajo el mínimo intermedio: señal de venta."),
      104.4, [(102.4, "Al otro lado de la clavicular rota, con margen: si vuelve ahí, el patrón falla."), (104.2, "A 2 pips: el retesteo de la clavicular lo saltaría."), (95.0, "94 pips: imposible conseguir una buena relación beneficio/riesgo.")],
      108.4, lines=[(104, "Clavicular")], bear=bear))

def rsiext(bear):
    d = find(lambda s: {"v": (v := path(112, [(34, 100)], 600+s, 0.75, 0.35)), "r": rsi([x[3] for x in v])}, lambda d: all(x < 30 for x in d["r"][-6:]) and min(d["r"][14:]) > 10)
    v = d["v"][14:]; o = {"v": [round(x, 1) for x in d["r"][14:]], "n": "RSI 14", "lv": [30, 70]}
    SIM.append(build(W(bear, "RSI en sobreventa", "RSI en sobrecompra"),
      W(bear, "Tendencia bajista fuerte en diario. El RSI lleva varias velas por debajo de 30 y alguien en un foro dice que «ya no puede bajar más».", "Tendencia alcista fuerte en diario. El RSI lleva varias velas por encima de 70 y alguien en un foro dice que «ya no puede subir más»."),
      v, path(100, [(2, 100.8), (6, 97)], 650, 0.3, 0.3), "none",
      W(bear, "La sobreventa puede durar mucho en tendencias fuertes. Comprar solo por el RSI es ir contra la tendencia sin soporte ni señal de giro.", "La sobrecompra puede durar mucho en tendencias fuertes. Vender solo por el RSI es ir contra la tendencia sin resistencia ni señal de giro."),
      osc=o, bear=bear))

def flag(sd, win, bear):
    v = path(100, [(5, 108), (2, 107.1), (2, 107.7), (2, 106.7), (2, 107.3), (1, 108.2)], sd, 0.12, 0.22)
    f = path(108.2, [(2, 107.6), (5, 112.6)], sd+1, 0.15, 0.22) if win else path(108.2, [(2, 108.8), (4, 105.6)], sd+1, 0.15, 0.22)
    SIM.append(build(W(bear, "Bandera alcista", "Bandera bajista"),
      W(bear, "Tras un impulso fuerte al alza, el precio ha descansado en un canal pequeño a la baja y la última vela lo rompe hacia arriba.", "Tras una caída fuerte, el precio ha descansado en un canal pequeño al alza y la última vela lo rompe hacia abajo."),
      v, f, "buy", W(bear, "Bandera alcista: pausa tras un mástil fuerte y ruptura en la dirección del impulso.", "Bandera bajista: pausa tras un mástil fuerte y ruptura en la dirección del impulso."),
      108.2, [(106.2, "Al otro lado de la bandera, con margen."), (108.0, "A 2 pips: cualquier retroceso lo salta."), (99.5, "Al inicio del mástil: 87 pips de riesgo.")], 112.2, bear=bear))

def hch(sd, win, bear):
    v = path(107, [(4, 103), (3, 105), (4, 100), (4, 105), (3, 103.2), (3, 105.4)], sd, 0.15, 0.25)
    f = path(105.4, [(2, 104.8), (5, 109.8)], sd+1, 0.15, 0.25) if win else path(105.4, [(2, 106), (5, 102.6)], sd+1, 0.15, 0.25)
    SIM.append(build(W(bear, "Hombro-cabeza-hombro invertido", "Hombro-cabeza-hombro"),
      W(bear, "Tres mínimos, el central más bajo. El precio acaba de cerrar por encima de la clavicular.", "Tres máximos, el central más alto. El precio acaba de cerrar por debajo de la clavicular."),
      v, f, "buy", W(bear, "HCH invertido con cierre sobre la clavicular: compra de manual. Aun así, ningún patrón acierta siempre.", "HCH con cierre bajo la clavicular: venta de manual. Aun así, ningún patrón acierta siempre."),
      105.4, [(103.4, "Al otro lado de la clavicular y el último hombro, con margen."), (105.2, "A 2 pips: lo saltaría el retesteo."), (99.0, "Más allá de la cabeza: 64 pips de riesgo.")], 109.4,
      lines=[(105, "Clavicular")], bear=bear))

def news(sd, bear):
    v = path(100, [(5, 105), (3, 103), (5, 108), (4, 105.2)], sd, 0.15, 0.25) + [[105.1, 105.6, 104.2, 105.5]]
    f = [[105.5, 105.7, 101.9, 102.4], [102.4, 108.9, 102.2, 107.6], [107.6, 108.1, 104.6, 105.0], [105.0, 106.1, 104.4, 105.6], [105.6, 106.4, 105.2, 106.0]]
    SIM.append(build("Setup bonito… con dato a la vista",
      W(bear, "Retroceso a un soporte en tendencia alcista con martillo. Pero dentro de 10 minutos se publica el informe de empleo de EE. UU. (NFP).", "Rebote a una resistencia en tendencia bajista con vela de rechazo. Pero dentro de 10 minutos se publica el informe de empleo de EE. UU. (NFP)."),
      v, f, "none", "El setup es bueno, pero entrar justo antes de un dato fuerte es apostar: el spread se dispara, hay deslizamiento y el precio puede barrer el stop en ambos sentidos. Lo profesional es esperar a que pase el dato.",
      lines=[(105, "Soporte")], bear=bear))

def badrr(sd, bear):
    v = path(100, [(5, 105), (3, 103), (5, 108.3), (4, 105.5), (3, 107.5)], sd, 0.15, 0.25)
    SIM.append(build("Buena tendencia, mal sitio",
      W(bear, "Tendencia alcista. Quieres comprar ya en 1,0875 con el stop bajo el último mínimo, a 20 pips. El máximo anterior está a solo 8 pips.", "Tendencia bajista. Quieres vender ya en 1,0725 con el stop sobre el último máximo, a 20 pips. El mínimo anterior está a solo 8 pips."),
      v, path(107.5, [(2, 108.2), (5, 105.2)], sd+1, 0.15, 0.25), "none",
      "El primer obstáculo está a 8 pips y el stop a 20: arriesgas 20 para ganar 8 (0,4R). Con eso necesitarías acertar más del 71% de las veces. Mejor esperar a un retroceso o a la ruptura del máximo.",
      lines=[(108.3, "Máximo anterior")], bear=bear))

pullback(61, True, False); pullback(63, False, False); pullback(67, True, True); pullback(71, False, True)
midrange(65, False); midrange(83, True)
breakout(69, True, False); breakout(85, True, True); breakout(87, False, False)
fakeout(72, False); fakeout(89, True)
double(75, True, False); double(91, True, True); double(93, False, True)
rsiext(False); rsiext(True)
flag(79, True, False); flag(95, True, True); flag(97, False, True)
hch(81, False, False); hch(99, True, True)
news(101, False); news(103, True)
badrr(105, False); badrr(107, True)
assert abs(1/(1+0.4) - 0.714) < 1e-3
