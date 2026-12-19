# Trading ampliado (parte A): preguntas para completar lecciones existentes y niveles nuevos de las unidades 1 a 5.
# Test: (enunciado, correcta, falsa, falsa, falsa, explicación) · Cálculo: ("c", enunciado, resultado, unidad, decimales, explicación)
# Las preguntas se AÑADEN al final de cada lección y las lecciones nuevas al final de cada unidad: los identificadores existentes no cambian.

TOP = {
# Unidad 1
(0,0): [
("Compras 100 acciones a 20 € y las vendes a 21,50 €. ¿Resultado bruto?", "150 € de ganancia", "1,50 € de ganancia", "150 € de pérdida", "2.150 € de ganancia", "100 × (21,50 − 20) = 150 €."),
("c", "Vendes en corto 50 acciones a 80 € y recompras a 86 €. ¿Resultado en euros?", -300, "€", 0, "En corto ganas si baja: 50 × (80 − 86) = −300 €."),
],
(0,1): [
("¿Qué es un índice bursátil, como el S&P 500 o el IBEX 35?", "Una cesta que mide la evolución de un grupo de acciones", "Una sola acción muy grande", "Un tipo de bróker", "Un impuesto sobre la bolsa", "Se opera a través de futuros, CFD o ETF."),
("¿Qué son las materias primas (commodities)?", "Bienes básicos como petróleo, oro o trigo", "Acciones de bancos", "Bonos del Estado", "Divisas exóticas", "Se suelen operar con futuros o CFD."),
],
(0,2): [
("c", "Un activo cierra el viernes a 100 y abre el lunes a 97. ¿Tamaño del gap en %?", -3, "%", 0, "(97 − 100) / 100 = −3%."),
],
(0,3): [
("¿Qué diferencia a un trader minorista de uno institucional?", "El minorista opera con su propio dinero y tamaños pequeños", "El minorista mueve el mercado", "El institucional no usa análisis", "No hay diferencia", "Bancos y fondos operan volúmenes enormes."),
],
# Unidad 2
(1,0): [
("¿Cuándo suele ensancharse más el spread?", "En momentos de poca liquidez o noticias importantes", "En plena sesión de Londres sin noticias", "Nunca cambia", "Solo los lunes por la mañana", "Con menos contrapartidas o más incertidumbre, el spread crece."),
("c", "Spread de 0,8 pips en EUR/USD con 0,5 lotes. ¿Coste del spread en dólares?", 0.8*10*0.5, "$", 2, "0,8 × 10 $ × 0,5 = 4 $."),
("c", "Haces 20 operaciones al mes de 1 lote con 1 pip de spread. ¿Coste mensual del spread?", 200, "$", 0, "20 × 1 × 10 $ = 200 $."),
],
(1,1): [
("Quieres comprar EUR/USD solo si baja a 1,0800 (ahora está en 1,0850). ¿Qué orden usas?", "Una compra limitada (buy limit) en 1,0800", "Una compra stop en 1,0800", "Una compra a mercado", "Una venta stop en 1,0800", "Limitada: comprar más barato que el precio actual."),
("c", "Compras a 1,0850 con stop en 1,0820 y 1 lote. ¿Pérdida si salta el stop (sin deslizamiento)?", 300, "$", 0, "30 pips × 10 $ = 300 $."),
],
(1,2): [
("EUR/USD está en 1,0850 y quieres vender si rompe el soporte de 1,0800. ¿Qué orden usas?", "Sell stop en 1,0800", "Sell limit en 1,0800", "Buy limit en 1,0800", "Buy stop en 1,0800", "Stop: vender cuando el precio cae hasta ese nivel."),
("Quieres vender si el precio sube a una resistencia en 1,0950 (ahora 1,0850). ¿Qué orden usas?", "Sell limit en 1,0950", "Sell stop en 1,0950", "Buy stop en 1,0950", "Una venta a mercado ya", "Limitada: vender más caro que ahora."),
],
# Unidad 3
(2,1): [
("¿Qué vela tiene cuerpo pequeño arriba y sombra inferior larga al final de una caída?", "Un martillo", "Una estrella fugaz", "Un marubozu bajista", "Un hombre colgado", "Si aparece tras una subida, la misma forma se llama hombre colgado."),
("c", "Estrella fugaz: apertura 1,1000, cierre 1,0995, máximo 1,1060 y mínimo 1,0990. ¿Cuántos pips mide la sombra superior?", 60, "pips", 0, "1,1060 − 1,1000 = 60 pips."),
],
(2,3): [
("Ves un martillo perfecto, pero el diario está en clara tendencia bajista sin soporte cerca. ¿Qué haces?", "Le das poco peso: va contra el contexto", "Compras con todo", "Lo tomas como señal segura", "Vendes porque el martillo es bajista", "El contexto pesa más que la vela suelta."),
("¿Qué aporta esperar al cierre de la vela antes de actuar?", "Evita actuar sobre una vela que aún puede cambiar de forma", "Nada", "Más deslizamiento", "Menos información", "Una vela no está formada hasta que cierra."),
],
# Unidad 4
(3,0): [
("En una tendencia alcista, ¿qué deberían hacer los mínimos de cada retroceso?", "Quedar por encima del mínimo anterior", "Quedar por debajo del anterior", "Coincidir siempre", "Desaparecer", "Mínimos crecientes confirman la tendencia."),
("¿Qué es un mercado lateral o en rango?", "Un mercado sin máximos y mínimos crecientes ni decrecientes claros", "Un mercado siempre alcista", "Un mercado cerrado", "Un mercado sin liquidez", "Oscila entre un soporte y una resistencia."),
("Una tendencia bajista hace un máximo más alto que el anterior. ¿Qué indica?", "Un primer aviso de posible cambio", "Que la tendencia bajista se refuerza", "Nada", "Que hay que vender más", "Rompe la secuencia de máximos decrecientes."),
],
(3,1): [
("¿Qué suele pasar con una resistencia rota al alza?", "Puede actuar como soporte", "Desaparece para siempre", "Se convierte en resistencia más fuerte", "El precio no vuelve a tocarla", "Es el cambio de polaridad."),
("c", "Rango 1,0800-1,0900. Vendes en 1,0890 con stop en 1,0910 y objetivo en 1,0810. ¿Relación beneficio/riesgo?", 80/20, "", 1, "80 pips / 20 pips = 4."),
],
(3,2): [
("c", "Impulso bajista de 1,1000 a 1,0800. ¿Dónde está el retroceso del 50%?", 1.09, "", 4, "1,0800 + 0,5 × 200 pips = 1,0900."),
],
# Unidad 5
(4,1): [
("¿Qué suele ocurrir con el volumen durante una bandera?", "Disminuye mientras consolida", "Se dispara", "Es siempre igual", "No hay volumen", "El volumen suele volver en la ruptura."),
("¿Qué dirección suele tener una bandera alcista?", "Ligeramente bajista o lateral, contra el mástil", "Muy alcista", "Vertical", "No tiene dirección", "Es una pausa contra la tendencia previa."),
("c", "Mástil de 150 pips y ruptura de la bandera en 1,0900. ¿Objetivo clásico?", 1.105, "", 4, "1,0900 + 150 pips = 1,1050."),
],
(4,2): [
("¿Cómo suele resolverse una cuña descendente?", "Al alza, con más frecuencia", "Siempre a la baja", "Nunca se resuelve", "En lateral para siempre", "Es la versión inversa de la cuña ascendente."),
("c", "Triángulo descendente con soporte en 1,0800 y altura de 60 pips. ¿Objetivo si rompe a la baja?", 1.074, "", 4, "1,0800 − 60 pips = 1,0740."),
],
# Unidad 6
(5,3): [
("¿Qué es una divergencia oculta bajista?", "El precio hace un máximo más bajo y el oscilador uno más alto, en tendencia bajista", "El precio y el oscilador suben juntos", "El RSI llega a 100", "Un cruce de medias", "Sugiere continuación de la tendencia bajista."),
("¿Qué es mejor: confirmar una divergencia con estructura de precio o actuar al verla?", "Esperar confirmación del precio, como una ruptura de mínimos", "Actuar siempre en cuanto aparece", "Ignorar el precio", "Doblar el tamaño", "Las divergencias pueden durar mucho."),
("c", "El precio marca máximos en 1,1000 y 1,1050; el RSI, en 72 y 64. ¿Cuántos puntos cae el RSI entre picos?", 8, "puntos", 0, "72 − 64 = 8: divergencia bajista."),
],
# Unidad 7
(6,0): [
("En GBP/JPY, ¿cuál es la divisa cotizada?", "El yen", "La libra", "El dólar", "El euro", "La segunda divisa del par es la cotizada."),
("c", "USD/JPY pasa de 150,00 a 151,20. ¿Cuántos pips sube?", 120, "pips", 0, "En pares con yen el pip es 0,01: 1,20 / 0,01 = 120 pips."),
],
(6,3): [
("¿Qué suele pasar con el swap de un largo en EUR/USD si el tipo del euro es menor que el del dólar?", "Suele ser negativo: pagas por mantenerlo", "Siempre cobras", "Es cero", "Se paga una vez al mes", "Compras la divisa de menor tipo y vendes la de mayor."),
],
# Unidad 8
(7,0): [
("c", "Cuenta de 25.000 €. ¿Cuánto arriesgas por operación con la regla del 1%?", 250, "€", 0, "25.000 × 1% = 250 €."),
],
(7,1): [
("c", "Cuenta de 15.000 $, riesgo del 1% y stop de 30 pips en EUR/USD. ¿Tamaño en lotes?", 150/(30*10), "lotes", 2, "150 $ / (30 × 10 $) = 0,5 lotes."),
],
(7,2): [
("c", "Entrada 1,0900, stop 1,0880 y objetivo 1,0960. ¿Relación beneficio/riesgo?", 3, "", 0, "60 / 20 = 3."),
("¿Qué ventaja tiene una relación beneficio/riesgo de 1:3?", "Puedes ser rentable acertando solo algo más del 25%", "Aciertas siempre", "Elimina el riesgo", "No necesitas stop", "Cada acierto cubre tres pérdidas."),
],
# Unidad 9
(8,0): [
("¿Qué estrategia encaja mejor en un mercado lateral con soportes y resistencias claros?", "La de rango", "La tendencial", "La de ruptura inmediata", "Ninguna", "Compra en soporte y venta en resistencia."),
("¿Cuál es un riesgo típico de las estrategias de ruptura?", "Las falsas rupturas", "Que nunca hay rupturas", "Que no tienen stop", "Que solo funcionan en bolsa", "Muchas rupturas fallan y vuelven al rango."),
("¿Qué filtro ayuda a un sistema tendencial a evitar mercados laterales?", "Operar solo si un indicador de tendencia como el ADX supera un umbral", "Operar más en rangos", "Quitar el stop", "Aumentar el tamaño", "El ADX mide la fuerza de la tendencia."),
],
(8,1): [
("¿Qué debe fijar el plan sobre el tamaño de posición?", "Cuánto arriesgar por operación y cómo calcularlo", "Nada, se decide en el momento", "Usar siempre 1 lote", "Arriesgar más tras perder", "El tamaño sale del riesgo y del stop."),
("¿Por qué conviene anotar las emociones en el diario?", "Para detectar patrones que afectan a tus decisiones", "Por obligación legal", "No sirve de nada", "Para justificar las pérdidas", "Ayuda a ver cuándo operas mal."),
("c", "En 40 operaciones registradas, 14 se saltaron el plan y perdieron 2.100 € en total. ¿Pérdida media por operación fuera del plan?", 150, "€", 0, "2.100 / 14 = 150 €."),
],
# Unidad 10
(9,0): [
("¿Qué es el sesgo de retrospectiva (hindsight)?", "Creer después de que algo pasó que era evidente", "Mirar gráficos antiguos", "Analizar varias temporalidades", "Seguir el plan", "Lleva a sobrestimar tu capacidad de prever."),
("¿Qué es el exceso de confianza en trading?", "Sobrestimar tu habilidad y arriesgar de más", "Seguir el plan", "Usar stop", "Diversificar", "Suele aparecer tras rachas ganadoras."),
],
(9,1): [
("¿Qué hábito ayuda a mantener la disciplina?", "Una lista de comprobación antes de cada operación", "Operar por intuición", "Mirar redes sociales mientras operas", "Quitar el stop", "Obliga a verificar el plan."),
("Después de una gran ganancia, ¿qué conviene hacer?", "Mantener el mismo riesgo y el mismo proceso", "Doblar el tamaño", "Operar sin plan", "Dejar el stop", "La euforia es tan peligrosa como el miedo."),
("c", "Te fijas un límite de pérdida diaria del 3% con una cuenta de 10.000 €. ¿A partir de qué pérdida paras?", 300, "€", 0, "10.000 × 3% = 300 €."),
],
}

NEW = {
0: [
("Activos en detalle", [
["Acciones e índices", "**Acciones**: suben y bajan por resultados, noticias y el mercado. **Índices** (S&P 500, Nasdaq 100, DAX, IBEX 35): reflejan un grupo de acciones y suelen ser menos erráticos que una acción suelta."],
["Materias primas y cripto", "**Oro**: activo refugio, cotiza en dólares. **Petróleo**: muy sensible a oferta, geopolítica y crecimiento. **Criptomonedas**: cotizan 24/7 y son mucho más volátiles."],
["Contado o derivado", "Al **contado** compras el activo. Con **derivados** (futuros, CFD) operas su precio sin poseerlo, normalmente con apalancamiento y pudiendo ir corto."],
], [
("¿Qué suele ser menos errático, una acción suelta o un índice amplio?", "Un índice amplio", "Una acción suelta", "Son iguales", "Ninguno se mueve", "Diversifica entre muchas empresas."),
("¿En qué divisa cotiza normalmente el oro a nivel internacional?", "En dólares estadounidenses", "En euros", "En yenes", "En libras", "Por eso le afecta la fuerza del dólar."),
("¿Qué mercado cotiza también los fines de semana?", "El de criptomonedas", "El forex al contado", "La bolsa de Nueva York", "El IBEX 35", "Opera 24 horas, 7 días."),
("¿Qué permite un derivado como un CFD?", "Operar el precio sin poseer el activo, también en corto", "Recibir dividendos como propietario", "Votar en juntas", "Eliminar el riesgo", "No tienes el activo, solo su exposición."),
("¿Qué índice agrupa a 100 grandes empresas no financieras del Nasdaq?", "El Nasdaq 100", "El Dow Jones", "El DAX", "El IBEX 35", "Muy concentrado en tecnología."),
("¿Qué factor mueve especialmente el precio del petróleo?", "La oferta, la geopolítica y el crecimiento económico", "Solo los tipos de interés del BCE", "El IBEX 35", "Nada, es estable", "Es muy sensible a la producción y a los conflictos."),
("c", "Compras 2 onzas de oro a 2.000 $ y vendes a 2.060 $. ¿Ganancia?", 120, "$", 0, "2 × 60 $ = 120 $."),
("c", "Un índice pasa de 18.000 a 18.450 puntos. ¿Variación en %?", 2.5, "%", 1, "450 / 18.000 = 2,5%."),
("c", "Un CFD del DAX con 1 € por punto. El índice sube 85 puntos. ¿Ganancia de un largo?", 85, "€", 0, "85 × 1 € = 85 €."),
("c", "Bitcoin cae de 60.000 $ a 51.000 $. ¿Caída en %?", -15, "%", 0, "(51.000 − 60.000) / 60.000 = −15%."),
]),
("Estilos según el plazo", [
["Cuatro estilos", "**Scalping**: segundos o minutos. **Intradía**: se cierra todo antes del final del día. **Swing**: días o semanas. **Posicional**: semanas o meses."],
["Qué cambia con el plazo", "Cuanto más corto el plazo, más operaciones, más peso de los **costes** (spread, comisiones) y más tiempo delante de la pantalla. Cuanto más largo, más importan el **swap** y las noticias de fin de semana."],
], [
("¿Qué estilo cierra todas las posiciones antes del final del día?", "El intradía", "El swing", "El posicional", "La inversión a largo plazo", "No deja posiciones abiertas por la noche."),
("¿En qué estilo pesan más los costes por operación?", "En el scalping", "En el posicional", "En el swing", "En ninguno", "Muchas operaciones con objetivos pequeños."),
("¿Qué estilo mantiene posiciones días o semanas?", "El swing", "El scalping", "El intradía", "El HFT", "Busca movimientos de varios días."),
("Si trabajas a jornada completa y no puedes mirar la pantalla, ¿qué estilo encaja mejor?", "Swing o posicional", "Scalping", "Intradía de alta frecuencia", "Ninguno", "Requieren revisar el gráfico pocas veces al día."),
("¿Qué coste afecta más a quien mantiene posiciones semanas?", "El swap", "El spread de cada tick", "La recotización", "Ninguno", "Se cobra o paga cada noche."),
("¿Qué riesgo añade mantener posiciones el fin de semana?", "Gaps en la apertura del lunes", "Ninguno", "Que el bróker cierre siempre", "Que desaparezca el stop", "Las noticias del fin de semana se reflejan de golpe."),
("c", "Un scalper hace 15 operaciones al día con 1 pip de coste y 1 lote. ¿Coste diario?", 150, "$", 0, "15 × 10 $ = 150 $."),
("c", "¿Y en 20 días de trading al mes?", 3000, "$", 0, "150 × 20 = 3.000 $."),
("c", "Un swing trader hace 6 operaciones al mes con 1 pip de coste y 1 lote. ¿Coste mensual?", 60, "$", 0, "6 × 10 $ = 60 $."),
("c", "Objetivo de 5 pips y coste de 1 pip. ¿Qué porcentaje del objetivo se lleva el coste?", 20, "%", 0, "1 / 5 = 20%."),
]),
("Vocabulario en inglés del trading", [
["El idioma del mercado", "Plataformas, noticias e informes usan casi siempre el inglés. Conocer estos términos te ahorra confusiones: **long/short** (largo/corto), **bid/ask** (comprador/vendedor), **spread** (diferencia), **leverage** (apalancamiento)."],
["Órdenes y gestión", "**Market order** (a mercado), **limit order** (limitada), **stop loss** (límite de pérdidas), **take profit** (recoger beneficios), **trailing stop** (stop dinámico), **margin call** (aviso de margen)."],
["Análisis", "**Trend** (tendencia), **support/resistance** (soporte/resistencia), **breakout** (ruptura), **pullback** (retroceso), **drawdown** (caída desde máximos), **risk/reward** (beneficio/riesgo)."],
], [
("¿Qué significa «go long» en inglés?", "Abrir una posición de compra", "Abrir una posición de venta", "Cerrar todas las operaciones", "Esperar mucho tiempo", "Long = largo = compra."),
("¿Qué es el «ask» en una plataforma?", "El precio al que compras", "El precio al que vendes", "La comisión", "El margen", "Bid es el precio al que vendes."),
("«Leverage» se traduce como…", "Apalancamiento", "Liquidez", "Préstamo hipotecario", "Rentabilidad", "Ejemplo: leverage 30:1."),
("¿Qué es un «breakout»?", "Una ruptura de un nivel", "Un retroceso", "Una comisión", "Un cierre de cuenta", "Por ejemplo, romper una resistencia."),
("«Pullback» significa…", "Retroceso dentro de una tendencia", "Ruptura", "Cierre forzoso", "Dividendo", "Un respiro antes de seguir la tendencia."),
("¿Qué es un «margin call»?", "Un aviso de que tu margen es insuficiente", "Una llamada para abrir cuenta", "Un tipo de orden", "Un bono de bienvenida", "Puede preceder al cierre forzoso."),
("«Drawdown» significa…", "La caída desde un máximo de la cuenta", "La ganancia máxima", "El spread", "El volumen", "Se mide en % desde el pico."),
("«Take profit» es…", "Una orden para cerrar con ganancias en un precio", "Una comisión", "Un tipo de cuenta", "Un indicador", "Lo contrario del stop loss."),
("En inglés, «risk/reward 1:3» quiere decir…", "Arriesgas 1 para ganar 3", "Arriesgas 3 para ganar 1", "Aciertas 1 de cada 3", "Operas 3 veces al día", "Beneficio/riesgo de 3."),
("«Support» y «resistance» se traducen como…", "Soporte y resistencia", "Ayuda y oposición", "Compra y venta", "Media y banda", "Son los niveles clave del gráfico."),
]),
],
1: [
("Tipos de bróker y ejecución", [
["Creador de mercado, STP y ECN", "**Creador de mercado**: es tu contrapartida y suele ganar con el spread. **STP**: pasa tus órdenes a proveedores de liquidez. **ECN**: te conecta a una red de precios, con spreads muy bajos y comisión aparte."],
["Profundidad de mercado", "La **profundidad** muestra cuántas órdenes hay a cada precio. Una orden grande puede «comerse» varios niveles y ejecutarse a un precio peor: eso es parte del **deslizamiento**."],
["Regulación", "En España, las empresas de servicios de inversión las supervisa la **CNMV**. Antes de abrir cuenta, comprueba que el bróker está registrado y desconfía de los no autorizados."],
], [
("¿Qué tipo de cuenta suele tener spreads muy bajos y comisión aparte?", "ECN", "Creador de mercado con spread fijo", "Cuenta demo", "Cuenta de ahorro", "Pagas comisión, pero el spread es mínimo."),
("En un bróker creador de mercado, ¿quién es tu contrapartida?", "El propio bróker", "Otro trader siempre", "El banco central", "Nadie", "Por eso existe un posible conflicto de interés."),
("¿Qué muestra la profundidad de mercado?", "Las órdenes pendientes a cada precio", "La rentabilidad del bróker", "El historial de tu cuenta", "Las noticias", "También se llama libro de órdenes."),
("Una orden muy grande en un mercado poco líquido…", "Puede ejecutarse a peor precio al consumir varios niveles", "Siempre sale al mejor precio", "No se puede enviar", "Baja el spread", "Es deslizamiento por falta de profundidad."),
("¿Quién supervisa en España a las empresas de servicios de inversión?", "La CNMV", "El INE", "La DGT", "La AEPD", "Comprueba siempre su registro."),
("Un bróker te ofrece un bono enorme si depositas hoy y no aparece en los registros de la CNMV. ¿Qué haces?", "No deposito: es una señal de alarma", "Deposito todo", "Pido un préstamo para depositar más", "Le doy mis claves", "Los no autorizados no ofrecen protección."),
("c", "Cuenta ECN: spread de 0,1 pips y comisión de 7 $ por lote ida y vuelta. ¿Coste total de 1 lote en EUR/USD?", 0.1*10+7, "$", 0, "1 $ de spread + 7 $ = 8 $."),
("c", "Cuenta estándar: spread de 1,2 pips sin comisión. ¿Coste total de 1 lote?", 12, "$", 0, "1,2 × 10 $ = 12 $."),
("c", "¿Cuánto ahorras por lote con la cuenta ECN frente a la estándar?", 4, "$", 0, "12 − 8 = 4 $."),
("c", "Con 50 lotes al mes, ¿ahorro mensual de la cuenta ECN?", 200, "$", 0, "50 × 4 $ = 200 $."),
]),
("Calcular los costes reales", [
["Coste de ida y vuelta", "Coste total de una operación = **spread + comisión (ida y vuelta) + swap** (si la mantienes de noche) **+ deslizamiento**. Exprésalo en pips o en dinero para compararlo con tu objetivo."],
["En proporción al objetivo", "Un coste de 1,5 pips no es lo mismo con un objetivo de 10 pips (15%) que con uno de 100 pips (1,5%). Los estilos rápidos sufren mucho más los costes."],
], [
("¿Qué incluye el coste total de una operación?", "Spread, comisión, swap y deslizamiento", "Solo el spread", "Solo la comisión", "Nada si ganas", "Todo resta del resultado."),
("¿A qué estilo perjudica más un spread de 2 pips?", "Al que busca objetivos de 5–10 pips", "Al que busca 200 pips", "A ninguno", "Al inversor a largo plazo", "Supone una parte enorme del objetivo."),
("¿Por qué conviene expresar el coste en pips?", "Para compararlo con el stop y el objetivo", "Porque lo exige la ley", "No sirve de nada", "Para pagar menos impuestos", "Así ves qué parte del beneficio se come."),
("c", "Spread de 1,5 pips y objetivo de 10 pips. ¿Qué porcentaje del objetivo se lleva el spread?", 15, "%", 0, "1,5 / 10 = 15%."),
("c", "Mismo spread con objetivo de 100 pips. ¿Porcentaje?", 1.5, "%", 1, "1,5 / 100 = 1,5%."),
("c", "1 lote, spread de 0,6 pips y comisión de 6 $ ida y vuelta. ¿Coste total en pips?", 0.6+0.6, "pips", 1, "6 $ / 10 $ por pip = 0,6 pips; total 1,2 pips."),
("c", "2 lotes de EUR/USD, spread de 1 pip, comisión de 3,5 $ por lado y lote y 2 pips de deslizamiento al salir. ¿Coste total?", 2*10+2*7+2*2*10, "$", 0, "Spread 20 $ + comisión 14 $ + deslizamiento 40 $ = 74 $."),
("c", "Swap de −6 $ por noche y lote. Mantienes 0,5 lotes durante 4 noches. ¿Coste del swap?", -6*0.5*4, "$", 0, "−6 × 0,5 × 4 = −12 $."),
("c", "Ganas 40 pips con 1 lote, pero pagas 1,2 pips de spread y 7 $ de comisión. ¿Beneficio neto?", 400-12-7, "$", 0, "400 − 12 − 7 = 381 $."),
("c", "Un sistema gana de media 6 pips por operación antes de costes, con 1,5 pips de coste. ¿Qué parte del beneficio bruto se lleva el coste?", 25, "%", 0, "1,5 / 6 = 25%."),
]),
("Casos de órdenes", [
["Elegir la orden", "**Limitada**: entrar a mejor precio que el actual (comprar más barato, vender más caro). **Stop**: entrar cuando el precio confirma un movimiento (comprar si sube, vender si baja). **A mercado**: entrar ya, aceptando el precio disponible."],
["Siempre con stop", "Al abrir, coloca el **stop loss** donde el análisis queda invalidado y el **take profit** donde está el objetivo. Calcula el tamaño después."],
], [
("EUR/USD en 1,0850. Quieres comprar si rompe la resistencia de 1,0900. ¿Orden?", "Buy stop en 1,0900", "Buy limit en 1,0900", "Sell stop en 1,0900", "Sell limit en 1,0900", "Comprar más caro cuando confirma."),
("EUR/USD en 1,0850. Quieres comprar en un retroceso a 1,0820. ¿Orden?", "Buy limit en 1,0820", "Buy stop en 1,0820", "Sell limit en 1,0820", "Compra a mercado", "Comprar más barato que ahora."),
("Quieres vender si el precio pierde el soporte de 1,0800. ¿Orden?", "Sell stop en 1,0800", "Sell limit en 1,0800", "Buy stop en 1,0800", "Buy limit en 1,0800", "Vender cuando cae a ese nivel."),
("Quieres vender si el precio sube a 1,0950, donde hay resistencia. ¿Orden?", "Sell limit en 1,0950", "Sell stop en 1,0950", "Buy stop en 1,0950", "Buy limit en 1,0950", "Vender más caro que ahora."),
("Colocas un buy stop y un sell stop alrededor de un rango antes de una noticia, y quieres que al ejecutarse uno se cancele el otro. ¿Qué usas?", "Una orden OCO", "Dos órdenes a mercado", "Un trailing stop", "Una orden GTC sola", "One cancels the other."),
("¿Qué riesgo tiene una orden stop en una noticia fuerte?", "Ejecutarse con mucho deslizamiento", "No ejecutarse nunca", "Ejecutarse a mejor precio siempre", "Ninguno", "El precio puede saltar varios pips."),
("c", "Buy stop en 1,0900, stop loss en 1,0870 y take profit en 1,0990. ¿Relación beneficio/riesgo?", 3, "", 0, "90 / 30 = 3."),
("c", "Buy limit en 1,0820 con stop en 1,0800 y 0,8 lotes. ¿Riesgo en dólares?", 20*10*0.8, "$", 0, "20 pips × 10 $ × 0,8 = 160 $."),
("c", "Sell stop en 1,0800 con stop loss en 1,0830 y objetivo en 1,0710. ¿Pips de objetivo?", 90, "pips", 0, "1,0800 − 1,0710 = 90 pips."),
("c", "Trailing stop de 25 pips en un largo. El precio llega a 1,0960. ¿Dónde queda el stop?", 1.0935, "", 4, "1,0960 − 25 pips = 1,0935."),
]),
],
2: [
("Medir una vela", [
["Rango, cuerpo y sombras", "**Rango** = máximo − mínimo. **Cuerpo** = |cierre − apertura|. **Sombra superior** = máximo − el mayor entre apertura y cierre. **Sombra inferior** = el menor entre apertura y cierre − mínimo."],
["Proporciones", "El **cuerpo en % del rango** dice cuánta convicción hubo: más del 70% es una vela de fuerza; menos del 10%, indecisión (doji)."],
], [
("¿Cómo se calcula el rango de una vela?", "Máximo menos mínimo", "Cierre menos apertura", "Máximo menos cierre", "Apertura menos mínimo", "Mide todo el recorrido del periodo."),
("Una vela con cuerpo de más del 70% del rango indica…", "Mucha convicción en una dirección", "Indecisión", "Un doji", "Falta de volumen", "Apenas hubo rechazo."),
("¿Qué indica un cuerpo inferior al 10% del rango?", "Indecisión, como en un doji", "Fuerza compradora", "Fuerza vendedora", "Un gap", "Apertura y cierre casi iguales."),
("c", "Vela: apertura 1,0820, máximo 1,0870, mínimo 1,0800, cierre 1,0860. ¿Rango en pips?", 70, "pips", 0, "1,0870 − 1,0800 = 70 pips."),
("c", "Misma vela. ¿Cuerpo en pips?", 40, "pips", 0, "1,0860 − 1,0820 = 40 pips."),
("c", "Misma vela. ¿Sombra superior en pips?", 10, "pips", 0, "1,0870 − 1,0860 = 10 pips."),
("c", "Misma vela. ¿Sombra inferior en pips?", 20, "pips", 0, "1,0820 − 1,0800 = 20 pips."),
("c", "Misma vela. ¿Cuerpo en % del rango?", 40/70*100, "%", 1, "40 / 70 = 57,1%."),
("c", "Vela bajista: apertura 50,00, cierre 48,50, máximo 50,40 y mínimo 48,20. ¿Cuerpo en % del rango?", 1.5/2.2*100, "%", 1, "1,50 / 2,20 = 68,2%."),
("c", "Doji: apertura 1,2500, cierre 1,2501, máximo 1,2530, mínimo 1,2470. ¿Cuerpo en % del rango?", 1/60*100, "%", 1, "1 pip / 60 pips = 1,7%."),
]),
("Patrones descritos con palabras", [
["Reconocer sin gráfico", "Saber describir un patrón ayuda a reconocerlo. **Envolvente alcista**: vela bajista seguida de una alcista cuyo cuerpo envuelve al anterior. **Estrella de la mañana**: bajista grande, vela pequeña y alcista grande que cierra dentro del primer cuerpo."],
["Los espejos", "Cada patrón alcista tiene su espejo bajista: **envolvente bajista**, **estrella del atardecer**, **nube oscura** (espejo de la línea penetrante) y **tres cuervos negros** (espejo de los tres soldados blancos)."],
], [
("Vela bajista y después una alcista cuyo cuerpo cubre por completo el cuerpo anterior. ¿Patrón?", "Envolvente alcista", "Harami alcista", "Doji", "Nube oscura", "El segundo cuerpo envuelve al primero."),
("Vela alcista grande, después una pequeña y luego una bajista grande que cierra dentro del primer cuerpo. ¿Patrón?", "Estrella del atardecer", "Estrella de la mañana", "Tres soldados blancos", "Martillo", "Es el giro bajista de tres velas."),
("Tres velas alcistas seguidas, cada una cerrando más alto y con cuerpos amplios. ¿Patrón?", "Tres soldados blancos", "Tres cuervos negros", "Harami", "Doji", "Indica fuerza compradora sostenida."),
("Vela alcista grande seguida de una bajista que abre por encima y cierra por debajo de la mitad del cuerpo anterior. ¿Patrón?", "Cubierta de nube oscura", "Línea penetrante", "Envolvente alcista", "Martillo invertido", "Es el espejo bajista de la línea penetrante."),
("Vela grande y después una pequeña cuyo cuerpo queda dentro del cuerpo anterior. ¿Patrón?", "Harami", "Envolvente", "Marubozu", "Estrella fugaz", "Harami significa «embarazada» en japonés."),
("¿Cuál es el espejo bajista de los tres soldados blancos?", "Tres cuervos negros", "Estrella de la mañana", "Martillo", "Doji", "Tres velas bajistas fuertes seguidas."),
("¿Cuál es el espejo bajista de la estrella de la mañana?", "Estrella del atardecer", "Envolvente alcista", "Martillo", "Línea penetrante", "Mismo esquema de tres velas, al revés."),
("Una vela sin apenas sombras y con todo el cuerpo alcista se llama…", "Marubozu alcista", "Doji", "Peonza", "Hombre colgado", "Abre en el mínimo y cierra en el máximo."),
("Una vela con cuerpo pequeño y sombras largas a ambos lados se llama…", "Peonza (spinning top)", "Marubozu", "Envolvente", "Martillo", "Muestra indecisión."),
("En una línea penetrante, ¿hasta dónde debe cerrar la vela alcista?", "Por encima de la mitad del cuerpo bajista anterior", "Por debajo del mínimo anterior", "Exactamente en la apertura anterior", "Da igual", "Si no, la señal es débil."),
]),
("Casos de velas en contexto", [
["Tres preguntas", "Antes de actuar ante una vela: **¿dónde está?** (soporte, resistencia o en medio), **¿qué dice la temporalidad mayor?** y **¿la confirma la siguiente vela?**"],
["Del patrón a la operación", "Entrada tras la confirmación, **stop** más allá del extremo del patrón y **objetivo** en el siguiente nivel relevante. Si la relación beneficio/riesgo no compensa, no se opera."],
], [
("Martillo en un soporte del diario, con tendencia alcista en el semanal. ¿Calidad de la señal?", "Alta: contexto y temporalidad mayor a favor", "Baja", "Nula", "Es bajista", "Todo apunta en la misma dirección."),
("Estrella fugaz en mitad de un rango, sin resistencia cerca. ¿Calidad?", "Baja: falta de contexto", "Alta", "Máxima", "Es alcista", "En medio del rango significa poco."),
("¿Dónde suele colocarse el stop tras un martillo alcista?", "Por debajo del mínimo del martillo", "Por encima del máximo", "En la apertura", "Sin stop", "Si el precio pierde ese mínimo, la idea falla."),
("Envolvente bajista en una resistencia, pero la siguiente vela cierra por encima del máximo del patrón. ¿Qué haces?", "Descartar la señal", "Vender con más tamaño", "Esperar sin stop", "Comprar porque es bajista", "El precio ha invalidado el patrón."),
("c", "Martillo con mínimo en 1,0790. Compras en 1,0830 con stop 5 pips por debajo del mínimo. ¿Pips de riesgo?", 45, "pips", 0, "1,0830 − 1,0785 = 45 pips."),
("c", "Con ese riesgo de 45 pips y objetivo en 1,0920, ¿relación beneficio/riesgo?", 2, "", 0, "90 / 45 = 2."),
("c", "Estrella fugaz con máximo en 1,1060. Vendes en 1,1010 con stop 5 pips por encima. ¿Pips de riesgo?", 55, "pips", 0, "1,1065 − 1,1010 = 55 pips."),
("c", "Si el objetivo de esa venta está en 1,0955, ¿relación beneficio/riesgo?", 1, "", 0, "55 / 55 = 1: mejor no operar si buscas al menos 1:2."),
("c", "Cuenta de 10.000 $, riesgo del 1% y stop de 45 pips en EUR/USD. ¿Tamaño?", 100/450, "lotes", 2, "100 $ / (45 × 10 $) = 0,22 lotes."),
("c", "Envolvente alcista de 1,0700 a 1,0760 (mínimo y máximo). Entras en la ruptura del máximo con stop bajo el mínimo. ¿Pips de riesgo?", 60, "pips", 0, "1,0760 − 1,0700 = 60 pips."),
]),
],
3: [
("Oferta, demanda y liquidez", [
["Zonas de oferta y demanda", "**Demanda**: zona desde la que el precio salió con fuerza al alza (muchos compradores). **Oferta**: zona desde la que cayó con fuerza. Se tratan como **zonas**, no líneas."],
["Dónde está la liquidez", "Muchos stops se acumulan justo por debajo de los mínimos y por encima de los máximos evidentes. Por eso el precio a veces **barre** esos niveles antes de girar."],
["Frescura", "Una zona que **no se ha vuelto a tocar** suele ser más relevante que una ya visitada varias veces: cada visita consume órdenes."],
], [
("¿Qué es una zona de demanda?", "Una zona desde la que el precio subió con fuerza", "Una zona donde siempre baja", "Un indicador", "Una noticia", "Refleja compras fuertes en el pasado."),
("¿Dónde suelen acumularse stops de las compras?", "Justo por debajo de mínimos evidentes", "En mitad del rango", "En cifras al azar", "Por encima de los máximos solo", "Muchos ponen el stop en el mismo sitio."),
("¿Qué zona suele ser más relevante?", "Una que no ha sido visitada desde que se formó", "Una tocada diez veces", "Una sin movimiento previo", "Todas igual", "Cada visita consume órdenes pendientes."),
("El precio perfora un mínimo evidente unos pips y vuelve rápido dentro del rango. ¿Qué pudo pasar?", "Un barrido de liquidez", "Una ruptura confirmada", "Un cambio de tendencia seguro", "Un error del bróker", "Se activaron stops antes del giro."),
("¿Por qué tratar oferta y demanda como zonas y no líneas?", "Porque las órdenes se reparten en un rango de precios", "Porque es más bonito", "Porque las líneas no existen", "Por normativa", "El precio rara vez gira en un pip exacto."),
("c", "Zona de demanda entre 1,0780 y 1,0800. Compras en 1,0800 con stop 8 pips bajo la zona. ¿Pips de riesgo?", 28, "pips", 0, "1,0800 − 1,0772 = 28 pips."),
("c", "Objetivo en la zona de oferta de 1,0884. ¿Relación beneficio/riesgo?", 3, "", 0, "84 / 28 = 3."),
("c", "Zona de oferta de 1,1050 a 1,1070. Vendes en 1,1050 con stop 10 pips por encima. ¿Pips de riesgo?", 30, "pips", 0, "1,1080 − 1,1050 = 30 pips."),
("c", "Con un riesgo de 150 $ y ese stop de 30 pips en EUR/USD, ¿tamaño?", 0.5, "lotes", 2, "150 / (30 × 10) = 0,5 lotes."),
("c", "Mínimo evidente en 1,0800. Un barrido llega a 1,0788 y cierra en 1,0812. ¿Cuántos pips perforó el nivel?", 12, "pips", 0, "1,0800 − 1,0788 = 12 pips."),
]),
("Extensiones de Fibonacci", [
["Objetivos con Fibonacci", "Las **extensiones** proyectan hasta dónde puede llegar el siguiente impulso. Las más usadas: **127,2%** y **161,8%** del impulso previo, medidas desde el final del retroceso o desde el inicio del impulso según el método."],
["Retroceso y extensión", "**Retroceso**: dónde puede frenar la corrección (38,2%, 50%, 61,8%). **Extensión**: dónde puede terminar el nuevo impulso. Son zonas orientativas, no promesas."],
], [
("¿Para qué se usan las extensiones de Fibonacci?", "Para proyectar objetivos del siguiente impulso", "Para medir el volumen", "Para calcular el swap", "Para elegir bróker", "Los retrocesos sirven para las correcciones."),
("¿Qué extensiones son las más usadas?", "127,2% y 161,8%", "10% y 20%", "50% y 75%", "200% y 300% solamente", "Son las clásicas."),
("¿Qué diferencia hay entre retroceso y extensión?", "El retroceso mide la corrección; la extensión, el siguiente impulso", "Son lo mismo", "La extensión mide la corrección", "No se pueden usar a la vez", "Uno sirve para entrar y otro para salir."),
("¿Cómo deben tratarse los niveles de Fibonacci?", "Como zonas orientativas", "Como precios exactos garantizados", "Como señales seguras", "Como noticias", "Funcionan mejor si coinciden con otros niveles."),
("c", "Impulso de 1,0800 a 1,1000 (200 pips). ¿Dónde está la extensión del 161,8% medida desde el inicio del impulso?", 1.0800+0.02*1.618, "", 4, "1,0800 + 200 × 1,618 pips = 1,1124."),
("c", "Mismo impulso. ¿Extensión del 127,2% desde el inicio?", 1.08+0.02*1.272, "", 4, "1,0800 + 254,4 pips = 1,1054."),
("c", "Impulso de 100 pips y retroceso hasta el 50%. Si el nuevo impulso mide el 161,8% del primero desde el fin del retroceso, ¿cuántos pips recorre?", 161.8, "pips", 1, "100 × 1,618 = 161,8 pips."),
("c", "Impulso bajista de 1,1000 a 1,0850. ¿Retroceso del 61,8%?", 1.085+0.015*0.618, "", 4, "1,0850 + 150 × 0,618 pips = 1,0943."),
("c", "Impulso de 50 € a 60 €. ¿Retroceso del 38,2%?", 60-10*0.382, "€", 2, "60 − 3,82 = 56,18 €."),
("c", "Impulso de 50 € a 60 €. ¿Extensión del 161,8% desde el inicio?", 50+10*1.618, "€", 2, "50 + 16,18 = 66,18 €."),
]),
("Casos de estructura", [
["Leer antes de operar", "1) **Temporalidad mayor**: ¿tendencia o rango? 2) **Niveles**: soportes, resistencias y zonas. 3) **Estructura**: ¿se mantienen los máximos y mínimos? 4) **Gatillo** en la temporalidad menor a favor de la mayor."],
["Invalidación", "Toda idea debe tener un punto en el que deja de ser válida. Ahí va el **stop**."],
], [
("Diario alcista, H1 retrocede a un soporte y forma un mínimo más alto. ¿Lectura?", "Posible compra a favor de la tendencia mayor", "Venta segura", "No hay nada", "Comprar sin stop", "Retroceso que respeta la estructura."),
("Diario bajista y en H1 aparece una ruptura alcista débil bajo una resistencia diaria. ¿Lectura?", "Precaución: va contra la temporalidad mayor", "Compra fuerte", "Venta inmediata sin stop", "Señal perfecta", "La resistencia diaria pesa más."),
("En una tendencia alcista, el precio rompe el último mínimo relevante. ¿Qué significa?", "Primer aviso de cambio de estructura", "La tendencia se refuerza", "Nada", "Hay que comprar más", "Se pierde la secuencia de mínimos crecientes."),
("¿Dónde va el stop en una compra en un retroceso alcista?", "Por debajo del mínimo que invalida la idea", "En cualquier sitio", "Por encima de la entrada", "No hace falta", "Si se pierde ese mínimo, la estructura cambia."),
("¿Qué es operar «a favor de la temporalidad mayor»?", "Buscar entradas en la dirección de la tendencia del gráfico superior", "Operar siempre en contra", "Ignorar el diario", "Operar solo en M1", "Aumenta la probabilidad de que el movimiento siga."),
("c", "Compras en 1,0870 tras un mínimo más alto en 1,0840; stop 5 pips por debajo. ¿Riesgo en pips?", 35, "pips", 0, "1,0870 − 1,0835 = 35 pips."),
("c", "Objetivo en el máximo anterior, 1,0975. ¿Relación beneficio/riesgo?", 3, "", 0, "105 / 35 = 3."),
("c", "Cuenta de 8.000 $, riesgo del 1,5% y stop de 35 pips en EUR/USD. ¿Tamaño?", 120/350, "lotes", 2, "120 $ / 350 $ = 0,34 lotes."),
("c", "Venta en el retesteo de un soporte roto en 1,0950, stop en 1,0980 y objetivo en 1,0860. ¿Relación beneficio/riesgo?", 3, "", 0, "90 / 30 = 3."),
("c", "Rango de 1,0700 a 1,0800. Ruptura alcista y objetivo clásico de la altura del rango. ¿Objetivo?", 1.09, "", 4, "1,0800 + 100 pips = 1,0900."),
]),
],
4: [
("Medir objetivos de los patrones", [
["La regla general", "El objetivo clásico de un patrón es su **altura proyectada** desde el punto de ruptura: HCH (cabeza − clavicular), dobles techos y suelos (distancia al punto intermedio), triángulos (base), banderas (mástil), rectángulos (altura)."],
["Con prudencia", "Muchos traders toman parte de la posición antes del objetivo completo, porque no siempre se alcanza."],
], [
("¿Cómo se calcula el objetivo clásico de un rectángulo?", "Proyectando su altura desde la ruptura", "Doblando el último impulso", "Con el RSI", "Con la media de 200", "Altura del rango sumada o restada."),
("¿Desde dónde se proyecta el objetivo de un doble techo?", "Desde la ruptura del mínimo intermedio, hacia abajo", "Desde el máximo, hacia arriba", "Desde el primer techo", "No tiene objetivo", "Se resta la altura del patrón."),
("¿Por qué muchos traders cierran parte antes del objetivo completo?", "Porque no siempre se alcanza", "Porque está prohibido llegar", "Para pagar más comisiones", "Por superstición", "Asegura parte del beneficio."),
("c", "Rectángulo entre 1,0700 y 1,0760. Ruptura al alza. ¿Objetivo?", 1.082, "", 4, "1,0760 + 60 pips = 1,0820."),
("c", "Doble techo con máximos en 1,1100 y mínimo intermedio en 1,0980. ¿Objetivo?", 1.086, "", 4, "1,0980 − 120 pips = 1,0860."),
("c", "HCH invertido: cabeza en 1,0600 y clavicular en 1,0750. ¿Objetivo?", 1.09, "", 4, "1,0750 + 150 pips = 1,0900."),
("c", "Triángulo simétrico con base de 80 pips y ruptura bajista en 1,0850. ¿Objetivo?", 1.077, "", 4, "1,0850 − 80 pips = 1,0770."),
("c", "Bandera bajista con mástil de 110 pips y ruptura en 1,0900. ¿Objetivo?", 1.079, "", 4, "1,0900 − 110 pips = 1,0790."),
("c", "Acción: doble suelo con mínimos en 30 € y máximo intermedio en 34 €. ¿Objetivo?", 38, "€", 0, "34 + 4 = 38 €."),
("c", "En el HCH invertido anterior, cierras la mitad al 50% del objetivo. ¿A qué precio?", 1.0825, "", 4, "1,0750 + 75 pips = 1,0825."),
]),
("Operar un patrón de principio a fin", [
["Entrada", "**Agresiva**: en la ruptura. **Conservadora**: esperar al **retesteo** del nivel roto. La conservadora evita más falsas rupturas, pero a veces el precio se va sin ti."],
["Stop y objetivo", "Stop al otro lado del patrón o del último giro. Objetivo según la altura del patrón y el siguiente nivel. Si la relación beneficio/riesgo es menor de lo que exige tu plan, se descarta."],
], [
("¿Qué ventaja tiene entrar en el retesteo en lugar de en la ruptura?", "Filtra falsas rupturas y suele dar un stop más ajustado", "Siempre da más beneficio", "No tiene ningún inconveniente", "Elimina el riesgo", "A cambio, a veces no hay retesteo."),
("¿Qué inconveniente tiene esperar el retesteo?", "Que el precio se vaya sin volver al nivel", "Que el stop es enorme", "Que no se puede poner stop", "Ninguno", "Te puedes quedar fuera."),
("¿Dónde suele ir el stop al vender la ruptura de la clavicular de un HCH?", "Por encima del hombro derecho", "Por debajo de la clavicular", "En la cabeza siempre, sin excepción", "Sin stop", "Si el precio supera el hombro derecho, el patrón falla."),
("Un patrón ofrece una relación beneficio/riesgo de 0,8 y tu plan exige 2. ¿Qué haces?", "No lo operas", "Lo operas con más tamaño", "Quitas el stop", "Cambias el plan", "No cumple tu criterio."),
("c", "HCH con clavicular en 1,1000, hombro derecho en 1,1080 y cabeza en 1,1150. Vendes en 1,0990 con stop 10 pips sobre el hombro derecho. ¿Riesgo en pips?", 100, "pips", 0, "1,1090 − 1,0990 = 100 pips."),
("c", "Objetivo de ese HCH: 1,1000 − 150 pips = 1,0850. ¿Relación beneficio/riesgo desde 1,0990?", 1.4, "", 1, "140 / 100 = 1,4."),
("c", "Si esperas al retesteo y vendes en 1,1000 con stop sobre el máximo del retesteo, en 1,1040, ¿nueva relación beneficio/riesgo?", 150/40, "", 2, "150 / 40 = 3,75."),
("c", "Bandera: ruptura en 1,0900, stop en 1,0870 y mástil de 120 pips. ¿Relación beneficio/riesgo?", 4, "", 0, "120 / 30 = 4."),
("c", "Con un riesgo de 200 $ y ese stop de 30 pips, ¿tamaño?", 200/300, "lotes", 2, "200 / 300 = 0,67 lotes."),
("c", "Triángulo ascendente: resistencia en 1,0950, base de 70 pips. Compras en 1,0955 con stop en 1,0925. ¿Relación beneficio/riesgo?", 65/30, "", 2, "Objetivo 1,1020; (1,1020 − 1,0955) / 30 = 2,17."),
]),
("Volumen en la práctica", [
["Volumen relativo", "Compara el volumen de hoy con su **media** (por ejemplo, de 20 sesiones). Una ruptura con **1,5–2 veces** el volumen medio tiene más respaldo que una con volumen normal."],
["Lo que confirma y lo que avisa", "**Confirma**: volumen alto en rupturas e impulsos, bajo en retrocesos. **Avisa**: subidas con volumen menguante, clímax de volumen tras movimientos largos."],
], [
("¿Qué volumen en los retrocesos es más saludable en una tendencia alcista?", "Bajo", "Muy alto", "Igual que en los impulsos", "Nulo siempre", "Indica pocas ventas reales."),
("Una ruptura con el doble del volumen medio…", "Tiene más respaldo", "Es siempre falsa", "No significa nada", "Indica cierre del mercado", "Muestra participación."),
("Precio en nuevos máximos con volumen cada vez menor. ¿Qué sugiere?", "Pérdida de fuerza del movimiento", "Más fuerza", "Ruptura segura", "Nada", "Menos participación en cada subida."),
("¿Qué es un clímax de volumen?", "Un pico extremo de volumen tras un movimiento largo", "Volumen nulo", "Un indicador de tendencia", "El cierre del mercado", "Puede marcar agotamiento."),
("c", "Volumen medio de 20 sesiones: 800.000 acciones. Hoy: 1.400.000. ¿Volumen relativo?", 1.75, "veces", 2, "1.400.000 / 800.000 = 1,75."),
("c", "Volumen medio de 2 millones y ruptura con 1,8 millones. ¿Volumen relativo?", 0.9, "veces", 1, "1,8 / 2 = 0,9: ruptura sin respaldo."),
("c", "Volúmenes de 5 sesiones: 100, 120, 90, 110 y 130 (miles). ¿Media?", 110, "miles", 0, "550 / 5 = 110."),
("c", "OBV en 5.000. Hoy cierra al alza con un volumen de 1.200. ¿Nuevo OBV?", 6200, "", 0, "Al alza se suma: 5.000 + 1.200 = 6.200."),
("c", "OBV en 6.200. Mañana cierra a la baja con 900. ¿Nuevo OBV?", 5300, "", 0, "A la baja se resta: 6.200 − 900 = 5.300."),
("c", "¿Qué volumen necesita una sesión para llegar a 1,5 veces una media de 110.000?", 165000, "", 0, "110.000 × 1,5 = 165.000."),
]),
],
}
