# Estructura del camino: unidad -> lecciones (teoría + preguntas).
# Referencias: "e3" fácil 3, "m1" media 1, "h0" difícil 0 del banco del módulo; "p2" ejercicio de cálculo 2 de la unidad.
from content import q

def T(title, text, g=None): return [title, text] + ([g] if g else [])

LES = [
# ---------------- Unidad 1
[
 ("Qué es operar", [
  T("Trading en una frase", "Hacer trading es comprar y vender activos para ganar con sus cambios de precio en plazos cortos o medios: minutos, días o semanas. Un inversor a largo plazo compra para mantener años; un trader busca un movimiento concreto y sale cuando se cumple su idea o cuando se demuestra que estaba equivocada."),
  T("Largo y corto", "**Ir largo** es comprar esperando que el precio suba. **Ir corto** es vender primero esperando que baje, para recomprar más barato. Con derivados como los CFD puedes hacer las dos cosas con la misma facilidad.\nEjemplo: vendes en corto a 50 € y recompras a 45 €: ganas 5 € por unidad."),
  T("Qué mueve el precio", "El precio sube cuando la presión compradora supera a la vendedora y baja cuando ocurre lo contrario. Las noticias, los datos y las emociones cambian esa presión; el gráfico solo la registra.\nLa **volatilidad** mide cuánto se mueve el precio, no hacia dónde."),
 ], ["e0","e3","e4","e7","e9",
     q("Vendes en corto a 50 € y recompras a 45 €. ¿Qué resultado tienes por unidad?", ["Ganas 5 €", "Pierdes 5 €", "Ganas 45 €", "Ni ganas ni pierdes"], "En corto ganas cuando el precio baja: vendiste a 50 y recompraste a 45."),
     "p0","p2"]),
 ("Mercados y activos", [
  T("Qué se puede operar", "Divisas (forex), índices como el S&P 500 o el IBEX 35, acciones, materias primas como el oro o el petróleo, bonos y criptomonedas. Cada mercado tiene su horario, sus costes y su volatilidad."),
  T("Contado y derivados", "Puedes comprar el activo en sí, como una acción, o un **derivado**: un contrato cuyo precio depende de otro activo, el **subyacente**. Los más usados por minoristas son los **CFD**, que solo liquidan la diferencia de precio con el bróker, y los **futuros**, que cotizan en un mercado organizado y tienen vencimiento."),
  T("Forex, el gigante", "El mercado de divisas es el mayor del mundo: según el BIS, movió unos 9,5 billones de dólares diarios en abril de 2025. No tiene una bolsa central; se negocia de forma descentralizada (OTC) entre bancos y otras entidades. El par más negociado es el EUR/USD."),
 ], ["e1","e2","e8","m4","m5","m9","h1",
     q("¿Qué tipos de activos se pueden operar?", ["Divisas, índices, acciones, materias primas y criptomonedas, entre otros", "Solo acciones", "Solo divisas", "Solo criptomonedas"], "Hay mercados para casi cualquier activo, cada uno con sus horarios y costes.")]),
 ("Horarios y liquidez", [
  T("Un mercado que no duerme", "El forex abre 24 horas de lunes a viernes y pasa por las sesiones de Sídney, Tokio, Londres y Nueva York. Las bolsas tienen horario fijo: la de Nueva York, de 9:30 a 16:00 hora local (de 15:30 a 22:00 en España casi todo el año)."),
  T("Liquidez", "Un mercado es líquido cuando puedes comprar o vender mucho sin mover el precio. Más liquidez significa spreads más estrechos. En EUR/USD, el tramo más líquido suele ser el solapamiento de Londres y Nueva York; el más pobre, entre el cierre americano y la apertura asiática, y en festivos."),
  T("Gaps", "Cuando un mercado cierra (el fin de semana, o la noche en bolsa), el precio puede abrir lejos del último cierre: eso es un **gap**. Fuera del horario regular, en preapertura o postcierre, hay menos liquidez y los saltos son más probables."),
 ], ["e5","e6","m1","m2","m7","m8","h2","h4","h9"]),
 ("Quién mueve el precio", [
  T("Quién está al otro lado", "Bancos, fondos, empresas, creadores de mercado y algoritmos de alta frecuencia mueven casi todo el volumen; el minorista es una fracción mínima. Los **creadores de mercado** ofrecen siempre precio de compra y de venta y aportan liquidez."),
  T("Estilos según el plazo", "**Scalping**: de segundos a minutos. **Intradía**: se cierra dentro del día. **Swing**: de días a semanas. **Posición**: de semanas a meses. Más corto no es más fácil: los costes pesan más y hay más ruido."),
  T("Suma cero y protecciones", "En derivados, lo que gana uno lo pierde otro; tras spreads y comisiones, el conjunto pierde. Por eso en la UE los brókers de CFD deben mostrar qué porcentaje de sus clientes minoristas pierde dinero y, desde 2018, ofrecer **protección de saldo negativo**: no puedes perder más que el dinero de tu cuenta."),
 ], ["m0","m3","m6","h0","h3","h5","h6","h7","h8"]),
],
# ---------------- Unidad 2
[
 ("Bid, ask y spread", [
  T("Dos precios a la vez", "Todo instrumento tiene un precio de venta (**bid**) y uno de compra (**ask**). Compras al ask, que es el más alto, y vendes al bid. La diferencia es el **spread**, el coste implícito de cada operación."),
  T("Por qué empiezas en negativo", "Compras EUR/USD a 1,0852 con el bid en 1,0850. Tu posición se valora al bid, así que nada más entrar pierdes 2 pips. El precio tiene que avanzar al menos el spread para que llegues a cero."),
  T("Spread fijo o variable", "Casi todos los brókers usan spread variable: se estrecha con mucha liquidez y se abre con noticias, en aperturas y en horas muertas. Antes de operar un dato importante, mira cuánto se ensancha."),
 ], ["e0","e1","e9","m9","h0","p0","p1"]),
 ("Órdenes básicas", [
  T("De mercado o limitada", "La **orden de mercado** entra ya, al mejor precio disponible. La **limitada** fija el peor precio que aceptas: en compra, un máximo; en venta, un mínimo. Puede quedarse sin ejecutar."),
  T("Stop loss y take profit", "El **stop loss** cierra la operación si el precio llega a un nivel en contra; el **take profit**, si llega al objetivo. Se ponen al abrir, cuando todavía piensas con calma."),
  T("Cuando el stop no basta", "Un stop normal se convierte en orden de mercado al tocarse, así que con un gap se ejecuta peor. El **stop garantizado** lo evita pagando una prima. El **trailing stop** sigue al precio a favor y nunca retrocede.\nPractica todo esto en una **cuenta demo** antes de usar dinero real."),
 ], ["e2","e3","e4","e5","e8","m5","m6","m7"]),
 ("Órdenes pendientes", [
  T("Las cuatro órdenes pendientes", "**Buy limit**: comprar más abajo. **Buy stop**: comprar más arriba si el precio sube. **Sell limit**: vender más arriba. **Sell stop**: vender más abajo si el precio cae.\nTruco: «limit» = espero un precio mejor; «stop» = espero una confirmación."),
  T("Cuándo usar cada una", "¿Retroceso a un soporte que está por debajo? Buy limit. ¿Ruptura de una resistencia? Buy stop por encima de ella. Para las ventas es al revés: sell limit en resistencias y sell stop bajo soportes."),
  T("Órdenes combinadas", "**OCO**: si se ejecuta una orden, se cancela la otra. **Stop limit**: al tocar el stop se coloca una limitada, que puede no ejecutarse si el precio salta. **GTC**: la orden sigue activa hasta que la canceles."),
 ], ["m0","m1","m2","m3","m4","h1","h5","h6"]),
 ("Costes y bróker", [
  T("Tres costes y un riesgo", "**Spread**, **comisión** (en cuentas ECN, por lote y lado) y **swap** por mantener posiciones de un día para otro. Además, el **deslizamiento**: ejecutar a un precio peor del esperado.\nEjemplo: 1 lote de EUR/USD con 0,2 pips de spread y 3,5 $ por lado cuesta 2 $ + 7 $ = 9 $."),
  T("El swap", "Depende del diferencial de tipos de interés entre las dos divisas, más el margen del bróker. Muchos brókers cobran tres noches el miércoles, porque la liquidación al contado a dos días hace que cubra el fin de semana."),
  T("Elegir bróker", "Hay brókers **creadores de mercado** (pueden ser tu contraparte) y **STP/ECN** (envían tus órdenes a proveedores de liquidez). En España, la CNMV supervisa a las empresas de servicios de inversión. Si una adherida al FOGAIN quiebra, el fondo cubre hasta 100.000 €, pero nunca tus pérdidas de trading."),
 ], ["e6","e7","m8","h2","h3","h4","h7","h8","h9","p2","p4"]),
],
# ---------------- Unidad 3
[
 ("Anatomía de una vela", [
  T("La vela japonesa", "Cada vela resume un periodo con cuatro precios: apertura, máximo, mínimo y cierre (OHLC). El **cuerpo** va de la apertura al cierre; las **sombras** o mechas llegan al máximo y al mínimo.", "anatomia"),
  T("El color", "**Verde** (alcista): cierra por encima de la apertura. **Roja** (bajista): cierra por debajo. Un cuerpo grande sin mechas, el **marubozu**, indica que un bando dominó todo el periodo."),
  T("Temporalidades", "Una vela puede durar un minuto (M1), una hora (H1), cuatro horas (H4), un día (D1) o una semana (W1). Cuatro velas H1 seguidas forman una H4. En forex, la vela diaria depende de la hora de corte del bróker, a menudo las 17:00 de Nueva York.", "temporalidades"),
 ], ["e0","e1","e2","e3","e6","e7","m8","p0","p1","p4"]),
 ("Velas sueltas que avisan", [
  T("Doji", "Apertura y cierre casi iguales: indecisión. El **doji lápida**, con la mecha superior larga, avisa de rechazo en máximos. El **doji libélula**, con la mecha inferior larga, lo hace en mínimos.", "doji_a"),
  T("Martillo y hombre colgado", "Cuerpo pequeño arriba y sombra inferior de al menos el doble del cuerpo. Tras una caída es un **martillo** (alcista); tras una subida, un **hombre colgado** (aviso bajista). Mismo dibujo, distinto contexto.", "martillo_a"),
  T("Estrella fugaz y martillo invertido", "Cuerpo pequeño abajo y sombra superior larga. Tras una subida es una **estrella fugaz**: los vendedores rechazaron los máximos. Tras una caída, el mismo dibujo se llama **martillo invertido**.", "estrella_fugaz_a"),
 ], ["e4","e5","m0","m1","m9","h5","m7","p3"]),
 ("Patrones de dos y tres velas", [
  T("Envolventes y harami", "En una **envolvente**, el cuerpo de una vela cubre por completo el de la anterior, de color contrario: alcista tras caídas, bajista tras subidas. El **harami** es lo inverso: una vela pequeña que queda dentro del cuerpo grande anterior.", "envolvente_alc_a"),
  T("Línea penetrante y nube oscura", "Tras una vela bajista, una alcista que abre más abajo y cierra por encima de la mitad del cuerpo anterior forma una **línea penetrante**. Su espejo bajista, en máximos, es la **cubierta de nube oscura**.", "penetrante_a"),
  T("Patrones de tres velas", "**Estrella de la mañana**: vela bajista grande, vela pequeña y vela alcista grande; giro alcista. La **estrella vespertina** es su espejo en máximos. **Tres soldados blancos** y **tres cuervos negros**: tres velas fuertes seguidas en la misma dirección.", "estrella_manana_a"),
  T("Los espejos bajistas", "La **estrella vespertina** aparece en máximos: vela alcista grande, vela pequeña y vela bajista que cierra muy dentro de la primera.", "estrella_vesp_a"),
  T("Tres cuervos negros", "Tres velas bajistas seguidas, cada una cerrando más abajo, tras una subida: los vendedores han tomado el control.", "tres_cuervos_a"),
 ], ["e9","m2","m3","m5","m6","h0","h2","h3","h4","h7","h9"]),
 ("Contexto y confirmación", [
  T("El contexto manda", "Un patrón de giro necesita algo que girar (una tendencia previa) y un lugar con sentido (un soporte o una resistencia). Un martillo en mitad de un rango apenas dice nada.", "martillo_ctx"),
  T("Confirmación", "Espera a que la vela siguiente avance en la dirección del patrón. Filtras señales falsas a cambio de entrar un poco peor."),
  T("Primero la temporalidad mayor", "Una vela diaria resume miles de operaciones; una de 5 minutos tiene mucho ruido. Analiza de arriba abajo: el diario para el contexto y las horas para la entrada. Las velas **Heikin Ashi** suavizan el gráfico, pero sus precios no son reales."),
 ], ["e8","m4","h1","h6","h8",
     q("¿Dónde tiene más valor una vela martillo?", ["En un soporte, tras una caída", "En máximos, tras una subida", "En mitad de un rango", "Da igual dónde aparezca"], "Un martillo necesita una caída que frenar y una zona de compra que lo respalde."),
     "p2","p5"]),
],
# ---------------- Unidad 4
[
 ("Tendencias", [
  T("Máximos y mínimos", "**Alcista**: máximos y mínimos cada vez más altos. **Bajista**: cada vez más bajos. Si no ocurre ni lo uno ni lo otro, el precio está en un **rango**.", "alcista_a"),
  T("Tendencia bajista", "Es el espejo: cada rebote se queda por debajo del anterior y cada caída marca un mínimo nuevo. Fíjate en que se lee igual que la alcista, solo que al revés.", "bajista_a"),
  T("Impulsos y retrocesos", "Ninguna tendencia es una línea recta: avanza a impulsos y retrocede en **pullbacks**. Si cada impulso es más corto que el anterior, la tendencia pierde fuerza."),
  T("La teoría de Dow", "Charles Dow sentó a finales del siglo XIX ideas que siguen vigentes: una tendencia continúa hasta que hay señales claras de giro, y las grandes tendencias pasan por tres fases: acumulación, participación pública y distribución."),
 ], ["e0","e1","e7","m9","m7","h2","h8"]),
 ("Soportes y resistencias", [
  T("Soporte y resistencia", "**Soporte**: zona donde aparecen compradores y frenan las caídas. **Resistencia**: zona donde aparecen vendedores y frenan las subidas. Piensa en zonas, no en líneas exactas al pip.", "rango"),
  T("Por qué funcionan", "El mercado tiene memoria: quien compró en un nivel lo defiende, y las cifras redondas (1,1000) acumulan órdenes. Cada toque consume órdenes, así que un nivel muy testado puede acabar rompiéndose con fuerza."),
  T("Cómo operar un rango", "Se compra cerca del soporte y se vende cerca de la resistencia, nunca en medio.\nEjemplo: rango entre 1,0800 y 1,0900. Compras en 1,0810, stop en 1,0790 y objetivo en 1,0890: arriesgas 20 pips para ganar 80.", "rango_op"),
 ], ["e2","e3","e4","e8","e9","m4","h7","p3"]),
 ("Líneas, canales y Fibonacci", [
  T("Líneas de tendencia", "La alcista une al menos dos mínimos crecientes; la bajista, máximos decrecientes. Es más fiable con varios toques, una pendiente moderada y en temporalidad mayor.", "bajista_linea"),
  T("Canales", "Si trazas una paralela por el otro lado del precio, tienes un **canal**: el precio suele oscilar entre las dos líneas.", "canal"),
  T("Retrocesos de Fibonacci", "Tras un impulso, los retrocesos suelen medirse al 38,2%, 50% y 61,8%.\nEjemplo: impulso de 1,0800 a 1,1000 (200 pips). El 61,8% está 123,6 pips por debajo del máximo, en 1,0876. Son zonas a vigilar, no niveles mágicos.", "fibo"),
 ], ["e5","m5","m8","h3","h4","h6","p0","p1","p4"]),
 ("Rupturas y estructura", [
  T("Rupturas y retesteos", "Al romperse, un soporte suele convertirse en resistencia, y al revés: es el **cambio de polaridad**. Muchos traders esperan a que el precio vuelva al nivel roto (**retesteo**) para entrar.", "retesteo"),
  T("Falsas rupturas y barridos", "Los niveles obvios acumulan stops. A veces el precio los perfora para activarlos y se gira: es una **falsa ruptura** o barrido de liquidez. Deja margen al poner el stop y valora esperar a un cierre fuera del nivel.", "falsa_ruptura"),
  T("Leer la estructura", "En una tendencia alcista, superar el último máximo la confirma; perder el último mínimo creciente es el primer aviso de giro. Usa la temporalidad mayor para la dirección y la menor para la entrada.", "rotura_a"),
 ], ["e6","m0","m1","m2","m3","m6","h0","h1","h5","h9","p2","p5"]),
],
# ---------------- Unidad 5
[
 ("Patrones de giro", [
  T("Hombro-cabeza-hombro", "Tres máximos, el central más alto. La **línea clavicular** une los mínimos intermedios y su ruptura confirma el giro bajista. Objetivo orientativo: la distancia entre la cabeza y la clavicular, proyectada desde la ruptura.", "hch_a"),
  T("Su versión invertida", "En mínimos, el HCH invertido anuncia un giro alcista.\nEjemplo: cabeza en 1,0600 y clavicular en 1,0800. Objetivo orientativo tras la ruptura: 1,1000.", "hch_inv_a"),
  T("Dobles techos y suelos", "Dos máximos (o dos mínimos) parecidos. El patrón solo se confirma al cerrar más allá del mínimo (o máximo) intermedio. Objetivo orientativo: la altura del patrón.", "doble_techo_a"),
  T("Doble suelo", "Es el espejo alcista del doble techo: dos mínimos parecidos y confirmación al cerrar por encima del máximo intermedio.", "doble_suelo_a"),
 ], ["e0","e1","e2","e8","m3","h3","m0","h0","h1","p0","p1"]),
 ("Patrones de continuación", [
  T("Banderas y banderines", "Tras un impulso fuerte (el **mástil**), el precio descansa en un pequeño canal en contra (bandera) o en un triángulo pequeño (banderín) y sigue. Objetivo orientativo: la longitud del mástil.", "bandera_a"),
  T("Rectángulos", "Consolidación entre un soporte y una resistencia horizontales. Se opera la ruptura de cualquiera de los dos lados.", "rectangulo"),
  T("Taza con asa", "Forma de U seguida de un pequeño retroceso (el asa). La ruptura del borde activa la señal alcista. La popularizó William O'Neil.", "taza"),
 ], ["e5","e7","m7","m8","m9","h6","p2"]),
 ("Triángulos y cuñas", [
  T("Triángulo ascendente", "Techo horizontal y mínimos crecientes: los compradores entran cada vez más arriba contra un techo fijo. Sesgo alcista.", "triangulo_asc"),
  T("Triángulo descendente", "Suelo horizontal y máximos decrecientes: los vendedores aprietan cada vez más abajo. Sesgo bajista.", "triangulo_desc_a"),
  T("Triángulo simétrico", "Máximos decrecientes y mínimos crecientes: equilibrio. Puede romper en cualquier sentido; la tendencia previa solo da un sesgo.", "triangulo_sim"),
  T("Cuñas", "Las dos líneas van en la misma dirección y convergen. La **cuña ascendente** suele romper a la baja; la descendente, al alza.", "cuna_a"),
  T("Cuando el patrón falla", "Si la ruptura se revierte con fuerza, los atrapados cierran sus posiciones y el movimiento contrario suele ser rápido. Los patrones más grandes y de temporalidad mayor son más fiables."),
 ], ["e3","m1","m2","m4","h2","h4","h8","p5"]),
 ("El volumen", [
  T("Qué dice el volumen", "El volumen es lo negociado en cada periodo. Una ruptura con volumen alto tiene más credibilidad; un impulso con volumen cada vez menor muestra debilidad.", "ruptura_vol"),
  T("Clímax de volumen", "Tras una caída larga, un volumen enorme con una mecha inferior larga puede ser **capitulación**: ventas de pánico que marcan un suelo.", "capitulacion"),
  T("Volumen en forex y herramientas", "En forex al contado no hay un volumen central: los brókers muestran **volumen de ticks**. El **OBV** suma el volumen de los días alcistas y resta el de los bajistas. En un perfil de volumen, el **POC** es el precio con más negociación."),
 ], ["e4","e6","e9","m5","m6","h5","h7","h9","p3","p4"]),
],
# ---------------- Unidad 6
[
 ("Medias móviles", [
  T("Media simple y exponencial", "La **SMA** promedia los últimos N cierres con el mismo peso. La **EMA** da más peso a los recientes y reacciona antes.\nEjemplo: cierres de 102, 104, 101, 105 y 108. SMA de 5 = 520 / 5 = 104.", "medias"),
  T("Para qué sirven", "Muestran la tendencia (precio sobre la media de 200: sesgo alcista) y actúan como soporte o resistencia dinámicos. **Cruce dorado**: la media de 50 cruza por encima de la de 200. **Cruce de la muerte**: al revés."),
  T("Su límite", "Son indicadores retrasados: confirman lo que ya ha pasado, y en rango dan muchas señales falsas. El **VWAP** es el precio medio de la sesión ponderado por volumen, muy usado en intradía."),
 ], ["e0","e1","e8","e9","m6","m9","h9","p0","p1","p2"]),
 ("RSI y estocástico", [
  T("El RSI", "Lo creó J. Welles Wilder en 1978. Va de 0 a 100: RSI = 100 − 100 / (1 + RS), donde RS = media de subidas / media de bajadas (14 periodos por defecto). Más de 70 es sobrecompra; menos de 30, sobreventa.\nEn el gráfico, el RSI está calculado de verdad sobre esas velas.", "rsi_real"),
  T("Sobrecompra no es venta", "En tendencias fuertes, el RSI puede pasar semanas por encima de 70 o por debajo de 30. Úsalo a favor de la tendencia, no como señal automática.", "rsi_bajo"),
  T("El estocástico", "Su **%K** mide dónde está el cierre dentro del rango de los últimos N periodos (0 = en el mínimo, 100 = en el máximo). Niveles clásicos: 80 y 20. La línea lenta, **%D**, es la media de 3 periodos del %K. Lo popularizó George Lane.", "estocastico"),
 ], ["e2","e3","e7","m0","m7","h2","h4","h6","p3","p6"]),
 ("MACD, Bollinger, ATR y ADX", [
  T("MACD", "Línea MACD = EMA de 12 − EMA de 26. Señal = EMA de 9 de la línea MACD. Histograma = diferencia entre las dos. Por encima de cero, la media rápida va por encima de la lenta.", "macd"),
  T("Bandas de Bollinger", "Media de 20 periodos ± 2 desviaciones típicas. Cuando se estrechan, la volatilidad es baja y suele llegar un movimiento fuerte, sin decir en qué dirección. En tendencia, el precio puede avanzar pegado a una banda.", "bollinger"),
  T("ATR y ADX", "El **ATR** mide la volatilidad media, no la dirección; sirve para poner stops a 1,5 o 2 ATR. El **ADX** mide la fuerza de la tendencia: por encima de 25 hay tendencia, sea alcista o bajista.\nEn el gráfico, el ATR sube cuando las velas se hacen más grandes, sin importar la dirección.", "atr"),
 ], ["e4","e5","e6","m3","m4","m5","m8","h3","h5","h7","p4","p5","p7"]),
 ("Divergencias y buen uso", [
  T("Divergencia bajista", "El precio marca un máximo más alto y el oscilador uno más bajo: el impulso pierde fuerza. En el gráfico, el RSI está calculado de verdad sobre esas velas.", "div_baj_a"),
  T("Divergencia alcista", "El precio marca un mínimo más bajo y el oscilador uno más alto. La divergencia **oculta** alcista (mínimo más alto en el precio y más bajo en el oscilador) indica continuación.", "div_alc_a"),
  T("Menos es más", "RSI, estocástico y CCI miden lo mismo: tres no son tres confirmaciones. Y ajustar parámetros hasta que el pasado encaje es **sobreoptimizar**. Elige pocos indicadores y entiende qué miden."),
 ], ["m1","m2","h0","h1","h8",
     q("¿Qué divergencia merece más atención?", ["Una en gráfico diario que aparece en una resistencia clara", "Una en gráfico de 1 minuto en mitad de un rango", "Las dos igual", "Ninguna: las divergencias no sirven"], "Contexto y temporalidad mayor dan peso a la señal."),
     q("Ves una divergencia bajista en plena tendencia alcista. ¿Qué es más prudente?", ["Tomarla como aviso y esperar a una rotura de estructura antes de vender", "Vender ya con todo el tamaño", "Comprar más", "Quitar el stop"], "Una divergencia avisa de pérdida de fuerza, no marca el giro por sí sola.")]),
],
# ---------------- Unidad 7
[
 ("Pares y cotizaciones", [
  T("Base y cotizada", "En EUR/USD = 1,0850, el euro es la divisa **base** y el dólar la **cotizada**: 1 euro vale 1,0850 dólares. Si sube a 1,0900, el euro se ha apreciado 50 pips."),
  T("Mayores, cruces y exóticos", "**Mayores**: el dólar frente a divisas muy líquidas (EUR/USD, USD/JPY, GBP/USD…). **Cruces**: pares sin dólar, como EUR/GBP. **Exóticos**: con divisas emergentes; más caros y volátiles."),
  T("Correlaciones", "EUR/USD suele moverse al revés que el índice dólar (DXY), donde el euro pesa un 57,6%, y que USD/CHF. Operar EUR/USD y GBP/USD a la vez es casi la misma apuesta contra el dólar."),
 ], ["e0","e1","e9","m6","m7","m9","h5","h7"]),
 ("Pips y lotes", [
  T("El pip", "Es la unidad de movimiento: 0,0001 en la mayoría de pares y 0,01 en los pares con yen. La quinta cifra decimal es el **pipette**, una décima de pip."),
  T("Lotes", "**Estándar** = 100.000 unidades de la base; **mini** = 10.000; **micro** = 1.000. En EUR/USD, 1 lote = 10 $ por pip y 0,1 lotes = 1 $ por pip."),
  T("El pip en otros pares", "Si el dólar es la base, divide entre el precio. USD/JPY a 150: 100.000 × 0,01 = 1.000 yenes = 6,67 $ por pip.\nSi tu cuenta es en euros, convierte: 10 $ / 1,0850 = 9,22 € por pip en EUR/USD."),
 ], ["e2","e3","e4","e5","e6","m5","m0","h0","h1","p0","p3","p4","p6"]),
 ("Apalancamiento y margen", [
  T("Apalancamiento", "Te permite mover un nominal mayor que tu dinero: con 30:1, 1.000 $ controlan 30.000 $. Amplifica ganancias y pérdidas por igual: con todo el capital comprometido a 30:1, un movimiento del 3,33% en contra lo borra."),
  T("Margen", "Es la garantía que el bróker bloquea: nominal / apalancamiento. 1 lote de EUR/USD a 1,1000 con 30:1 = 110.000 / 30 = 3.666,67 $. No es un coste, es un depósito."),
  T("Nivel de margen", "Nivel de margen = capital / margen usado × 100. Si cae, llega el aviso (**margin call**) y después el cierre forzoso. Lo que importa es el **apalancamiento efectivo** (nominal / capital): 2 lotes con 10.000 € son 20:1."),
 ], ["e7","e8","m3","m8","h2","h3","h4","p1","p2","p5","p7"]),
 ("Normas ESMA y swaps", [
  T("Límites de la ESMA para minoristas", "Apalancamiento máximo en CFD: 30:1 en pares mayores; 20:1 en los demás pares, el oro y los índices principales; 10:1 en otras materias primas e índices; 5:1 en acciones; 2:1 en criptomonedas. En vigor desde 2018; en España los aplica la CNMV."),
  T("Protecciones", "El bróker debe cerrar posiciones cuando tu capital cae al 50% del margen requerido, y no puedes perder más que tu saldo. Si pides ser cliente profesional, pierdes estas protecciones (la de saldo negativo, según el bróker)."),
  T("Swaps en forex", "Mantener un par durante la noche paga o cobra según el diferencial de tipos. Si el dólar tiene un tipo mayor que el euro, un largo en EUR/USD normalmente paga swap."),
 ], ["m1","m2","m4","h6","h8","h9",
     q("Con los límites de la ESMA, ¿qué apalancamiento máximo tiene un minorista en un CFD sobre oro?", ["20:1", "30:1", "10:1", "5:1"], "El oro comparte grupo con los pares no mayores y los índices principales."),
     q("¿Y en un CFD sobre criptomonedas?", ["2:1", "5:1", "10:1", "30:1"], "Es el límite más bajo de la escala de la ESMA por su volatilidad."),
     "p8"]),
],
# ---------------- Unidad 8
[
 ("Cuánto arriesgar", [
  T("La regla del 1-2%", "No arriesgues más del 1-2% del capital por operación. Diez pérdidas seguidas arriesgando un 1% dejan la cuenta en un −9,6%; arriesgando un 10%, en un −65%."),
  T("La trampa de la recuperación", "Tras perder un 50% necesitas ganar un 100% para volver al punto de partida. Por eso las pérdidas grandes son tan dañinas. La **martingala** (doblar tras cada pérdida) acaba en ruina con una racha normal."),
  T("Frenos de emergencia", "Fija una pérdida máxima diaria y semanal. Nunca alejes el stop cuando el precio va en contra. El **riesgo de ruina** crece muy deprisa con el porcentaje que arriesgas."),
 ], ["e0","e9","m3","m4","m5","h7","e5","p4","p8"]),
 ("Tamaño de posición", [
  T("Primero el stop, después el tamaño", "El stop va donde tu idea queda invalidada. Después calculas el tamaño para que, si salta, pierdas solo tu porcentaje de riesgo."),
  T("La fórmula", "Lotes = riesgo en dinero / (pips de stop × valor del pip por lote).\nEjemplo: cuenta de 10.000 $, riesgo del 1% = 100 $ y stop de 20 pips en EUR/USD: 100 / (20 × 10) = 0,5 lotes."),
  T("Otros pares y cuentas en euros", "Solo cambia el valor del pip: en USD/JPY a 150 son 6,67 $ por lote; en EUR/USD con cuenta en euros a 1,08, 9,26 €. Con un stop más amplio, el tamaño baja y el riesgo en dinero sigue igual."),
 ], ["e3","e4","m0","h0","h6","h8","p0","p1","p2"]),
 ("Beneficio/riesgo y la R", [
  T("La R", "Llama **R** a lo que arriesgas en una operación. Ganar 2R es ganar el doble de lo arriesgado. Medir en R permite comparar operaciones de distinto tamaño."),
  T("Acierto mínimo", "Con una relación beneficio/riesgo de 1:R necesitas acertar al menos 1 / (1 + R) para no perder: 50% con 1:1, 33,3% con 1:2 y 25% con 1:3, sin contar costes."),
  T("Deja correr, corta pronto", "Cerrar rápido las ganancias y aguantar las pérdidas destruye la relación beneficio/riesgo. Llevar el stop a **breakeven** cuando el precio avanza te protege sin cortar el recorrido."),
 ], ["e1","e8","m1","m7","m9","h2","p5","p6"]),
 ("Drawdown y riesgos ocultos", [
  T("Drawdown", "Es la caída desde un máximo del capital hasta el mínimo posterior: de 12.000 a 9.000 hay un 25%. Recuperar cuesta más: tras un −20% hace falta un +25%; tras un −60%, un +150%."),
  T("Riesgos ocultos", "Varias posiciones en pares correlacionados son una sola apuesta grande. Un gap de fin de semana puede saltarse tu stop. Promediar a la baja sin plan aumenta el riesgo justo cuando te estás equivocando."),
  T("Kelly", "Calcula la fracción óptima según la ventaja y los pagos: f = p − q / b. Con un 50% de aciertos y pagos 2:1, sale un 25%. En la práctica se usa mucho menos, porque Kelly completo da drawdowns enormes."),
 ], ["e2","e6","e7","m2","m6","m8","h1","h3","h4","h5","h9","p3","p7","p9"]),
],
# ---------------- Unidad 9
[
 ("Tres formas de operar", [
  T("Tendencial", "Se opera a favor de la tendencia, por ejemplo comprando los retrocesos en una alcista. Pocas operaciones ganan, pero ganan mucho. Ejemplo clásico: los Tortugas de Richard Dennis compraban la ruptura del máximo de 20 o de 55 días."),
  T("De rango", "Se compra en el soporte y se vende en la resistencia. Da muchos aciertos pequeños y sufre cuando el rango se rompe."),
  T("De ruptura", "Se entra cuando el precio supera un nivel clave, mejor con volumen. Sufre con las falsas rupturas. Ninguna estrategia funciona en todos los **regímenes** de mercado: primero identifica si hay tendencia o rango."),
 ], ["e0","e1","e2","e9","m8","h4","h6"]),
 ("Plan y diario", [
  T("El plan de trading", "Por escrito: qué mercados, en qué horario, reglas exactas de entrada y salida, riesgo por operación y límites diarios. Lo que no está escrito acabas improvisándolo."),
  T("El diario", "Anota cada operación: motivo, entrada, stop, objetivo, resultado en R, una captura y cómo te sentías. Revísalo cada semana separando los **errores de ejecución** de las pérdidas normales del sistema."),
  T("Mecánico o discrecional", "Un sistema mecánico tiene reglas objetivas y repetibles; uno discrecional deja decisiones a tu juicio. Empezar con reglas claras te permite medir y mejorar."),
 ], ["e4","e5","m9","h9",
     q("¿Qué debe dejar claro el plan antes de abrir una operación?", ["Cuánto arriesgas y dónde sales si te equivocas", "Cuánto vas a ganar seguro", "Qué opinan en redes", "Qué bróker tiene más anuncios"], "Riesgo y salida son lo único que controlas de verdad."),
     q("Pierdes una operación habiendo seguido el plan al pie de la letra. ¿Cómo la anotas?", ["Como una pérdida normal del sistema, no como un error", "Como un error grave", "No la anotas", "Cambias el plan en ese momento"], "Las pérdidas son el coste del negocio; los errores son saltarse el plan."),
     q("¿Cada cuánto conviene revisar el diario?", ["Con regularidad, por ejemplo cada semana, buscando errores que se repiten", "Nunca", "Solo tras una racha de ganancias", "Solo cuando la cuenta está a cero"], "La revisión periódica convierte el diario en mejora real.")]),
 ("Esperanza matemática", [
  T("La fórmula", "Esperanza = % de aciertos × ganancia media − % de fallos × pérdida media.\nEjemplo: 40% de aciertos ganando 2R y 60% de fallos perdiendo 1R: 0,8 − 0,6 = +0,2R por operación."),
  T("Acertar no lo es todo", "55% de aciertos ganando 80 $ y perdiendo 100 $: 44 − 45 = −1 $. Lo que cuenta es la combinación de la tasa de acierto y el tamaño de ganancias y pérdidas."),
  T("Profit factor y Sharpe", "**Profit factor** = beneficio bruto / pérdida bruta; por encima de 1, el sistema gana. 6.000 / 4.000 = 1,5. El **ratio de Sharpe** compara la rentabilidad extra con la volatilidad."),
 ], ["e6","e8","m2","m6","h0","h1","h8","p0","p1","p2","p6"]),
 ("Backtesting sin engañarse", [
  T("Backtest y forward test", "Prueba las reglas en datos históricos (**backtest**) y después en tiempo real en demo (**forward test**). Incluye spread, comisión y deslizamiento, o los resultados saldrán inflados."),
  T("Cómo engañarse", "**Sobreoptimización**: ajustar tanto que el sistema memoriza el pasado. **Look-ahead**: usar datos que entonces no existían. **Supervivencia**: usar solo activos que hoy siguen vivos. Muestras pequeñas: con 20 operaciones manda el azar."),
  T("Cómo defenderse", "Prueba **fuera de muestra**, usa el análisis **walk-forward** y simulaciones de **Monte Carlo** para ver qué rachas y drawdowns puedes sufrir. Con 50 parámetros y un resultado espectacular, desconfía."),
 ], ["e3","e7","m0","m1","m3","m4","m5","m7","h2","h3","h5","h7","p3","p4","p5"]),
],
# ---------------- Unidad 10
[
 ("Tu peor enemigo: los sesgos", [
  T("Aversión a la pérdida", "Kahneman y Tversky (teoría de las perspectivas, 1979) mostraron que una pérdida duele más de lo que alegra una ganancia equivalente. En trading lleva al **efecto disposición**: vender pronto las ganadoras y aguantar las perdedoras."),
  T("Otros sesgos", "**Confirmación**: buscar solo lo que te da la razón. **Anclaje**: aferrarte a tu precio de entrada. **Falacia del jugador**: creer que tras cinco pérdidas «toca» ganar. **Sobreconfianza** tras una buena racha."),
  T("Emociones al mando", "**FOMO**: entrar tarde por miedo a perderte el movimiento. **Revenge trading**: operar para recuperar una pérdida. Reconocerlos es el primer paso; tener reglas escritas, el segundo."),
 ], ["e0","e1","e2","e3","m4","m9","h3","h4"]),
 ("Disciplina y proceso", [
  T("Proceso antes que resultado", "Una buena operación puede perder y una mala puede ganar por suerte. Júzgate por si seguiste el plan, no por el resultado de una operación suelta."),
  T("El tilt", "Es el estado emocional que, tras pérdidas o frustración, te hace saltarte las reglas. Señales: subir el tamaño, operar sin setup, no poder parar. Remedio: un límite de pérdida diaria y cerrar la plataforma."),
  T("Una rutina", "Revisa el calendario, marca tus niveles antes de la sesión, opera solo tus setups y anótalo todo en el diario. La disciplina es aburrida; por eso funciona."),
 ], ["e9","h8","h9",
     q("Llevas dos pérdidas hoy y llegas a tu límite diario. ¿Qué haces?", ["Paras hasta el día siguiente, como dice el plan", "Doblas el tamaño para recuperar", "Quitas el stop en la siguiente", "Cambias de mercado y sigues"], "El límite diario existe para cortar la espiral emocional."),
     q("¿Cuál es una señal típica de tilt?", ["Subir el tamaño y operar sin setup tras una pérdida", "Revisar el diario el fin de semana", "Respetar el límite diario", "Practicar en demo"], "El tilt se nota en que cambias tus reglas en caliente."),
     q("Ganas una operación en la que entraste sin setup y sin stop. ¿Cómo la valoras?", ["Como un error con suerte: el proceso fue malo", "Como una gran operación", "Como prueba de que el plan sobra", "Como señal para subir el riesgo"], "Premiar un mal proceso con un buen resultado es la forma más cara de aprender."),
     "p5"]),
 ("Bancos centrales y tipos", [
  T("Tipos de interés y divisas", "Los bancos centrales fijan los tipos de interés. A igualdad de lo demás, tipos más altos, o la expectativa de subidas, atraen capital y aprecian la divisa. Lo que mueve el precio es la sorpresa frente a lo esperado."),
  T("BCE y Fed", "El BCE busca una inflación del 2% a medio plazo, de forma simétrica. La Fed tiene un doble mandato, máximo empleo y estabilidad de precios, con un objetivo del 2% medido con el PCE. Su comité, el FOMC, se reúne ocho veces al año."),
  T("El idioma de los bancos centrales", "**Hawkish**: tono favorable a endurecer (subir tipos). **Dovish**: favorable a relajar. **Forward guidance**: pistas sobre la política futura. **QE**: compras de activos que suelen debilitar la divisa. **Tipo real** ≈ tipo nominal − inflación."),
 ], ["e6","e7","m0","m1","m2","m7","m8","h0","h1","h2","h5","h6","p0","p1"]),
 ("Noticias y calendario", [
  T("El calendario económico", "Recoge la hora de cada dato, el valor anterior y el consenso. Los que más mueven el EUR/USD: decisiones de tipos, IPC, empleo de EE. UU. (el NFP, normalmente el primer viernes de mes) y PMI (más de 50 indica expansión)."),
  T("Sorpresa y descuento", "El mercado reacciona a la diferencia con lo esperado. «Compra el rumor, vende la noticia»: si el dato ya estaba en el precio, este puede girarse al publicarse."),
  T("Operar noticias es caro", "En el dato se disparan el spread y el deslizamiento: un stop de 20 pips puede ejecutarse a 32. Si no tienes un plan para noticias, no tengas posiciones abiertas cuando salen."),
 ], ["e4","e5","e8","m3","m5","m6","h7","p2","p3","p4"]),
],
]
