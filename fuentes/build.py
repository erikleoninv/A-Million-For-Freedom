import json, re
from content import MODS

def pip_eurusd_eur(rate): return 10 / rate

# Ejercicios prácticos: [enunciado, resultado, unidad, decimales, explicación]; el resultado se calcula aquí
P = [
[
 ["Una acción pasa de 50 € a 54 €. ¿Qué variación porcentual ha tenido?", (54-50)/50*100, "%", 2, "(54 − 50) / 50 × 100 = 8%."],
 ["Una acción cae de 80 € a 68 €. ¿Variación porcentual?", (68-80)/80*100, "%", 2, "(68 − 80) / 80 × 100 = −15%."],
 ["Un activo sube un 10% y después baja un 10%. ¿Resultado neto en %?", (1.1*0.9-1)*100, "%", 2, "1,10 × 0,90 = 0,99: pierdes un 1%."],
 ["Un índice cae un 20% y después sube un 20%. ¿Resultado neto en %?", (0.8*1.2-1)*100, "%", 2, "0,80 × 1,20 = 0,96: pierdes un 4%."],
 ["EUR/USD pasa de 1,0800 a 1,0908. ¿Variación porcentual?", (1.0908/1.08-1)*100, "%", 2, "1,0908 / 1,0800 − 1 = 1%."],
 ["Compras 100 acciones a 25 € y las vendes a 27,50 €. ¿Beneficio bruto en euros?", 100*(27.5-25), "€", 2, "100 × (27,50 − 25) = 250 €."],
],
[
 ["EUR/USD cotiza a 1,08500 / 1,08512. ¿Cuántos pips de spread hay?", (1.08512-1.08500)/0.0001, "pips", 1, "0,00012 / 0,0001 = 1,2 pips."],
 ["Spread de 1,2 pips en EUR/USD y operas 2 lotes. ¿Cuánto pagas de spread?", 1.2*10*2, "$", 2, "1,2 pips × 10 $ por pip y lote × 2 lotes = 24 $."],
 ["Comisión de 3,5 $ por lado y lote. Abres y cierras 2 lotes. ¿Comisión total?", 3.5*2*2, "$", 2, "3,5 × 2 lados × 2 lotes = 14 $."],
 ["1 lote de EUR/USD con spread de 0,3 pips y comisión de 7 $ ida y vuelta. ¿Coste total?", 0.3*10+7, "$", 2, "0,3 × 10 $ = 3 $ de spread + 7 $ de comisión = 10 $."],
 ["Spread de 1 pip y comisión de 7 $ por lote ida y vuelta en EUR/USD. ¿Cuántos pips debe avanzar el precio para cubrir costes?", 1+7/10, "pips", 1, "La comisión equivale a 7 / 10 = 0,7 pips; más 1 pip de spread = 1,7 pips."],
 ["Swap de −6,5 $ por lote y noche. Mantienes 0,5 lotes durante 3 noches sin triple swap. ¿Coste?", 6.5*0.5*3, "$", 2, "6,5 × 0,5 × 3 = 9,75 $."],
 ["Tu stop de venta en 1,0800 se ejecuta a 1,0796 con 1 lote de EUR/USD. ¿Cuánto te cuesta el deslizamiento?", 4*10, "$", 2, "4 pips × 10 $ = 40 $ más de lo previsto."],
],
[
 ["Vela de EUR/USD: apertura 1,0850, máximo 1,0900, mínimo 1,0820, cierre 1,0880. ¿Cuántos pips mide el cuerpo?", (1.0880-1.0850)/0.0001, "pips", 0, "Cierre − apertura = 0,0030 = 30 pips."],
 ["Misma vela (A 1,0850, M 1,0900, m 1,0820, C 1,0880). ¿Cuántos pips mide su rango total?", (1.0900-1.0820)/0.0001, "pips", 0, "Máximo − mínimo = 0,0080 = 80 pips."],
 ["Misma vela (cuerpo de 30 pips y rango de 80). ¿Qué porcentaje del rango ocupa el cuerpo?", 30/80*100, "%", 1, "30 / 80 = 37,5%."],
 ["Martillo: apertura 100, cierre 101, máximo 101,2 y mínimo 96. ¿Cuántas veces el cuerpo mide la sombra inferior?", (100-96)/(101-100), "veces", 1, "Sombra inferior = 100 − 96 = 4; cuerpo = 1; 4 veces (un martillo clásico pide al menos 2)."],
 ["Cuatro velas H1 con máximos 1,0830, 1,0850, 1,0848, 1,0835 y mínimos 1,0790, 1,0810, 1,0805, 1,0800. ¿Cuántos pips mide el rango de la vela H4 que forman?", (1.0850-1.0790)/0.0001, "pips", 0, "La vela H4 va del máximo más alto (1,0850) al mínimo más bajo (1,0790): 60 pips."],
 ["Vela con apertura 1,2650, máximo 1,2665, mínimo 1,2610 y cierre 1,2620. ¿Cuántos pips mide la sombra superior?", (1.2665-1.2650)/0.0001, "pips", 0, "Máximo − apertura (la apertura es el lado alto del cuerpo bajista) = 15 pips."],
],
[
 ["Impulso de 1,0800 a 1,1000. ¿A cuántos pips por debajo del máximo está el retroceso del 61,8%?", 200*0.618, "pips", 1, "200 pips × 0,618 = 123,6 pips (nivel 1,08764)."],
 ["Impulso de 150 pips. ¿Cuántos pips retrocede el nivel del 38,2%?", 150*0.382, "pips", 1, "150 × 0,382 = 57,3 pips."],
 ["Compras en 1,0850 con el soporte en 1,0820 y el stop 10 pips por debajo del soporte. ¿Distancia al stop en pips?", (1.0850-1.0810)/0.0001, "pips", 0, "Stop en 1,0810: 1,0850 − 1,0810 = 40 pips."],
 ["Rango 1,0800-1,0900. Compras en 1,0810, stop en 1,0790 y objetivo en 1,0890. ¿Relación beneficio/riesgo?", (1.0890-1.0810)/(1.0810-1.0790), ": 1", 1, "Beneficio 80 pips / riesgo 20 pips = 4."],
 ["Una línea de tendencia pasa por 1,0800 en la vela 0 y por 1,0850 en la vela 10. ¿A cuántos pips sobre 1,0800 estará en la vela 16?", 50/10*16, "pips", 0, "Pendiente de 5 pips por vela × 16 = 80 pips (1,0880)."],
 ["Vendes en el retesteo de un soporte roto en 1,0950, stop en 1,0975 y objetivo en el siguiente soporte, 1,0880. ¿Beneficio/riesgo?", (1.0950-1.0880)/(1.0975-1.0950), ": 1", 1, "70 pips de objetivo / 25 de riesgo = 2,8."],
],
[
 ["HCH con cabeza en 1,1250 y clavicular en 1,1080. Vendes en 1,1070 con stop en 1,1160 y objetivo clásico. ¿Beneficio/riesgo?", (1.1070-(1.1080-0.0170))/(1.1160-1.1070), ": 1", 2, "Objetivo = 1,1080 − 170 pips = 1,0910. Beneficio 160 / riesgo 90 = 1,78."],
 ["Doble suelo con mínimos en 42 € y máximo intermedio en 48 €. ¿Qué subida en % hay desde la ruptura hasta el objetivo clásico?", 6/48*100, "%", 2, "Altura 6 €: objetivo 54 €. (54 − 48) / 48 = 12,5%."],
 ["Bandera con mástil de 120 pips. Entras en la ruptura con stop 40 pips por debajo. ¿Beneficio/riesgo con el objetivo del mástil?", 120/40, ": 1", 1, "120 / 40 = 3."],
 ["Volumen medio de 20 sesiones: 1,2 millones. La sesión de ruptura negocia 3 millones. ¿Cuántas veces la media?", 3/1.2, "veces", 2, "3 / 1,2 = 2,5 veces."],
 ["OBV que parte de 0. Día 1 cierra al alza con 1.000; día 2 a la baja con 800; día 3 al alza con 1.200. ¿OBV final?", 1000-800+1200, "", 0, "+1.000 − 800 + 1.200 = 1.400."],
 ["Triángulo ascendente con resistencia en 1,0950 y base de 70 pips de altura. ¿Objetivo en pips por encima de la resistencia?", 70, "pips", 0, "Se proyecta la altura de la base desde la ruptura: 70 pips (1,1020)."],
],
[
 ["Últimos cinco cierres: 102, 104, 101, 105 y 108. ¿Media móvil simple de 5?", (102+104+101+105+108)/5, "", 2, "Suma 520 / 5 = 104."],
 ["¿Cuál es el factor de suavizado de una media exponencial de 9 periodos? (2 / (N + 1))", 2/(9+1), "", 2, "2 / 10 = 0,2."],
 ["EMA 9 anterior = 100 y nuevo cierre = 110. ¿Nueva EMA?", 100+0.2*(110-100), "", 2, "100 + 0,2 × (110 − 100) = 102."],
 ["Media de subidas 1,5 y media de bajadas 0,5. ¿RSI?", 100-100/(1+1.5/0.5), "", 2, "RS = 3; RSI = 100 − 100 / 4 = 75."],
 ["Media de 20 en 100 y desviación típica de 2,5. ¿Banda superior de Bollinger (2 desviaciones)?", 100+2*2.5, "", 2, "100 + 2 × 2,5 = 105."],
 ["ATR de 50 pips. Pones el stop a 1,5 ATR. ¿Distancia en pips?", 1.5*50, "pips", 0, "1,5 × 50 = 75 pips."],
 ["Cierre 108; máximo y mínimo de 14 periodos: 120 y 100. ¿%K del estocástico?", (108-100)/(120-100)*100, "", 1, "(108 − 100) / (120 − 100) × 100 = 40."],
 ["EMA 12 en 1,0875 y EMA 26 en 1,0850. ¿Valor de la línea MACD en pips?", (1.0875-1.0850)/0.0001, "pips", 0, "0,0025 = 25 pips."],
],
[
 ["¿Cuánto vale un pip con 0,3 lotes de EUR/USD?", 0.3*10, "$", 2, "0,3 × 10 $ = 3 $."],
 ["Margen para 1 lote de EUR/USD a 1,1000 con apalancamiento 30:1 (límite ESMA para minoristas en pares mayores):", 110000/30, "$", 2, "Nominal 110.000 $ / 30 = 3.666,67 $."],
 ["Margen para 0,5 lotes de GBP/USD a 1,2600 con 30:1:", 50000*1.26/30, "$", 2, "50.000 × 1,26 = 63.000 $ / 30 = 2.100 $."],
 ["Valor del pip con 1 lote de USD/JPY a 150,00:", 1000/150, "$", 2, "1.000 yenes / 150 = 6,67 $."],
 ["Valor del pip en euros con 1 lote de EUR/USD a 1,0800:", pip_eurusd_eur(1.08), "€", 2, "10 $ / 1,08 = 9,26 €."],
 ["Cuenta de 4.000 $ y 0,8 lotes de EUR/USD a 1,1000. ¿Apalancamiento efectivo?", 80000*1.1/4000, ": 1", 1, "Nominal 88.000 $ / 4.000 $ = 22."],
 ["Compras 0,4 lotes de EUR/USD a 1,0850 y cierras a 1,0912. ¿Beneficio?", (1.0912-1.0850)/0.0001*4, "$", 2, "62 pips × 4 $ por pip = 248 $."],
 ["Capital (equity) de 5.000 $ y margen usado de 2.000 $. ¿Nivel de margen?", 5000/2000*100, "%", 1, "5.000 / 2.000 × 100 = 250%."],
 ["Margen requerido de 3.000 $. Con la regla ESMA de cierre al 50%, ¿con qué capital se cerrarían tus posiciones?", 3000*0.5, "$", 2, "50% de 3.000 $ = 1.500 $."],
],
[
 ["Cuenta de 10.000 $, riesgo del 1% y stop de 25 pips en EUR/USD. ¿Tamaño en lotes?", 100/(25*10), "lotes", 2, "100 $ / (25 × 10 $) = 0,4 lotes."],
 ["Cuenta de 20.000 $, riesgo del 0,5% y stop de 40 pips en EUR/USD. ¿Tamaño en lotes?", 100/(40*10), "lotes", 2, "100 $ / (40 × 10 $) = 0,25 lotes."],
 ["Cuenta en euros de 8.000 €, riesgo del 1%, stop de 16 pips en EUR/USD a 1,1000. ¿Tamaño en lotes?", 80/(16*pip_eurusd_eur(1.1)), "lotes", 2, "Pip por lote = 10 / 1,1 = 9,09 €; 80 / (16 × 9,09) = 0,55 lotes."],
 ["Tras perder un 30%, ¿qué ganancia necesitas para recuperar el capital inicial?", (1/0.7-1)*100, "%", 2, "1 / 0,7 − 1 = 42,86%."],
 ["Tras perder un 50%, ¿qué ganancia necesitas para recuperarte?", (1/0.5-1)*100, "%", 2, "1 / 0,5 − 1 = 100%."],
 ["Entrada en 1,0850, stop en 1,0820 y objetivo en 1,0940. ¿Relación beneficio/riesgo?", (1.0940-1.0850)/(1.0850-1.0820), ": 1", 1, "90 pips / 30 pips = 3."],
 ["Con una relación beneficio/riesgo de 1,5, ¿qué porcentaje de aciertos mínimo necesitas para no perder?", 1/(1+1.5)*100, "%", 2, "1 / (1 + 1,5) = 40%."],
 ["La cuenta sube a 15.000 € y luego cae a 12.000 €. ¿Drawdown en %?", (15000-12000)/15000*100, "%", 2, "3.000 / 15.000 = 20%."],
 ["Diez pérdidas seguidas arriesgando el 2% del capital vivo en cada una. ¿Pérdida total en %?", (1-0.98**10)*100, "%", 2, "1 − 0,98^10 = 18,29%."],
 ["Kelly con un 55% de aciertos y pagos 1:1 (b = 1). ¿Fracción en %?", (0.55-0.45/1)*100, "%", 2, "f = p − q / b = 0,55 − 0,45 = 10%."],
],
[
 ["45% de aciertos, ganancia media de 150 $ y pérdida media de 100 $. ¿Esperanza por operación?", 0.45*150-0.55*100, "$", 2, "0,45 × 150 − 0,55 × 100 = 67,5 − 55 = 12,5 $."],
 ["30% de aciertos con una ganancia media de 3R y pérdidas de 1R. ¿Esperanza en R?", 0.3*3-0.7*1, "R", 2, "0,9 − 0,7 = 0,2R."],
 ["Ganancias brutas de 7.500 $ y pérdidas brutas de 5.000 $. ¿Profit factor?", 7500/5000, "", 2, "7.500 / 5.000 = 1,5."],
 ["Con una relación beneficio/riesgo de 1:2, ¿porcentaje de aciertos mínimo para no perder (sin costes)?", 1/(1+2)*100, "%", 2, "1 / 3 = 33,33%."],
 ["Con una relación beneficio/riesgo de 1:3, ¿porcentaje de aciertos mínimo para no perder?", 1/(1+3)*100, "%", 2, "1 / 4 = 25%."],
 ["Esperanza de 0,2R, riesgo de 50 $ por operación y 200 operaciones. ¿Beneficio esperado?", 0.2*50*200, "$", 2, "0,2 × 50 $ × 200 = 2.000 $ (es una media; el resultado real variará)."],
 ["Stop de 20 pips, objetivo de 40 y 2 pips de coste por operación. ¿Porcentaje de aciertos mínimo para no perder?", (20+2)/((40-2)+(20+2))*100, "%", 2, "Ganancia neta 38, pérdida neta 22: 22 / (38 + 22) = 36,67%."],
],
[
 ["Tipo nominal del 4% e inflación del 2,5%. ¿Tipo real aproximado?", 4-2.5, "%", 2, "Aproximación: 4 − 2,5 = 1,5%."],
 ["Diferencial de tipos del 3% anual sobre 100.000 $, sin costes del bróker. ¿Carry anual?", 100000*0.03, "$", 2, "100.000 × 3% = 3.000 $ al año, si el tipo de cambio no se mueve."],
 ["Consenso del NFP: 180.000 empleos. Dato real: 250.000. ¿Sorpresa en % sobre el consenso?", (250000-180000)/180000*100, "%", 2, "70.000 / 180.000 = 38,89%."],
 ["El índice de precios pasa de 110 a 113,3 en un año. ¿Inflación?", (113.3/110-1)*100, "%", 2, "113,3 / 110 − 1 = 3%."],
 ["0,5 lotes de EUR/USD con stop a 20 pips; en una noticia se ejecuta a 32 pips. ¿Pérdida real?", 32*5, "$", 2, "32 pips × 5 $ = 160 $, en vez de los 100 $ previstos."],
 ["Pierdes 4 operaciones arriesgando el 1% y, para recuperar, arriesgas el 3% en la quinta y también pierdes. ¿Pérdida total en %?", (1-0.99**4*0.97)*100, "%", 2, "1 − 0,99^4 × 0,97 = 6,82%: el revenge trading casi duplica el daño."],
],
]

# Comprobaciones de los resultados numéricos clave
import math
assert abs(P[6][1][1]-3666.6667)<1e-3 and abs(P[7][2][1]-0.55)<1e-9 and abs(P[7][3][1]-42.857)<1e-2
assert abs(1.1-0.02*0.618-1.08764)<1e-9                      # Fibonacci de la pregunta 4
assert abs(108500/30-3616.6667)<1e-3 and abs(1000/150-6.6667)<1e-3 and abs(10/1.085-9.2166)<1e-3
assert abs(100/(20*10/1.08)-0.54)<0.005 and abs(100/(50*1000/150)-0.30)<1e-9
assert abs(0.98**10-0.8171)<1e-3 and abs(0.5**5-0.03125)<1e-12 and abs((0.5-0.5/2)-0.25)<1e-12
assert abs(0.55*80-0.45*100+1)<1e-9 and abs(0.35*3-0.65-0.40)<1e-9 and abs(0.4*2-0.6-0.2)<1e-9
assert abs(1/0.4-1-1.5)<1e-9 and abs(1/0.8-1-0.25)<1e-9 and abs((12000-9000)/12000-0.25)<1e-9
for mod in P:
    for e in mod:
        e[1] = round(e[1], 6); assert isinstance(e[1], float) or isinstance(e[1], int)

assert len(MODS) == 10 and len(P) == 10
M, LV, H = [], [], []
for name, easy, med, hard in MODS:
    assert len(easy) >= 10 and len(med) >= 10 and len(hard) >= 10, name
    for x in easy + med + hard:
        assert len(x[1]) == 4 and len(set(x[1])) == 4, x[0]
    M.append({"n": name, "q": easy + med})
    LV.append("1" * len(easy) + "2" * len(med))
    H.append(hard)

EX = [3, 4, 4, 4, 4, 5, 6, 8, 6, 6]
assert sum(EX) == 50
COL = ["#a8b8ff", "#ffb4d9", "#8fe3d6", "#ffd23f", "#c3a6ff", "#ffb37a", "#9ee59b", "#ff9b9b", "#8ccfff", "#f3e57a"]

QT = [
 ["No hay nada nuevo en Wall Street. No puede haberlo, porque la especulación es tan vieja como las montañas.", "Edwin Lefèvre · Reminiscences of a Stock Operator, 1923"],
 ["Nunca fue mi forma de pensar lo que me hizo ganar mucho dinero. Siempre fue quedarme quieto.", "Edwin Lefèvre · Reminiscences of a Stock Operator, 1923"],
 ["El principal problema del inversor, e incluso su peor enemigo, probablemente sea él mismo.", "Benjamin Graham · The Intelligent Investor, edición revisada de 1973"],
 ["Hay que tener miedo cuando los demás son codiciosos y ser codicioso solo cuando los demás tienen miedo.", "Warren Buffett · Carta a los accionistas de Berkshire Hathaway, 1986"],
 ["A corto plazo, el mercado es una máquina de votar; a largo plazo, es una máquina de pesar.", "Benjamin Graham, citado por Warren Buffett · Carta a los accionistas de Berkshire Hathaway, 1993"],
 ["El precio es lo que pagas; el valor es lo que obtienes.", "Benjamin Graham, citado por Warren Buffett · Carta a los accionistas de Berkshire Hathaway, 2008"],
 ["Los inversores deberían recordar que la emoción y los gastos son sus enemigos.", "Warren Buffett · Carta a los accionistas de Berkshire Hathaway, 2004"],
 ["Los elementos de un buen trading son: uno, cortar las pérdidas; dos, cortar las pérdidas; y tres, cortar las pérdidas.", "Ed Seykota, entrevistado por Jack D. Schwager · Market Wizards, 1989"],
]

J = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))
data = f"""// ======== DATOS DEL JUEGO: trading de cero a avanzado ========
// Cada pregunta: [enunciado, [CORRECTA, falsa, falsa, falsa], explicación, gráfico opcional].
// Gráfico: {{v:[[apertura,máximo,mínimo,cierre],...], h:[[precio,"etiqueta"]], t:[[i1,p1,i2,p2,extender_hasta]], vol:[...], o:{{v:[...],n:"RSI",lv:[30,70]}}}}
// Velas generadas para formar cada patrón, no capturas de gráficos reales.
// Las preguntas nuevas se añaden al final de cada lista para no descolocar «Mis fallos».
const M={J(M)};
const LV={J(LV)};
const H={J(H)};
const X=[[],[],[],[],[],[],[],[],[],[]];
const P={J(P)};
const COL={J(COL)};
const EX={J(EX)}; // preguntas de cada módulo en el examen; la suma es el total
"""

s = open("plantilla.html", encoding="utf-8").read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, (a[:60], s.count(a)); s = s.replace(a, b)

rep("<title>Test EFA por módulos</title>", "<title>Trading de cero a avanzado</title>")
s = re.sub(r'<meta name="claude:search" content="[^"]*">', '<meta name="claude:search" content="Juego de estudio de trading que lleva de cero a nivel avanzado en diez módulos: mercados, órdenes y costes, velas japonesas, soportes, patrones chartistas, indicadores, forex, gestión del riesgo, estrategias y psicología. Tiene tests por módulo y dificultad con pistas, preguntas con gráficos de velas, ejercicios de cálculo, un examen ponderado de 50 preguntas y repaso de fallos. Estilo colorido tipo quiz o trivial, con repaso de errores al estilo Duolingo.">', s)
s = re.sub(r'<span class="brand f"><svg.*?</svg>Test EFA</span>', '<span class="brand f"><svg width="36" height="36" viewBox="0 0 36 36" aria-hidden="true"><circle cx="18" cy="18" r="15" fill="#fff" stroke="#1d1a2e" stroke-width="3"/><path d="M12 9v18M24 7v16" stroke="#1d1a2e" stroke-width="2"/><rect x="9" y="13" width="6" height="9" rx="1" fill="#ff5d5d" stroke="#1d1a2e" stroke-width="2"/><rect x="21" y="10" width="6" height="9" rx="1" fill="#1fb86a" stroke="#1d1a2e" stroke-width="2"/></svg>Test Trading</span>', s, flags=re.S)
rep("Entrena por módulos, haz un examen completo o limpia tus fallos. Con un 70% se aprueba el examen real.", "Diez módulos de cero a avanzado. Entrena, haz el examen o limpia tus fallos. Aprobado con un 70%; nivel avanzado desde el 85%.")
rep("50 preguntas repartidas como en el examen real, sin pistas y con nota por módulo.", "50 preguntas con más peso en riesgo, forex y estrategias, sin pistas y con tu nivel.")
rep("El test es de opciones; en la práctica escribes tú el resultado, como en la segunda parte del examen.", "El test es de opciones; en la práctica escribes tú el resultado del cálculo.")
rep("Matices, normativa y algún cálculo sencillo.", "Matices, gráficos y algún cálculo sencillo.")
rep("Cálculos tipo examen y trampas de detalle.", "Cálculos, gráficos y trampas de detalle.")
rep("50 preguntas de todos los niveles, repartidas según el peso de cada módulo. Sin pistas. Se aprueba con 35 aciertos.", "50 preguntas de todos los niveles, repartidas según el peso de cada módulo. Sin pistas. Aprobado con 35 aciertos (70%); nivel avanzado desde 43 (85%).")
rep('<small>Citas traducidas al español; la fuente original va al pie de cada una.</small>', '<small>Citas traducidas al español; la fuente original va al pie de cada una. Juego educativo: no es asesoramiento ni promete rentabilidad. Antes de arriesgar dinero, opera en demo con un plan y un diario.</small>')
rep('<div class="qcard chunk"><span class="num" id="count"></span><div class="qt" id="qt"></div></div>', '<div class="qcard chunk"><span class="num" id="count"></span><div class="chart" id="chart"></div><div class="qt" id="qt"></div></div>')
rep("#hint:disabled{opacity:.35;cursor:default;transform:none}", "#hint:disabled{opacity:.35;cursor:default;transform:none}\n.chart{background:#fff;border:3px solid #1d1a2e;border-radius:12px;padding:6px;margin:8px 0 16px}.chart svg{display:block;width:100%;height:auto}.it .chart{max-width:520px;margin:8px 0}")
s = re.sub(r"// ======== DATOS DEL JUEGO.*?(?=const LVN=)", lambda m: data, s, flags=re.S)
s = re.sub(r"const QT=\[.*?\n\];", lambda m: "const QT=" + J(QT) + ";", s, flags=re.S)
rep('const KEY="efa-fallos";', 'const KEY="trading-fallos";')
rep('"Ejercicios de cálculo con respuesta numérica. El módulo 9 es teórico y no tiene."', '"Ejercicios de cálculo con respuesta numérica en los diez módulos."')
rep('const MSG=[[1,"¡Pleno!","Ni una mancha. Si sigues así, el examen va a ser un trámite."],[.8,"¡Muy bien!","Aprobado con margen. Repasa los fallos y a por el pleno."],[.7,"Aprobado justo","Estás en el 70% del examen real. Un empujón más y vas sobrado."]',
    'const MSG=[[1,"¡Pleno!","Ni una mancha. Este nivel ya es tuyo."],[.8,"¡Muy bien!","Aprobado con margen. Repasa los fallos y a por el pleno."],[.7,"Aprobado justo","Llegas al 70%, el aprobado. Un empujón más y vas sobrado."]')
rep('`${r>=.7?"Aprobarías":"No llegarías al aprobado"}: hacen falta 35 aciertos.`',
    '`Nivel ${r>=.85?"avanzado":r>=.7?"intermedio":r>=.5?"básico":"principiante"}. ${r>=.7?"Aprobado":"Aún no apruebas"}: el aprobado es un 70% (35 aciertos) y el nivel avanzado, un 85%.`')
rep('"Práctica de cálculo. En el examen real esta parte puntúa aparte."', '"Práctica de cálculo. Repite hasta resolverlo sin errores: son las cuentas que harás antes de cada operación."')
rep("const [t,o,e]=x.q;const op=shuf(o.map((v,k)=>({x:v,ok:k===0})));return{id:x.id,m:x.m,t,op,c:op.findIndex(z=>z.ok),e}", "const [t,o,e,g]=x.q;const op=shuf(o.map((v,k)=>({x:v,ok:k===0})));return{id:x.id,m:x.m,t,op,c:op.findIndex(z=>z.ok),e,g}")
rep('$("qt").textContent=q.t;', '$("qt").textContent=q.t;$("chart").innerHTML=chart(q.g);$("chart").style.display=q.g?"block":"none";')
rep('return `<div class="it ${g?"g":"b"}"><h3>${g?"✓":"✗"} ${i+1}. ${esc(q.t)}</h3>`+', 'return `<div class="it ${g?"g":"b"}"><h3>${g?"✓":"✗"} ${i+1}. ${esc(q.t)}</h3>`+(!g&&q.g?`<div class="chart">${chart(q.g)}</div>`:"")+')
rep("<span><i style=\"width:${n/12*100}%\"></i></span>", "<span><i style=\"width:${n/Math.max(...EX)*100}%\"></i></span>")

CHART = r'''// Gráfico de velas en SVG (se adapta al ancho con viewBox)
function chart(g){
  if(!g)return"";
  const v=g.v,n=v.length,W=640,pad=12,lab=(g.h||[]).some(x=>x[1])?118:g.o?40:14;
  const PH=230,VH=g.vol?60:0,OH=g.o?130:0,gap=14;
  const vy=pad+PH+gap,oy=vy+(g.vol?VH+gap:0),H=(g.o?oy+OH:g.vol?vy+VH:pad+PH)+pad;
  let lo=Math.min(...v.map(c=>c[2])),hi=Math.max(...v.map(c=>c[1]));
  (g.h||[]).forEach(([y])=>{lo=Math.min(lo,y);hi=Math.max(hi,y)});
  const m=(hi-lo)*.06;lo-=m;hi+=m;
  const cw=(W-pad-lab)/n,X=i=>pad+cw*(i+.5),Y=p=>pad+(hi-p)/(hi-lo)*PH,f=x=>x.toFixed(1);
  let s=`<svg viewBox="0 0 ${W} ${H}" role="img" aria-label="Gráfico de ${n} velas generadas" font-family="Nunito,sans-serif">`;
  (g.t||[]).forEach(([a,pa,b,pb,e])=>{const k=(pb-pa)/(b-a),z=e??b;s+=`<line x1="${f(X(a))}" y1="${f(Y(pa))}" x2="${f(X(z))}" y2="${f(Y(pa+k*(z-a)))}" stroke="#7c5cff" stroke-width="3" stroke-linecap="round"/>`});
  (g.h||[]).forEach(([y,t])=>{s+=`<line x1="${pad}" x2="${W-lab}" y1="${f(Y(y))}" y2="${f(Y(y))}" stroke="#7c5cff" stroke-width="2.5" stroke-dasharray="8 6"/>`+(t?`<text x="${W-lab+6}" y="${f(Y(y)+5)}" font-size="15" font-weight="800" fill="#1d1a2e">${esc(t)}</text>`:"")});
  const bw=Math.max(cw*.6,2);
  v.forEach(([o,h,l,c],i)=>{const x=X(i),y1=Y(Math.max(o,c)),y2=Y(Math.min(o,c));s+=`<line x1="${f(x)}" x2="${f(x)}" y1="${f(Y(h))}" y2="${f(Y(l))}" stroke="#1d1a2e" stroke-width="2"/><rect x="${f(x-bw/2)}" y="${f(y1)}" width="${f(bw)}" height="${f(Math.max(y2-y1,2))}" fill="${c>=o?"#1fb86a":"#ff5d5d"}" stroke="#1d1a2e" stroke-width="1.5"/>`});
  if(g.vol){const mx=Math.max(...g.vol);s+=`<text x="${pad}" y="${vy+12}" font-size="13" font-weight="800" fill="#615c78">Volumen</text>`;g.vol.forEach((x,i)=>{const hh=x/mx*(VH-16);s+=`<rect x="${f(X(i)-bw/2)}" y="${f(vy+VH-hh)}" width="${f(bw)}" height="${f(hh)}" fill="#a8b8ff" stroke="#1d1a2e" stroke-width="1"/>`})}
  if(g.o){const O=g.o,oy0=oy,Yo=val=>oy0+(100-val)/100*OH;s+=`<rect x="${pad}" y="${oy0}" width="${W-pad-lab}" height="${OH}" fill="#f4f1ff" stroke="#1d1a2e" stroke-width="1.5" rx="6"/>`;(O.lv||[]).forEach(L=>{s+=`<line x1="${pad}" x2="${W-lab}" y1="${f(Yo(L))}" y2="${f(Yo(L))}" stroke="#615c78" stroke-dasharray="4 4"/><text x="${W-lab+6}" y="${f(Yo(L)+5)}" font-size="13" fill="#615c78">${L}</text>`});s+=`<polyline fill="none" stroke="#7c5cff" stroke-width="3" stroke-linejoin="round" points="${O.v.map((x,i)=>f(X(i))+","+f(Yo(x))).join(" ")}"/><text x="${pad+6}" y="${oy0+16}" font-size="14" font-weight="800" fill="#1d1a2e">${esc(O.n||"")}</text>`}
  return s+"</svg>";
}
function draw(){'''
rep("function draw(){", CHART)
open("index.html", "w", encoding="utf-8").write(s)
nq = sum(len(m["q"]) + len(h) for m, h in zip(M, H)); np_ = sum(map(len, P))
ng = sum(1 for m, h in zip(M, H) for x in m["q"] + h if len(x) > 3)
print("preguntas", nq, "con gráfico", ng, "ejercicios", np_, "bytes", len(s))
