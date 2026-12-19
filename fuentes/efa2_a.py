# EFA ampliado (parte A): preguntas que completan las lecciones existentes hasta 10.
# Se AÑADEN al final de cada lección: los identificadores existentes no cambian.
from math import sqrt
def fr(C,i,n): return C*i/(1-(1+i)**-n)

TOP = {
(0,1): [
("En fase de recesión, ¿qué activo suele comportarse mejor?", "La deuda pública de calidad", "Las acciones cíclicas", "Las materias primas industriales", "Los bonos high yield", "Los tipos bajan y los bonos de calidad suben de precio."),
("¿Qué política aplica un Gobierno que sube el gasto público para estimular la economía?", "Fiscal expansiva", "Monetaria expansiva", "Fiscal restrictiva", "Monetaria restrictiva", "La fiscal la decide el Gobierno; la monetaria, el banco central."),
],
(0,2): [
("c", "¿Qué tipo simple anual equivale a ganar un 6% total en 2 años?", 3, "%", 0, "6% / 2 = 3% anual simple."),
],
(1,0): [
("¿Qué órgano de una SICAV toma las decisiones de los accionistas?", "La junta general", "El depositario", "La CNMV", "El comercializador", "Es una sociedad anónima."),
("¿Qué es un partícipe?", "El inversor que tiene participaciones de un fondo", "El gestor del fondo", "El depositario", "El supervisor", "En la SICAV se llama accionista."),
("¿Qué norma regula las IIC en España?", "La Ley 35/2003", "La Ley 50/1980", "La Ley 5/2019", "La LOPDGDD", "Desarrollada por el RD 1082/2012."),
("¿Qué hace la sociedad gestora?", "Gestiona, administra y representa al fondo", "Custodia los activos", "Supervisa el mercado", "Audita a la CNMV", "El depositario custodia y vigila."),
("¿Qué ventaja tiene la gestión profesional para un pequeño ahorrador?", "Acceso a análisis y diversificación que no lograría solo", "Rentabilidad garantizada", "Ausencia total de comisiones", "Exención fiscal total", "A cambio paga comisiones."),
("¿Qué capital mínimo exige una SICAV?", "2,4 millones de euros", "3 millones", "1 millón", "100.000 €", "Y al menos 100 accionistas."),
],
(1,1): [
("¿Qué informe periódico ya no es obligatorio para los fondos?", "El trimestral", "El semestral", "El anual", "El DFI", "Siguen siendo obligatorios el semestral y el anual."),
("c", "Comisión de gestión del 1,5% sobre un patrimonio medio de 20.000 €. ¿Coste anual?", 300, "€", 0, "20.000 × 1,5% = 300 €."),
],
(1,2): [
("¿Qué es un fondo monetario?", "Un fondo que invierte en activos del mercado monetario a muy corto plazo", "Un fondo de acciones", "Un fondo inmobiliario", "Un hedge fund", "Busca preservar capital con baja volatilidad."),
("¿Cuál es la inversión mínima general para minoristas en IICIL?", "100.000 €", "10.000 €", "1.000 €", "1 millón", "Desde 10.000 € con asesoramiento y límites."),
("c", "Un fondo garantizado de 10.000 € promete el 100% del capital más el 30% de la subida de un índice al vencimiento. El índice sube un 20%. ¿Cuánto cobras?", 10000*(1+0.3*0.2), "€", 0, "10.000 × (1 + 0,3 × 20%) = 10.600 €."),
],
(1,3): [
("¿Qué indica un tracking error alto?", "Que el fondo se desvía mucho de su índice", "Que replica fielmente el índice", "Que tiene pocas comisiones", "Que es un fondo monetario", "Típico de la gestión activa."),
("¿Qué es la gestión value?", "Comprar activos por debajo de su valor intrínseco", "Replicar un índice", "Comprar lo que más ha subido", "Invertir solo en liquidez", "Busca un margen de seguridad."),
],
(2,0): [
("c", "70% en A (σ = 15%) y 30% en B (σ = 5%) con correlación +1. ¿Volatilidad de la cartera?", 0.7*15+0.3*5, "%", 1, "Con ρ = +1, σ es la media ponderada: 12%."),
("c", "Volatilidad anual del 20%. ¿Volatilidad mensual?", 20/sqrt(12), "%", 2, "20% / √12 = 5,77%."),
],
(2,1): [
("Según el modelo de mercado, el riesgo total de un activo se divide en…", "Sistemático y específico", "Fiscal y legal", "De crédito y de liquidez", "Interno y externo", "Solo el sistemático se remunera."),
("c", "Rf = 2%, E(Rm) = 8%. Un activo con beta 0,9 promete un 8%. ¿Está infravalorado según el CAPM?", 8-(2+0.9*6), "puntos", 1, "CAPM exige 7,4%; promete 8%: 0,6 puntos por encima, infravalorado."),
],
(2,2): [
("¿Qué es la asignación táctica?", "Desviaciones temporales de los pesos estratégicos", "Los pesos a largo plazo", "La elección del benchmark", "El rebalanceo anual obligatorio", "Se mueve dentro de bandas."),
("¿Qué estrategia no toca la cartera tras la compra?", "Buy and hold", "Rebalanceo constante", "Gestión táctica", "Market timing", "Deja que los pesos deriven."),
("¿Qué requisito debe cumplir un buen benchmark?", "Ser replicable y fijarse de antemano", "Elegirse al final del año", "Ser secreto", "Ser el que mejor haya ido", "Si no, la comparación es tramposa."),
("¿Qué recoge la política de inversión?", "Objetivos, horizonte, restricciones y perfil de riesgo", "Solo la rentabilidad deseada", "El nombre del gestor", "Las comisiones de la competencia", "Es el marco de toda la gestión."),
],
(2,3): [
("¿Qué efecto mide la selección en un análisis de atribución?", "El acierto al elegir valores dentro de cada clase", "La decisión de pesos entre clases", "Las comisiones", "La inflación", "Selección = wp × (Rp − Rb)."),
("¿Qué exigen las normas GIPS sobre las carteras?", "Incluir todas las carteras discrecionales en composites", "Mostrar solo las mejores", "Nada", "Publicar solo un año", "Evita elegir las carteras ganadoras."),
("c", "Benchmark: 60% RV (+10%) y 40% RF (+2%). Cartera: 70% RV y 30% RF con las mismas rentabilidades. ¿Efecto asset allocation de la RV? ((wp − wb) × Rb)", (0.7-0.6)*10, "%", 1, "0,10 × 10% = 1%."),
],
(3,0): [
("¿Qué es la base financiera de un seguro?", "El tipo de interés técnico", "La tabla de mortalidad", "El valor del inmueble", "La franquicia", "Se usa para descontar los pagos futuros."),
("¿Qué tablas de mortalidad se usan en España para la población asegurada?", "Las PER2020", "Las del INE de 1990", "Las de Solvencia I", "No se usan tablas", "Elaboradas con datos de asegurados."),
("¿Qué técnica de gestión del riesgo consiste en asumir los riesgos pequeños con ahorro propio?", "Retener", "Transferir", "Evitar", "Reducir", "También se hace con franquicias."),
("¿Qué norma regula el contrato de seguro?", "La Ley 50/1980", "La Ley 35/2003", "La Ley 20/2015 solo", "El RGPD", "La LOSSEAR regula la supervisión y solvencia."),
("c", "Vida temporal a 1 año: capital de 100.000 €, probabilidad de fallecer del 0,2% e interés técnico del 1%. ¿Prima pura?", 100000*0.002/1.01, "€", 2, "100.000 × 0,002 / 1,01 = 198,02 €."),
],
(3,1): [
("¿Qué es el sobreseguro?", "Asegurar por más del valor real; solo se paga el daño real", "Asegurar por menos del valor", "Tener dos tomadores", "Pagar dos primas", "El seguro no enriquece."),
("¿Qué es la franquicia?", "La parte del daño que asume el asegurado", "La prima total", "El capital asegurado", "Una comisión del mediador", "Abarata la prima."),
("¿Qué permite la subrogación al asegurador?", "Reclamar al culpable lo que ha pagado", "Cancelar la póliza", "Subir la prima", "No pagar el siniestro", "Tras indemnizar, ocupa el lugar del asegurado."),
("c", "Siniestro de 3.000 € con franquicia de 300 €. ¿Indemnización?", 2700, "€", 0, "3.000 − 300 = 2.700 €."),
],
(3,2): [
("En un seguro de salud con cuadro médico, el asegurado…", "Usa la red concertada y paga como mucho un copago", "Elige cualquier médico y recibe reembolso", "Cobra un capital", "No tiene cobertura", "El reembolso de gastos es la otra modalidad."),
("¿Qué es la participación en beneficios en un seguro de ahorro?", "Repartir con el cliente parte del exceso sobre el interés garantizado", "Una comisión del agente", "Un dividendo de la aseguradora", "Un impuesto", "Por ejemplo, el 90% del exceso."),
("¿Quién puede ejercer el rescate de un seguro de vida ahorro?", "El tomador", "El beneficiario", "El asegurado siempre", "El mediador", "También puede cambiar beneficiarios."),
("¿Cómo tributa en IRPF un seguro de vida ahorro cobrado por el propio tomador?", "Como rendimiento del capital mobiliario", "Como rendimiento del trabajo", "Está exento", "En sucesiones", "Diferente de los planes de pensiones."),
("c", "Seguro de reembolso: factura de 200 € y reembolso del 80%. ¿Cuánto recibes?", 160, "€", 0, "200 × 80% = 160 €."),
],
(3,3): [
("¿Qué riesgo cubre un seguro de pérdida de beneficios?", "Los ingresos que deja de obtener una empresa tras un siniestro", "Los daños a terceros", "La jubilación", "La caída de la bolsa", "Es un seguro patrimonial."),
("¿Qué riesgo de reducción de ingresos afecta especialmente a los autónomos?", "La incapacidad temporal", "La subida del euríbor", "La inflación de alimentos", "El cambio de divisa", "Si no trabajan, no facturan."),
("¿Qué riesgo suele priorizarse primero al planificar coberturas familiares?", "El fallecimiento o la invalidez de quien aporta más ingresos", "La rotura del móvil", "Un retraso de un vuelo", "La pérdida del equipaje", "Es lo poco probable y muy grave."),
("¿Qué es un seguro de decesos?", "Un seguro que cubre los gastos del sepelio", "Un seguro de vida ahorro", "Un plan de pensiones", "Un seguro de coche", "Se presta el servicio funerario."),
("c", "Bien de 120.000 € asegurado por 150.000 €. Siniestro total. ¿Indemnización?", 120000, "€", 0, "Sobreseguro: se paga el daño real, 120.000 €."),
("c", "Familia: hipoteca de 90.000 €, educación de los hijos de 60.000 € y gastos futuros de 200.000 €; tienen 70.000 € y un seguro colectivo de 50.000 €. ¿Capital adicional necesario?", 90000+60000+200000-70000-50000, "€", 0, "350.000 − 120.000 = 230.000 €."),
],
(4,0): [
("¿Quién supervisa un plan de empleo con representantes de empresa y trabajadores?", "La comisión de control", "La CNMV", "El depositario solo", "El promotor solo", "Solo existe en los planes de empleo."),
("¿Quién es el promotor de un plan de pensiones de empleo?", "La empresa que lo crea", "El trabajador", "La gestora", "La DGSFP", "Los trabajadores son partícipes."),
("¿Cuál es la comisión de gestión máxima de un fondo de pensiones de renta fija?", "0,85%", "1,50%", "2,25%", "0,20%", "1,30% en renta fija mixta y 1,50% en el resto."),
("¿Qué fondo de pensiones es de renta variable mixta?", "El que tiene entre el 30% y el 75% en renta variable", "El que tiene menos del 30%", "El que tiene más del 75%", "El que no tiene renta variable", "Menos del 30% es renta fija mixta."),
("¿Qué significa que un plan sea de aportación definida?", "Se sabe lo que se aporta, no lo que se cobrará", "Se sabe lo que se cobrará", "No hay aportaciones", "Lo paga el Estado", "La prestación depende de la rentabilidad."),
],
(4,1): [
("¿En qué formas se puede cobrar un plan de pensiones?", "Capital, renta, mixta o disposiciones sin periodicidad", "Solo en capital", "Solo en renta vitalicia", "Solo en acciones", "La elección tiene mucho impacto fiscal."),
("¿Por qué rescatar todo el plan de golpe puede ser mala idea?", "Puede disparar el tipo marginal del IRPF ese año", "Porque está prohibido", "Porque se pierde el dinero", "Porque tributa al 0%", "Repartirlo en varios años suele reducir impuestos."),
("¿Qué reducción existe para las aportaciones anteriores a 2007 cobradas en capital?", "Del 40%, con plazos limitados", "Del 100%", "Del 10%", "Ninguna", "Hay que cobrarlas dentro del plazo previsto."),
("¿Qué es la movilidad de derechos consolidados?", "Traspasar el plan a otro sin tributar", "Rescatarlo en efectivo", "Cambiar el beneficiario", "Aportar más", "Similar al traspaso de fondos."),
("c", "Rescatas 30.000 € de aportaciones anteriores a 2007 en capital con la reducción del 40%. ¿Cuánto se integra en la base?", 18000, "€", 0, "30.000 × 60% = 18.000 €."),
("c", "Repartes un rescate de 40.000 € en 4 años iguales. ¿Cuánto se integra cada año?", 10000, "€", 0, "40.000 / 4 = 10.000 €."),
],
(4,2): [
("¿Qué es la tasa de sustitución?", "La pensión respecto al último salario", "Los años cotizados", "La inflación esperada", "El tipo de interés", "Suele ser inferior al 100%."),
("¿Qué limita también la pensión pública además de la fórmula?", "La pensión máxima", "La inflación", "La edad del cónyuge", "Nada", "Por eso los sueldos altos pierden más poder adquisitivo."),
("c", "Base reguladora de 2.200 € y el 100% por años cotizados. ¿Pensión mensual?", 2200, "€", 0, "2.200 × 100% = 2.200 €."),
("c", "Capital de 150.000 € al jubilarse y rentabilidad real del 2%. ¿Renta anual durante 20 años (pagos a final de año)?", fr(150000,0.02,20), "€", 0, "150.000 × 0,02 / (1 − 1,02⁻²⁰) = 9.174 € al año."),
],
(5,0): [
("¿Qué método de valoración inmobiliaria usa ventas de inmuebles similares?", "Comparación", "Actualización de rentas", "Coste", "Residual", "Ajusta por diferencias."),
("¿Qué método se usa para valorar un solar a partir del edificio que se puede construir?", "Residual", "Comparación", "Coste", "Actualización", "Valor del producto final − costes."),
("c", "Inmueble que genera 24.000 € netos al año y una tasa de capitalización del 5%. ¿Valor por actualización de rentas?", 480000, "€", 0, "24.000 / 0,05 = 480.000 €."),
],
(5,1): [
("¿Qué porcentaje mínimo de liquidez debe mantener un FII?", "10%", "1%", "50%", "70%", "Para atender reembolsos."),
("¿Qué endeudamiento máximo tiene un FII respecto a su patrimonio?", "50%", "10%", "100%", "200%", "Es un límite de apalancamiento."),
("¿Qué porcentaje de las plusvalías por venta de inmuebles debe repartir una SOCIMI?", "50%", "100%", "80%", "0%", "El 80% es de las rentas del alquiler."),
("c", "SOCIMI con 10 millones de rentas de alquiler. ¿Dividendo mínimo por esas rentas?", 8000000, "€", 0, "80% × 10 millones = 8 millones."),
],
(5,2): [
("¿Qué es una hipoteca verde?", "Una hipoteca con mejores condiciones para viviendas eficientes (certificación A o B)", "Una hipoteca para fincas rústicas", "Una hipoteca sin intereses", "Un préstamo personal", "Premia la eficiencia energética."),
("c", "Préstamo lineal de 120.000 € a 10 años al 3% anual. ¿Segunda cuota?", 12000+108000*0.03, "€", 0, "Amortización 12.000 € + intereses 3.240 € = 15.240 €."),
],
(6,0): [
("¿Qué compensación máxima por amortización anticipada tiene un crédito al consumo si queda más de un año?", "1%", "0,5%", "2%", "5%", "Si queda menos de un año, 0,5%."),
("¿Qué es la TAE de un préstamo?", "El coste anual real con comisiones y frecuencia de pago", "El tipo de interés nominal", "El euríbor", "El diferencial", "Permite comparar ofertas."),
("c", "Amortizas anticipadamente 20.000 € de un crédito al consumo con más de un año pendiente. ¿Compensación máxima?", 200, "€", 0, "20.000 × 1% = 200 €."),
],
(6,1): [
("¿Qué base de datos del Banco de España recoge los riesgos de los clientes?", "La CIRBE", "El SEPBLAC", "El FOGAIN", "El RGPD", "Central de Información de Riesgos."),
("¿Qué es la EAD?", "La exposición en el momento del impago", "La probabilidad de impago", "La severidad", "El tipo de interés", "Exposure at default."),
("c", "PD del 1,5%, LGD del 45% y EAD de 80.000 €. ¿Pérdida esperada?", 0.015*0.45*80000, "€", 0, "0,015 × 0,45 × 80.000 = 540 €."),
],
(6,2): [
("¿Qué es la pignoración?", "Prenda sobre activos financieros como garantía", "Una hipoteca sobre un inmueble", "Un aval de un tercero", "Un seguro de crédito", "Se aplican aforos según el activo."),
("¿Cuándo nace la hipoteca como garantía?", "Con su inscripción en el Registro de la Propiedad", "Con la firma privada", "Con el pago de la primera cuota", "Con la tasación", "La inscripción es constitutiva."),
("c", "Usufructuario vitalicio de 25 años. ¿Valor del usufructo (89 − edad, entre 10% y 70%)?", 64, "%", 0, "89 − 25 = 64%."),
],
(6,3): [
("¿Qué es la novación de un préstamo?", "Modificar sus condiciones (plazo, tipo…)", "Cancelarlo", "Venderlo a otra entidad", "Reclamarlo judicialmente", "Una de las soluciones ante dificultades."),
("¿Qué es la dación en pago?", "Entregar el bien al acreedor para cancelar la deuda", "Pagar con dinero", "Pedir un aval", "Ampliar el plazo", "En España no es automática."),
("¿Qué mecanismo permite a particulares de buena fe cancelar deudas impagables?", "La segunda oportunidad", "La dación automática", "El FOGAIN", "La CIRBE", "Exoneración del pasivo insatisfecho."),
("¿En qué fase se clasifica una operación con aumento significativo del riesgo pero sin impago de más de 90 días?", "Fase 2 (vigilancia especial)", "Fase 1", "Fase 3", "Fallido", "Provisión por toda la vida."),
("c", "Hipoteca de 200.000 € a 30 años. En la primera mitad, ¿qué importe de impago (3% del capital) permite el vencimiento anticipado?", 6000, "€", 0, "200.000 × 3% = 6.000 € (o 12 cuotas)."),
("c", "En la segunda mitad del plazo, con el 7% del capital, ¿qué importe?", 14000, "€", 0, "200.000 × 7% = 14.000 € (o 15 cuotas)."),
],
(7,0): [
("¿Cómo se aplica el mínimo personal en el IRPF?", "Se grava a la escala y se resta de la cuota", "Se resta de la base", "No se aplica", "Se suma a la base", "Por eso beneficia por igual a todos."),
("¿Qué tipo de renta es un premio de lotería no exento?", "Ganancia patrimonial con gravamen especial", "Rendimiento del trabajo", "Rendimiento de actividades", "Exento siempre", "Tiene un gravamen especial propio."),
("c", "Vendes con una ganancia de 10.000 €. ¿Cuota con la escala del ahorro (19% hasta 6.000 € y 21% después)?", 6000*0.19+4000*0.21, "€", 0, "1.140 + 840 = 1.980 €."),
],
(7,1): [
("¿Qué es el ITSGF?", "El Impuesto Temporal de Solidaridad de las Grandes Fortunas", "Un impuesto municipal", "El IVA reducido", "Una tasa bancaria", "Desde 3 millones de patrimonio."),
("¿Qué tipo general aplica el IRNR a no residentes de fuera de la UE/EEE?", "24%", "19%", "30%", "15%", "UE/EEE: 19%."),
("¿Qué plazo hay para el Impuesto sobre Donaciones?", "30 días hábiles", "6 meses", "1 año", "15 días naturales", "Sucesiones: 6 meses."),
("c", "Límite conjunto IRPF + IP: el 60% de una base imponible de 200.000 €. ¿Importe máximo?", 120000, "€", 0, "200.000 × 60% = 120.000 €."),
],
(7,2): [
("¿Cuándo tributa el traspaso entre fondos de inversión?", "Nunca: se difiere hasta el reembolso", "Siempre", "Solo si hay ganancia", "Solo con ETF", "Los ETF son la excepción."),
("c", "Cupón de un bono de 1.200 € con retención del 19%. ¿Neto?", 972, "€", 0, "1.200 × 81% = 972 €."),
],
(7,3): [
("¿Qué es el conflicto en la aplicación de la norma?", "Usar actos artificiosos para evitar impuestos sin finalidad económica", "La planificación fiscal legítima", "El fraude con ocultación", "Una deducción autonómica", "Hacienda puede recalificar la operación."),
("c", "Renta vitalicia constituida a los 62 años: tributa el 24%. Cobras 6.000 € al año. ¿Cuánto se integra?", 1440, "€", 0, "6.000 × 24% = 1.440 €."),
("c", "Tipo marginal del 37% y aportación de 1.500 € a un plan. ¿Ahorro fiscal?", 555, "€", 0, "1.500 × 37% = 555 €."),
],
(8,0): [
("¿Qué es una EAFN?", "Una empresa de asesoramiento financiero que solo asesora", "Un banco", "Una gestora de fondos", "Un supervisor", "No puede tener fondos ni valores de clientes."),
("¿Qué es una contraparte elegible?", "La categoría de cliente con menor protección, como bancos o aseguradoras", "Un cliente minorista", "Un pequeño ahorrador", "Un empleado", "Se aplican menos normas de conducta."),
("¿Cada cuánto informa la gestión de carteras al cliente como mínimo?", "Trimestralmente", "Anualmente", "Cada diez años", "Nunca", "Además, alerta por caídas del 10%."),
],
(8,1): [
("¿En cuántos días hábiles deben comunicar los directivos sus operaciones?", "3", "10", "30", "1", "Al emisor y a la CNMV."),
("¿Qué es el spoofing?", "Enviar órdenes sin intención de ejecutarlas para mover el precio", "Comprar acciones propias", "Un contrato de liquidez", "Asesorar a un cliente", "Es manipulación de mercado."),
("¿Qué diligencia se aplica a una persona con responsabilidad pública?", "Reforzada", "Simplificada", "Ninguna", "Normal sin más", "Por mayor riesgo de corrupción."),
],
(8,2): [
("¿Cuál es la multa máxima del RGPD?", "20 millones o el 4% de la facturación mundial", "1 millón", "Un 1% de la facturación", "No hay multas", "Se aplica la cifra mayor."),
("¿En qué plazo debe responderse a un ejercicio de derechos del RGPD?", "1 mes", "72 horas", "1 año", "1 semana", "Prorrogable en algunos casos."),
("¿Desde cuándo se aplica DORA?", "Desde el 17 de enero de 2025", "Desde 2018", "Desde 2030", "Nunca", "Resiliencia operativa digital."),
("¿Qué consecuencia puede tener incumplir el Código Ético de EFPA?", "La retirada de la certificación", "Nada", "Una bonificación", "Una multa del RGPD", "EFPA vela por el cumplimiento."),
],
(9,0): [
("¿Qué caracteriza a la banca privada frente a la personal?", "Grandes patrimonios, equipo multidisciplinar y productos a medida", "Patrimonios pequeños", "Solo cuentas corrientes", "No hay asesoramiento", "La personal atiende patrimonios medios."),
("¿Qué es un multi family office?", "Un servicio de gestión integral para varias familias", "Un banco minorista", "Un seguro", "Una SICAV", "El single atiende a una sola familia."),
("¿Qué servicio implica que la entidad decida dentro de un mandato?", "La gestión discrecional", "La correduría", "El asesoramiento puntual", "La comercialización", "El cliente fija el mandato."),
("¿Qué busca la banca de clientes frente a la de productos?", "Una relación a largo plazo centrada en necesidades", "Vender más productos propios", "Cobrar más comisiones", "Operaciones puntuales", "Pone al cliente en el centro."),
("c", "Comisión de gestión discrecional del 0,8% sobre 500.000 €. ¿Coste anual?", 4000, "€", 0, "500.000 × 0,8% = 4.000 €."),
("c", "Comisión de asesoramiento independiente de 1.500 € fijos con una cartera de 300.000 €. ¿Qué porcentaje supone?", 0.5, "%", 1, "1.500 / 300.000 = 0,5%."),
],
(9,1): [
("¿Qué diferencia la tolerancia de la necesidad de riesgo?", "La tolerancia es lo que quiere asumir; la necesidad, lo que exige su objetivo", "Son lo mismo", "La necesidad la decide el banco", "La tolerancia la fija la ley", "Si la necesidad supera la capacidad, hay que revisar el objetivo."),
("¿En qué fase del ciclo de vida suele empezar la desacumulación?", "En la preservación, tras la jubilación", "En la acumulación", "En la juventud", "Nunca", "Se consumen los ahorros."),
("c", "Objetivo de 60.000 € en 8 años con un 3% anual, aportando a final de año. ¿Aportación anual?", 60000*0.03/(1.03**8-1), "€", 0, "60.000 × 0,03 / (1,03⁸ − 1) = 6.747 €."),
("c", "Joven de 30 años con «100 − edad»: ¿peso orientativo en renta variable?", 70, "%", 0, "100 − 30 = 70%."),
],
(9,2): [
("¿Qué conviene revisar antes de cambiar la cartera de un cliente?", "Las plusvalías latentes y la fiscalidad del cambio", "Solo el color de los informes", "Nada", "La opinión de un foro", "Traspasos y compensaciones pueden ahorrar impuestos."),
("¿Qué riesgo es la longevidad en planificación?", "Vivir más de lo previsto y agotar el patrimonio", "Fallecer joven", "La subida de tipos", "La caída del euro", "Se cubre con rentas vitalicias o márgenes de seguridad."),
("c", "Activos de 420.000 € y pasivos de 180.000 €. ¿Patrimonio neto?", 240000, "€", 0, "420.000 − 180.000 = 240.000 €."),
],
}
