from math import sqrt

U2 = ("Fondos y sociedades de inversión", [
("Qué es una IIC", [
["Ventajas de la inversión colectiva", "Seguridad jurídica, diversificación, gestión profesional, liquidez y la ventaja fiscal de los **traspasos**.\nMarco: **Ley 35/2003** y **RD 1082/2012**. Un fondo necesita al menos **100 partícipes y 3 millones de euros**."],
["Fondo frente a SICAV", "**Fondo**: patrimonio sin personalidad jurídica; los partícipes no votan.\n**SICAV**: sociedad anónima de capital variable, con junta y consejo; los accionistas votan. Capital mínimo **2,4 millones** y 100 accionistas."],
["Quién hace qué", "**Gestora**: gestiona, administra y representa. **Depositario**: custodia y vigila a la gestora. Deben ser **entidades distintas**.\nLa **CNMV** autoriza, supervisa y sanciona."],
], [
("¿Qué tiene una SICAV que no tiene un fondo de inversión?", "Personalidad jurídica (es una sociedad anónima)", "Valor liquidativo", "Gestora", "Depositario", "El fondo es un patrimonio sin personalidad; la SICAV es una sociedad con junta de accionistas."),
("¿Qué función tiene el depositario?", "Custodiar los activos y vigilar a la gestora", "Decidir las inversiones", "Comercializar el fondo", "Autorizar el fondo", "La gestora decide; el depositario custodia y vigila."),
("¿Cuántos partícipes y qué patrimonio mínimo necesita un fondo?", "100 partícipes y 3 millones de euros", "50 partícipes y 1 millón", "100 partícipes y 2,4 millones", "25 partícipes y 3 millones", "Los 2,4 millones son el capital mínimo de la SICAV."),
("¿Quién autoriza y supervisa los fondos en España?", "La CNMV", "El Banco de España", "La DGSFP", "El Ministerio de Hacienda", "La CNMV autoriza, supervisa y sanciona a las IIC."),
("¿Pueden coincidir la gestora y el depositario en la misma entidad?", "No, deben ser entidades distintas", "Sí, siempre", "Sí, si el fondo es pequeño", "Solo en las SICAV", "La separación garantiza que el depositario pueda vigilar a la gestora."),
("¿Qué ventaja fiscal tienen los fondos frente a las acciones?", "Los traspasos entre fondos no tributan", "No tributan nunca", "Los dividendos están exentos", "No tienen retención", "Se difiere la tributación hasta el reembolso."),
]),
("Valor liquidativo y comisiones", [
["El valor liquidativo", "**VL = patrimonio neto / número de participaciones**. Suscripciones y reembolsos se hacen al VL del día de la solicitud, que se conoce después, al cierre.\nRentabilidad anualizada: **(VLf / VLi)^(1/n) − 1**."],
["Comisiones máximas", "Gestión: **2,25% del patrimonio**, **18% de los resultados** o **1,35% + 9%** combinadas. Depósito: **0,2%**. Suscripción y reembolso: **5%**.\nGestión y depósito ya están **descontadas del VL**; suscripción y reembolso, no."],
["Información al partícipe", "El **DFI** (datos fundamentales) se entrega **antes de invertir**. Además: folleto e informes semestral y anual. El trimestral ya no es obligatorio."],
], [
("¿Qué comisiones ya están incluidas en el valor liquidativo?", "Las de gestión y depósito", "Las de suscripción y reembolso", "Todas", "Ninguna", "Gestión y depósito se cargan al patrimonio del fondo cada día."),
("¿Cuál es la comisión de gestión máxima sobre patrimonio?", "2,25%", "1,35%", "5%", "0,2%", "1,35% es el máximo cuando se combina con un 9% sobre resultados."),
("¿Cuál es la comisión máxima de depósito?", "0,2%", "2,25%", "1%", "0,5%", "La de depósito tiene un máximo del 0,2% del patrimonio."),
("¿Cuándo debe entregarse el DFI?", "Antes de invertir", "Al reembolsar", "Cada trimestre", "Solo si el cliente lo pide", "Es el documento clave para decidir con información."),
("¿A qué valor liquidativo se suscribe un fondo?", "Al del día de la solicitud, que se conoce al cierre", "Al del día anterior", "Al de la semana anterior", "Al que elija el partícipe", "Así nadie puede aprovecharse de precios ya conocidos."),
("c", "Un fondo tiene un patrimonio neto de 25.480.000 € y 1.820.000 participaciones. ¿Valor liquidativo?", 25480000/1820000, "€", 2, "VL = 25.480.000 / 1.820.000 = 14,00 €."),
("c", "Inviertes 10.000 € con una comisión de suscripción del 2% y un VL de 14 €. ¿Cuántas participaciones recibes?", (10000-200)/14, "participaciones", 0, "(10.000 − 200) / 14 = 700 participaciones."),
("c", "El VL pasa de 10,50 € a 13,20 € en 4,5 años. ¿Rentabilidad anualizada?", ((13.2/10.5)**(1/4.5)-1)*100, "%", 2, "(13,20 / 10,50)^(1/4,5) − 1 = 5,22% anual."),
]),
("Tipos de fondos", [
["Por beneficios y por activos", "**Acumulación**: no reparte y difiere impuestos. **Reparto**: paga rentas periódicas.\nPor activos: monetarios, renta fija, mixtos, renta variable, **garantizados**, fondos de fondos (doble comisión), principal/subordinado (**al menos el 85%** en un fondo principal), **ETF**…"],
["Garantizados y ETF", "**Garantizado**: cupón cero + opciones; la garantía **solo vale al vencimiento** y depende del garante.\n**ETF**: cotiza en bolsa durante la sesión, gestión pasiva y comisiones bajas."],
["Cerradas y de inversión libre", "**IIC cerradas** (capital-riesgo, ELTIF…): sin reembolso a demanda, activos ilíquidos a largo plazo.\n**Hedge funds (IICIL)**: buscan **retorno absoluto**, liquidez limitada y sin límite de comisiones. Minoristas: **100.000 €**, o desde **10.000 €** con asesoramiento y hasta el 10% del patrimonio financiero (si es de hasta 500.000 €)."],
], [
("Un fondo de acumulación…", "No reparte beneficios y difiere impuestos", "Paga rentas periódicas", "Solo invierte en acciones", "Garantiza el capital", "Los beneficios se quedan dentro del fondo y aumentan el VL."),
("¿Cuándo es efectiva la garantía de un fondo garantizado?", "Solo al vencimiento", "En cualquier momento", "Cada año", "Nunca, es orientativa", "Si reembolsas antes, cobras el VL de ese día, que puede ser menor."),
("Un fondo subordinado invierte en un único fondo principal al menos…", "El 85%", "El 50%", "El 100%", "El 70%", "Es la estructura principal-subordinado de la normativa."),
("¿Qué inconveniente tienen los fondos de fondos?", "La doble comisión", "No diversifican", "No tienen valor liquidativo", "No se pueden traspasar", "Se paga la comisión del fondo y la de los fondos en los que invierte."),
("¿Qué caracteriza a un ETF?", "Cotiza en bolsa durante la sesión y suele ser pasivo", "Solo se compra una vez al día al VL", "Garantiza el capital", "Tiene comisiones más altas que un fondo activo", "Se negocia como una acción y replica un índice con costes bajos."),
("Una estrategia market neutral pertenece al grupo de…", "Valor relativo", "Eventos societarios", "Oportunistas", "CTA", "Busca explotar diferencias de precio con poca exposición al mercado."),
("¿Qué busca un fondo de inversión libre?", "Un retorno absoluto", "Batir al índice con poco riesgo", "Replicar un índice", "Garantizar el capital", "Usa estrategias no permitidas a los fondos ordinarios para ganar en cualquier mercado."),
]),
("Estilos y selección de fondos", [
["Activa, pasiva y valor", "**Activa**: intenta batir al índice; más cara y con tracking error alto. **Pasiva**: lo replica; barata y con tracking error bajo. **Valor**: compra por debajo del valor intrínseco."],
["Ranking y rating", "**Ranking**: ordena solo por rentabilidad. **Rating**: califica la rentabilidad **ajustada al riesgo**.\nEstrellas Morningstar: 5★ el 10% mejor, 4★ el 22,5%, 3★ el 35%, 2★ el 22,5% y 1★ el 10%."],
["Ratios ajustados al riesgo", "**Sharpe = (Rp − Rf) / σ** (riesgo total). **Treynor = (Rp − Rf) / β** (riesgo sistemático).\n**Ratio de información = (Rp − Rb) / tracking error**. **Alfa de Jensen = Rp − [Rf + β(Rm − Rf)]**."],
], [
("¿Qué riesgo usa el ratio de Treynor?", "La beta (riesgo sistemático)", "La volatilidad total", "El tracking error", "El VaR", "Sharpe usa σ; Treynor, β."),
("El ratio de información divide el exceso sobre el índice entre…", "El tracking error", "La volatilidad", "La beta", "La rentabilidad sin riesgo", "Mide cuánto exceso se obtiene por unidad de desviación respecto al índice."),
("¿Qué diferencia un rating de un ranking?", "El rating ajusta por riesgo; el ranking solo ordena por rentabilidad", "Son lo mismo", "El ranking ajusta por riesgo", "El rating solo mira el último año", "Un fondo puede liderar el ranking con un riesgo excesivo."),
("¿Qué porcentaje de fondos recibe 5 estrellas Morningstar en su categoría?", "El 10% mejor", "El 22,5% mejor", "El 35% mejor", "El 5% mejor", "La distribución es 10% / 22,5% / 35% / 22,5% / 10%."),
("Una gestión pasiva se reconoce por…", "Un tracking error bajo y costes bajos", "Un alfa muy alto", "Mucha rotación de cartera", "Una beta muy distinta de 1", "Replica el índice, así que apenas se desvía."),
("c", "Fondo con una rentabilidad del 9%, índice del 7,5% y tracking error del 4%. ¿Ratio de información?", (9-7.5)/4, "", 3, "IR = (9 − 7,5) / 4 = 0,375."),
("c", "Fondo con una rentabilidad del 10%, Rf del 2% y volatilidad del 16%. ¿Ratio de Sharpe?", (10-2)/16, "", 2, "Sharpe = (10 − 2) / 16 = 0,50."),
("c", "Fondo: rentabilidad del 11%, beta de 1,2. Mercado: 9%. Rf: 3%. ¿Alfa de Jensen?", 11-(3+1.2*(9-3)), "%", 2, "α = 11 − [3 + 1,2 × 6] = 0,8%."),
]),
])

P2 = [
("Fondo con un patrimonio medio de 50 millones que gana 3 millones y cobra la comisión combinada máxima (1,35% + 9%). ¿Comisión de gestión total?", 50e6*0.0135+3e6*0.09, "€", 0, "675.000 € sobre patrimonio + 270.000 € sobre resultados = 945.000 €."),
("Fondo de 40 millones con la comisión máxima de depósito. ¿Cuánto paga al año?", 40e6*0.002, "€", 0, "40.000.000 × 0,2% = 80.000 €."),
("El VL pasa de 8 € a 10 € en 3 años. ¿Rentabilidad acumulada?", (10/8-1)*100, "%", 2, "10 / 8 − 1 = 25%."),
("El VL pasa de 8 € a 10 € en 3 años. ¿Rentabilidad anualizada?", ((10/8)**(1/3)-1)*100, "%", 2, "(10/8)^(1/3) − 1 = 7,72%."),
("Fondo: rentabilidad del 8%, beta de 0,8, Rf del 2%. ¿Ratio de Treynor?", (8-2)/0.8, "", 2, "Treynor = (8 − 2) / 0,8 = 7,50."),
("Reembolsas 500 participaciones a un VL de 20 € con una comisión de reembolso del 1%. ¿Cuánto cobras (antes de impuestos)?", 500*20*0.99, "€", 2, "10.000 € × (1 − 1%) = 9.900 €."),
("En una categoría de 200 fondos, el tuyo queda en el puesto 30. ¿En qué percentil está?", 30/200*100, "", 0, "30 / 200 = percentil 15: primer cuartil."),
]

U3 = ("Gestión de carteras", [
("Rentabilidad y riesgo", [
["Rentabilidad de una cartera", "La rentabilidad de una cartera es la **media ponderada**: **E(Rp) = Σ wᵢ·Rᵢ**.\nLa volatilidad **no** es una media ponderada (salvo con correlación +1)."],
["Volatilidad y correlación", "**σp² = wA²σA² + wB²σB² + 2wAwBρσAσB**.\nCon **ρ = +1** no hay diversificación; con **ρ = −1** se puede llegar a riesgo cero con wA = σB / (σA + σB).\nLa volatilidad se anualiza con **√tiempo**: σ anual = σ mensual × √12."],
["La campana de Gauss", "**±1σ ≈ 68%** de los casos (16% en cada cola); **±2σ ≈ 95%** (2,5% en cada cola).\nA más plazo, **menos probabilidad de perder** (si la rentabilidad esperada es positiva): la media crece con T y la volatilidad con √T."],
], [
("¿Qué es una media ponderada en una cartera de dos activos?", "La rentabilidad esperada", "La volatilidad", "La correlación", "La varianza", "La volatilidad depende además de la correlación."),
("Con una correlación de +1 entre dos activos…", "No hay ningún beneficio de diversificación", "El riesgo puede ser cero", "La rentabilidad baja", "La volatilidad es la mínima posible", "Si se mueven igual, combinarlos no reduce el riesgo."),
("¿Cómo se anualiza una volatilidad mensual?", "Multiplicando por √12", "Multiplicando por 12", "Elevando a 12", "Dividiendo entre 12", "La volatilidad crece con la raíz del tiempo."),
("¿Qué probabilidad aproximada hay de quedar dentro de ±2σ en una normal?", "95%", "68%", "99%", "50%", "Y un 2,5% en cada cola."),
("¿Qué pasa con la probabilidad de perder al alargar el plazo (con rentabilidad esperada positiva)?", "Disminuye", "Aumenta", "No cambia", "Llega a cero en un año", "La media crece con T y la volatilidad solo con √T."),
("c", "60% en A (E = 10%) y 40% en B (E = 6%). ¿Rentabilidad esperada de la cartera?", 0.6*10+0.4*6, "%", 2, "0,6 × 10 + 0,4 × 6 = 8,4%."),
("c", "Volatilidad mensual del 1,5%. ¿Volatilidad anual?", 1.5*sqrt(12), "%", 2, "1,5% × √12 = 5,20%."),
("c", "50% en A (σ = 20%) y 50% en B (σ = 10%) con correlación 0. ¿Volatilidad de la cartera?", sqrt(0.25*400+0.25*100), "%", 2, "σp = √(0,25 × 400 + 0,25 × 100) = 11,18%."),
]),
("Eficiencia y teoría de carteras", [
["Mercados eficientes", "**Débil**: no funciona el análisis técnico. **Semifuerte**: tampoco el fundamental. **Fuerte**: no funciona nada, ni la información privilegiada. Cada nivel incluye a los anteriores.\nEn un mercado eficiente, lo racional es la **gestión pasiva**."],
["Markowitz y Sharpe", "Frontera eficiente: las carteras con más rentabilidad para cada riesgo. Cartera óptima: tangencia con la **curva de indiferencia** más alta del inversor.\nModelo de mercado: **Ri = α + β·Rm**; **β = Cov(i, m) / σm²**. Riesgo total = sistemático + específico."],
["CML y CAPM", "**CML**: E(Rp) = Rf + [(E(Rm) − Rf) / σm]·σp; mide el riesgo con σ y solo vale para carteras eficientes.\n**SML (CAPM)**: E(Ri) = Rf + β[E(Rm) − Rf]; mide con β y vale para todos los activos.\nPor encima de la SML → infravalorado (comprar). Solo se paga el **riesgo sistemático**."],
], [
("Si el mercado es eficiente en forma semifuerte…", "No funcionan ni el análisis técnico ni el fundamental", "Solo falla el técnico", "Funciona todo menos la información privilegiada", "Nada está descontado", "La información pública ya está en el precio."),
("¿Qué riesgo se elimina con la diversificación?", "El no sistemático (específico)", "El sistemático", "El de mercado", "Ninguno", "El sistemático no se diversifica y es el único que el mercado remunera."),
("La beta de una cartera…", "Es la media ponderada de las betas", "Es mayor que la de cualquier activo", "No puede calcularse", "Es la raíz de la varianza", "A diferencia de la volatilidad, la beta sí se pondera linealmente."),
("¿Qué mide el riesgo en la SML?", "La beta", "La volatilidad", "La correlación", "El tracking error", "La CML usa σ; la SML (CAPM), β."),
("Un activo cuya rentabilidad esperada queda por encima de la SML está…", "Infravalorado: conviene comprar", "Sobrevalorado: conviene vender", "Bien valorado", "Fuera del mercado", "Ofrece más de lo que le corresponde por su riesgo."),
("c", "Rf = 3%, E(Rm) = 9% y beta de 1,3. ¿Rentabilidad exigida según el CAPM?", 3+1.3*(9-3), "%", 2, "E(R) = 3% + 1,3 × 6% = 10,8%."),
("c", "Covarianza con el mercado de 0,027 y varianza del mercado de 0,0225. ¿Beta?", 0.027/0.0225, "", 2, "β = 0,027 / 0,0225 = 1,2."),
("c", "Cartera: 50% en beta 1,2, 30% en beta 0,8 y 20% en beta 1,5. ¿Beta de la cartera?", 0.5*1.2+0.3*0.8+0.2*1.5, "", 2, "0,6 + 0,24 + 0,3 = 1,14."),
]),
("Asignación de activos", [
["Política de inversión", "Objetivos, horizonte, restricciones (del cliente y legales), perfil de riesgo y tipo de gestión. El **benchmark** debe fijarse **antes** de invertir y ser replicable."],
["Estratégica y táctica", "**Estratégica**: pesos a largo plazo; es la decisión que más explica el resultado. **Táctica**: desviaciones temporales dentro de las bandas.\n**Rebalancear** = vender lo que ha subido y comprar lo que ha bajado. **Buy and hold** = no tocar."],
["ESG en la cartera", "Las **preferencias de sostenibilidad** del cliente se preguntan en el test de idoneidad (MiFID II). Índices climáticos UE: **CTB** (−30%) y **PAB** (−50%, excluye fósiles), ambos con −7% anual."],
], [
("¿Qué decisión explica la mayor parte del resultado de una cartera?", "La asignación estratégica", "La selección de valores", "El market timing", "La elección del bróker", "Los pesos a largo plazo entre clases de activos son lo que más pesa."),
("Rebalancear una cartera consiste en…", "Vender lo que más ha subido y comprar lo que ha bajado", "Comprar más de lo que sube", "No hacer nada", "Cambiar de benchmark", "Así se vuelve a los pesos objetivo y se controla el riesgo."),
("¿Cuándo debe fijarse el benchmark?", "Antes de invertir", "Al final del año", "Cuando el fondo lo bata", "No es necesario", "Fijarlo a posteriori permitiría elegir el que más favorezca."),
("¿Dónde se recogen las preferencias de sostenibilidad del cliente?", "En el test de idoneidad", "En el DFI", "En el test de conveniencia", "En el contrato de depósito", "MiFID II obliga a preguntarlas al asesorar o gestionar."),
("¿Qué reducción de emisiones exige un índice PAB?", "−50% y excluye fósiles", "−30%", "−7% en total", "−100%", "El CTB exige −30%; ambos, un −7% anual."),
("c", "Cartera 60/40 de 100.000 €. La renta variable sube a 70.000 € y la renta fija queda en 40.000 €. ¿Cuánta renta variable vendes para volver al 60/40?", 70000-0.6*110000, "€", 0, "Objetivo: 60% de 110.000 = 66.000 €. Se venden 70.000 − 66.000 = 4.000 €."),
]),
("Medición de resultados", [
["TIR frente a TGR", "**TGR**: rentabilidad del gestor (ponderada por tiempo), no depende de las aportaciones. **TIR**: rentabilidad del inversor (ponderada por dinero).\nSi **TIR > TGR**, el inversor acertó con el momento de sus aportaciones."],
["VaR", "Pérdida máxima con una confianza y un plazo dados: **VaR = valor × z × σ**. z = **1,645** (95%) y **2,33** (99%). Se escala con √tiempo."],
["Atribución y GIPS", "Atribución: **asset allocation = (wp − wb)·Rb**; **selección = wp·(Rp − Rb)**.\n**Cuartil 1** = el 25% mejor. Normas **GIPS**: voluntarias, del CFA Institute, para toda la firma, con todas las carteras en composites y rentabilidad ponderada por tiempo."],
], [
("¿Qué rentabilidad mide la habilidad del gestor sin depender de las aportaciones?", "La TGR (ponderada por tiempo)", "La TIR", "La rentabilidad simple", "El VaR", "La TIR depende de cuándo aporta y retira el inversor."),
("Si la TIR de un inversor supera la TGR del fondo…", "El inversor acertó con el momento de aportar", "El gestor lo hizo mal", "Hay un error de cálculo", "El fondo tiene más riesgo", "Aportó más justo antes de los buenos periodos."),
("¿Qué z se usa para un VaR al 99%?", "2,33", "1,645", "1,96", "3", "1,645 corresponde al 95%."),
("Un fondo en el cuartil 1 de su categoría está…", "Entre el 25% mejor", "Entre el 25% peor", "En la mediana", "Por encima del índice", "Cuartil 1 = primer 25% por rentabilidad."),
("¿Quién promueve las normas GIPS?", "El CFA Institute", "La CNMV", "ESMA", "EFPA", "Son voluntarias y de ámbito global."),
("c", "Cartera de 1.000.000 € con volatilidad anual del 20%. ¿VaR a 1 año con un 95%?", 1e6*1.645*0.20, "€", 0, "VaR = 1.000.000 × 1,645 × 0,20 = 329.000 €."),
("c", "Cartera de 1.000.000 € con volatilidad anual del 20%. ¿VaR a 1 día con un 95% (252 sesiones)?", 1e6*1.645*0.2/sqrt(252), "€", 0, "1.000.000 × 1,645 × 0,20 / √252 = 20.725 €."),
]),
])

P3 = [
("Rentabilidades anuales de 8%, −3%, 12%, 5% y 3%. ¿Media aritmética?", (8-3+12+5+3)/5, "%", 2, "(8 − 3 + 12 + 5 + 3) / 5 = 5%."),
("Un 2% mensual, ¿a cuánto equivale en anual compuesto?", (1.02**12-1)*100, "%", 2, "1,02¹² − 1 = 26,82%."),
("Volatilidad diaria del 1%. ¿Volatilidad anual con 252 sesiones?", sqrt(252), "%", 2, "1% × √252 = 15,87%."),
("σA = 20% y σB = 10% con correlación −1. ¿Qué peso en A da riesgo cero?", 10/30*100, "%", 1, "wA = σB / (σA + σB) = 10 / 30 = 33,3%."),
("σA = 20% y σB = 10% con correlación 0. ¿Peso en A de la cartera de mínima varianza?", 100/(400+100)*100, "%", 1, "wA = σB² / (σA² + σB²) = 100 / 500 = 20%."),
("70% en un activo (E = 10%, σ = 20%) y 30% en un activo sin riesgo al 3%. ¿Volatilidad de la cartera?", 0.7*20, "%", 1, "El activo sin riesgo no aporta volatilidad: 0,7 × 20% = 14%."),
("Rf = 3%, E(Rm) = 9%, σm = 15%. Según la CML, ¿qué rentabilidad corresponde a una volatilidad del 10%?", 3+(9-3)/15*10, "%", 2, "E(Rp) = 3% + 0,4 × 10% = 7%."),
("Beta de 1,2, σ del mercado del 15% y σ total del 25%. ¿Qué R² (riesgo de mercado sobre el total)?", (1.2*15)**2/25**2*100, "%", 1, "R² = 18² / 25² = 51,8%."),
("Activo con μ = 8% y σ = 15%. ¿Límite inferior del intervalo del 95% (±2σ)?", 8-2*15, "%", 0, "8 − 30 = −22%."),
("Cartera de 1.000.000 € y volatilidad anual del 20%. ¿VaR a 10 días con un 99%?", 1e6*2.33*0.2*sqrt(10/252), "€", 0, "1.000.000 × 2,33 × 0,20 × √(10/252) = 92.829 €."),
]

U4 = ("Seguros", [
("La institución del seguro", [
["Transferir el riesgo", "El seguro transfiere **riesgos puros** a cambio de una prima, gracias a la **ley de los grandes números**.\nRiesgo asegurable: incierto, posible, futuro, fortuito, lícito, medible y masivo. Los **riesgos especulativos no se aseguran**."],
["Gestión del riesgo", "Técnicas: **evitar, reducir, transferir o retener**. Regla práctica: **asumir lo pequeño y transferir lo poco probable pero grave**."],
["Marco legal", "Ley de Contrato de Seguro (**50/1980**), **LOSSEAR** (20/2015), **Solvencia II** (capital SCR y MCR) e **IDD** (distribución). Supervisa la **DGSFP**."],
], [
("¿Qué tipo de riesgo NO es asegurable?", "El especulativo", "El incierto", "El fortuito", "El medible", "El seguro cubre riesgos puros, en los que solo se puede perder."),
("¿Qué principio permite al asegurador calcular primas?", "La ley de los grandes números", "La paridad de tipos", "La regla de Taylor", "El principio de Malkiel", "Con muchos riesgos similares, la siniestralidad se vuelve predecible."),
("Ante un riesgo poco probable pero muy grave, lo recomendable es…", "Transferirlo con un seguro", "Retenerlo", "Ignorarlo", "Asumirlo con ahorro", "Los riesgos pequeños se asumen; los graves e improbables se transfieren."),
("¿Quién supervisa a las aseguradoras en España?", "La DGSFP", "La CNMV", "El SEPBLAC", "La AEPD", "La Dirección General de Seguros y Fondos de Pensiones."),
("¿Qué requisitos de capital introduce Solvencia II?", "SCR y MCR", "Margen de solvencia y fondo de garantía", "Tier 1 y Tier 2", "LTV y DSCR", "Sustituyen al antiguo margen de solvencia y fondo de garantía."),
]),
("El contrato de seguro", [
["Las partes", "**Tomador**: contrata y paga. **Asegurado**: sobre quien recae el riesgo. **Beneficiario**: cobra la indemnización. Pueden ser personas distintas."],
["Plazos clave", "La **propuesta** obliga al asegurador **15 días**. El siniestro se comunica en **7 días**. Pago del importe mínimo en **40 días**. Prescripción: **2 años** (daños) y **5 años** (personas)."],
["La prima", "**Pura** (coste del riesgo) → **de inventario** (+ gastos internos) → **comercial** (+ gastos externos) → **total** (+ impuestos).\nEn daños rige el **principio indemnizatorio**: el seguro no enriquece. **Infraseguro** → regla proporcional."],
], [
("¿Quién paga la prima del seguro?", "El tomador", "El asegurado", "El beneficiario", "El mediador", "El tomador contrata y paga; puede no coincidir con el asegurado."),
("¿En qué plazo hay que comunicar un siniestro?", "7 días", "15 días", "40 días", "2 años", "La ley fija 7 días desde que se conoce."),
("¿Cuánto prescriben las acciones en los seguros de personas?", "5 años", "2 años", "1 año", "10 años", "En daños son 2 años."),
("¿Qué consecuencia tiene el infraseguro?", "Se aplica la regla proporcional", "El seguro paga el doble", "El contrato es nulo", "No tiene efecto", "Si el capital asegurado es menor que el valor real, se indemniza en proporción."),
("¿Qué se añade a la prima de inventario para obtener la comercial?", "Los gastos externos", "Los impuestos", "El coste del riesgo", "Los gastos internos", "Pura + internos = inventario; + externos = comercial; + impuestos = total."),
("c", "Una vivienda vale 200.000 € pero está asegurada por 150.000 €. Hay un siniestro de 40.000 €. ¿Cuánto paga la aseguradora con la regla proporcional?", 40000*150000/200000, "€", 0, "40.000 × 150.000 / 200.000 = 30.000 €."),
]),
("Seguros de personas", [
["Vida", "**Vida riesgo**: protección sin ahorro. **Vida ahorro**: acumulación. **Mixto**: ambas.\n**Prima natural** crece con la edad; **prima nivelada** es constante.\n**Unit linked**: el riesgo de la inversión lo asume el tomador, sin garantía."],
["Productos de ahorro", "**PPA**: fiscalidad de plan de pensiones con garantía. **PIAS**: renta vitalicia con exención tras 5 años; máximo **8.000 € al año y 240.000 € en total**."],
["Accidentes, salud y empresa", "**Accidente**: causa violenta, súbita, externa e involuntaria.\nLos compromisos por pensiones de las empresas deben **exteriorizarse** (seguro colectivo, plan de empleo o PPSE)."],
], [
("Un seguro de vida riesgo…", "Protege sin generar ahorro", "Acumula capital", "Combina ahorro y protección", "Garantiza una rentabilidad", "El de ahorro acumula; el mixto hace ambas cosas."),
("En un unit linked, ¿quién asume el riesgo de la inversión?", "El tomador", "La aseguradora", "El depositario", "El Estado", "No hay garantía de capital ni de rentabilidad."),
("¿Cuál es la aportación máxima anual a un PIAS?", "8.000 €", "1.500 €", "5.000 €", "10.000 €", "Con un máximo acumulado de 240.000 €."),
("Una prima nivelada…", "Se mantiene constante durante el contrato", "Crece con la edad", "Baja con la edad", "Se paga una sola vez", "La natural es la que crece con la edad."),
("¿Qué rasgo NO define un accidente?", "Que sea previsible", "Que sea violento", "Que sea súbito", "Que sea externo", "Debe ser violento, súbito, externo e involuntario."),
]),
("Daños y planificación de coberturas", [
["Seguros de daños y patrimoniales", "**Daños**: cubren cosas (hogar, auto…). **Patrimoniales**: responsabilidad civil, crédito, pérdida de beneficios.\nRige el principio indemnizatorio."],
["Planificar coberturas", "Identificar los riesgos del entorno personal y familiar: fallecimiento, invalidez, enfermedad, daños, responsabilidad civil.\nCapital de vida: deudas pendientes + valor actual de los gastos familiares − patrimonio disponible."],
], [
("¿Qué cubre un seguro de responsabilidad civil?", "Los daños que el asegurado causa a terceros", "Los daños en sus propios bienes", "Su jubilación", "Sus gastos médicos", "Es un seguro patrimonial."),
("El principio indemnizatorio implica que…", "El seguro no puede enriquecer al asegurado", "Siempre se paga el capital asegurado", "Se paga el doble del daño", "No se pagan daños materiales", "Se indemniza el daño real, como máximo."),
("¿Qué elemento NO forma parte del cálculo del capital de un seguro de vida familiar?", "La rentabilidad pasada de la bolsa", "La deuda pendiente de la hipoteca", "Los gastos de la familia", "El patrimonio ya disponible", "Se suman necesidades y se resta lo que ya está cubierto."),
("c", "Una familia necesita cubrir una hipoteca de 120.000 € y 150.000 € de gastos futuros, y ya tiene 50.000 € ahorrados. ¿Qué capital de vida necesita?", 120000+150000-50000, "€", 0, "120.000 + 150.000 − 50.000 = 220.000 €."),
]),
])

P4 = [
("Bien de 300.000 € asegurado por 240.000 €. Siniestro de 50.000 €. ¿Indemnización con la regla proporcional?", 50000*240000/300000, "€", 0, "50.000 × 240.000 / 300.000 = 40.000 €."),
("Prima pura de 400 €, gastos internos de 40 € y externos de 60 €. ¿Prima comercial?", 400+40+60, "€", 0, "Pura + internos + externos = 500 €."),
("Hipoteca de 150.000 €, gastos familiares futuros con valor actual de 200.000 € y 80.000 € de patrimonio. ¿Capital de vida necesario?", 150000+200000-80000, "€", 0, "150.000 + 200.000 − 80.000 = 270.000 €."),
]

U5 = ("Pensiones y jubilación", [
("Planes y fondos de pensiones", [
["Tres pilares", "**Público** (Seguridad Social), **empresarial** (sistemas de empleo) e **individual**."],
["Plan frente a fondo", "**Plan** = las reglas. **Fondo** = el patrimonio. **Ninguno tiene personalidad jurídica**.\nCinco principios: no discriminación, capitalización, irrevocabilidad de las aportaciones del promotor, atribución de derechos e integración en un fondo."],
["Modalidades", "Por sujetos: **individual, empleo y asociado**. Por obligaciones: aportación definida, prestación definida y mixtos.\nIndividual y asociado: **solo aportación definida**; la prestación definida, solo en empleo.\nPEPP: pensión europea portable, con costes máximos del 1% en el básico."],
], [
("¿Qué tiene personalidad jurídica: el plan o el fondo de pensiones?", "Ninguno de los dos", "El plan", "El fondo", "Ambos", "El plan son reglas y el fondo es un patrimonio."),
("¿Qué modalidad puede ser de prestación definida?", "La de empleo", "La individual", "La asociada", "Ninguna", "Individual y asociado solo pueden ser de aportación definida."),
("¿Cuál NO es uno de los cinco principios de los planes de pensiones?", "Garantía de rentabilidad", "Capitalización", "No discriminación", "Irrevocabilidad de las aportaciones del promotor", "Ningún principio garantiza rentabilidad."),
("¿Cuáles son los tres pilares de la previsión social?", "Público, empresarial e individual", "Ahorro, inversión y seguro", "Estatal, autonómico y local", "Fijo, variable y mixto", "Seguridad Social, sistemas de empleo y ahorro individual."),
("El PEPP es…", "Un producto paneuropeo de pensiones portable", "Un plan de empleo español", "Un seguro de salud", "Un fondo garantizado", "Regulado por el Reglamento (UE) 2019/1238."),
]),
("Prestaciones y liquidez", [
["Contingencias", "**Jubilación, incapacidad, fallecimiento y dependencia**. Al cobrar, todo tributa como **rendimiento del trabajo**, no del ahorro."],
["Disposición anticipada", "Solo en supuestos especiales: **desempleo de larga duración**, **enfermedad grave** y **aportaciones con más de 10 años** de antigüedad."],
["Planes de empleo simplificados", "**PPES** (Ley 12/2022): por convenio sectorial, sector público y **autónomos**, que pueden reducir hasta **4.250 €** adicionales."],
], [
("¿Cómo tributa la prestación de un plan de pensiones?", "Como rendimiento del trabajo", "Como rendimiento del capital mobiliario", "Como ganancia patrimonial", "Está exenta", "Es un error típico pensar que va a la base del ahorro."),
("¿Cuál de estos permite rescatar un plan anticipadamente?", "Aportaciones con más de 10 años de antigüedad", "Comprar una vivienda", "Ir de vacaciones", "Cualquier necesidad de liquidez", "También el paro de larga duración y la enfermedad grave."),
("¿Cuál NO es una contingencia cubierta?", "Divorcio", "Jubilación", "Incapacidad", "Dependencia", "Las contingencias son jubilación, incapacidad, fallecimiento y dependencia."),
("¿Cuánto pueden reducir de más los autónomos aportando a un plan de empleo simplificado?", "4.250 €", "1.500 €", "8.500 €", "10.000 €", "Se suman al límite general de 1.500 €."),
]),
("Planificar la jubilación", [
["Pensión pública", "**Base reguladora = bases de 300 meses / 350**. Con **15 años** cotizados se cobra el **50%**; el **100%** con 36 años y 6 meses (2026) o 37 años (2027).\nEdad ordinaria 2026: **66 años y 10 meses** (65 con 38 años y 3 meses cotizados); 2027: **67 años**."],
["Presupuesto y déficit", "**Necesidad no cubierta = gasto deseado − pensión**. Su valor actual es el capital necesario.\nTrabaja siempre en la misma unidad: euros de hoy con rentabilidades **reales** o euros futuros con **nominales**, sin mezclar."],
["Cómo cubrir el déficit", "Ahorro periódico, retrasar la jubilación, ajustar el objetivo o usar el patrimonio. **Empezar pronto** reduce mucho el esfuerzo; reducir el riesgo al acercarse la fecha."],
], [
("¿Cómo se calcula la base reguladora de la jubilación según la guía?", "Bases de 300 meses entre 350", "Bases de 180 meses entre 210", "Último salario × 14", "Bases de 15 años entre 15", "300 meses = 25 años."),
("¿Qué porcentaje de la base reguladora da cotizar 15 años?", "50%", "100%", "15%", "70%", "El 100% exige 36 años y 6 meses en 2026."),
("¿Cuál es la edad ordinaria de jubilación en 2027?", "67 años", "65 años", "66 años y 10 meses", "68 años", "En 2026 son 66 años y 10 meses."),
("Si calculas en euros de hoy, ¿qué rentabilidad debes usar?", "La real", "La nominal", "La TAE", "La del último año", "Mezclar euros de hoy con rentabilidades nominales sobrestima el resultado."),
("c", "El cliente quiere gastar 33.600 € al año y su pensión será de 25.554 €. ¿Necesidad anual no cubierta?", 33600-25554, "€", 0, "33.600 − 25.554 = 8.046 € al año."),
("c", "40.000 € ahorrados hoy con una rentabilidad real del 2% durante 20 años. ¿Cuánto serán en euros de hoy?", 40000*1.02**20, "€", 0, "40.000 × 1,02²⁰ = 59.438 €."),
]),
])

P5 = [
("Necesidad de 8.046 € al año durante 25 años, con retiradas a principio de año y rentabilidad real del 1%. ¿Capital necesario al jubilarse?", 8046*(1-1.01**-25)/0.01*1.01, "€", 0, "Renta prepagable: 8.046 × (1 − 1,01⁻²⁵) / 0,01 × 1,01 = 178.970 €."),
("Base reguladora de 2.000 € con 15 años cotizados. ¿Pensión mensual según la escala?", 2000*0.5, "€", 0, "15 años dan el 50%: 1.000 €."),
("Suma de bases de los últimos 300 meses: 840.000 €. ¿Base reguladora?", 840000/350, "€", 0, "840.000 / 350 = 2.400 €."),
("Quieres reunir 119.532 € en 20 años con aportaciones anuales a final de año y un 2% de rentabilidad. ¿Aportación anual?", 119532*0.02/(1.02**20-1), "€", 0, "A = 119.532 × 0,02 / (1,02²⁰ − 1) = 4.920 € al año."),
]
