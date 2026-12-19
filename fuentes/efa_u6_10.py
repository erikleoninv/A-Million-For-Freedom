def frances(C, i, n):
    return C*i/(1-(1+i)**-n)

U6 = ("Inversión inmobiliaria", [
("El activo inmobiliario", [
["Características", "Activo **real, ilíquido, heterogéneo, cíclico y apalancado**. Rentabilidad = **rentas + revalorización**.\nValoración: métodos de **comparación**, **actualización de rentas**, **coste** y **residual**."],
["Rentabilidad bruta y neta", "**Bruta = alquiler anual / precio**.\n**Neta = (alquiler − gastos anuales) / (precio + gastos de compra)**."],
["Sostenibilidad y tecnología", "Certificaciones: **LEED** (EE. UU.), **BREEAM** (Reino Unido, la más antigua) y **WELL** (salud y bienestar). Prima verde y descuento marrón.\n**Tokenizar** un inmueble no sustituye a la escritura ni al Registro en España."],
], [
("¿Qué rasgo NO es propio de la inversión inmobiliaria?", "Alta liquidez", "Heterogeneidad", "Ciclicidad", "Uso del apalancamiento", "Vender un inmueble lleva tiempo y costes."),
("La rentabilidad neta de un inmueble se calcula sobre…", "El precio más los gastos de compra", "Solo el precio", "El valor catastral", "La hipoteca", "Y restando los gastos anuales del alquiler."),
("¿Qué certificación se centra en la salud y el bienestar?", "WELL", "LEED", "BREEAM", "ISO 9001", "LEED y BREEAM miden la sostenibilidad general."),
("¿Qué certificación sostenible es la más antigua?", "BREEAM", "LEED", "WELL", "Passivhaus", "BREEAM nació en el Reino Unido."),
("¿Qué efecto tiene tokenizar un inmueble en España?", "Facilita el acceso y la liquidez, pero sigue haciendo falta escritura y Registro", "Sustituye al Registro de la Propiedad", "Elimina los impuestos", "Prohíbe venderlo", "Es una capa tecnológica, no un sustituto legal."),
("c", "Piso de 200.000 € con alquiler de 900 € al mes. ¿Rentabilidad bruta?", 900*12/200000*100, "%", 2, "10.800 / 200.000 = 5,4%."),
("c", "Piso de 200.000 €, 20.000 € de gastos de compra, alquiler de 900 € al mes y 1.800 € de gastos anuales. ¿Rentabilidad neta?", (10800-1800)/220000*100, "%", 2, "(10.800 − 1.800) / 220.000 = 4,09%."),
]),
("Vehículos de inversión", [
["Fondos y sociedades inmobiliarias", "**FII**: mínimo **9 millones**, inmuebles **≥ 70%**, liquidez ≥ 10%, deuda ≤ 50% del patrimonio, valor liquidativo al menos mensual y tasación independiente."],
["SOCIMI", "Capital mínimo **5 millones**; **80%** en inmuebles en alquiler, mantenidos **3 años**. Reparto obligatorio de dividendos: **80%** de las rentas del alquiler, **50%** de las plusvalías por venta de inmuebles y **100%** de los dividendos de participadas.\nSi cumple, tributa al **0%** en el Impuesto sobre Sociedades."],
], [
("¿Qué capital mínimo exige una SOCIMI?", "5 millones de euros", "15 millones", "9 millones", "2,4 millones", "Antes de 2012 eran 15 millones."),
("¿Qué porcentaje de su activo debe tener una SOCIMI en inmuebles para alquilar?", "80%", "70%", "50%", "100%", "El 70% es el mínimo de un FII."),
("¿Qué patrimonio mínimo exige un fondo de inversión inmobiliaria (FII)?", "9 millones", "3 millones", "5 millones", "1 millón", "Además, al menos un 70% en inmuebles."),
("¿Qué porcentaje de las rentas del alquiler debe repartir una SOCIMI como dividendo?", "80%", "100%", "50%", "25%", "Además, el 50% de las plusvalías y el 100% de los dividendos de participadas."),
("¿Cuánto tributa una SOCIMI en el Impuesto sobre Sociedades si cumple los requisitos?", "0%", "25%", "1%", "15%", "La tributación se traslada al socio vía dividendos."),
("¿Cuánto tiempo deben mantenerse los inmuebles de una SOCIMI?", "3 años", "1 año", "5 años", "10 años", "Es un requisito del régimen especial."),
]),
("Hipotecas y amortización", [
["Concesión", "Se analizan **LTV** (préstamo / valor), capacidad de pago, edad, estabilidad de ingresos, historial y ahorro previo. Endeudamiento recomendable **≤ 30–35%** de los ingresos.\n**Ley 5/2019**: FEIN, FiAE y acta notarial previa."],
["Sistema francés", "**Cuota constante**: a = C₀·i / [1 − (1 + i)⁻ⁿ]. Al principio se pagan sobre todo intereses; la amortización va subiendo. Paga **más intereses totales**.\nEn hipotecas mensuales: **tipo anual / 12** y **n en meses**."],
["Sistema lineal", "**Amortización constante** C₀/n. Los intereses bajan, así que la **cuota es decreciente**. Paga **menos intereses totales**.\nHipoteca verde: viviendas con certificación A o B, con mejores condiciones."],
], [
("En el sistema francés, la cuota…", "Es constante", "Es decreciente", "Es creciente", "Solo paga intereses", "Lo que cambia es el reparto entre intereses y amortización."),
("¿Qué sistema paga menos intereses totales con el mismo tipo y plazo?", "El lineal", "El francés", "Pagan lo mismo", "Depende del euríbor", "Devuelve capital más deprisa, así que genera menos intereses."),
("En una hipoteca con cuotas mensuales al 3% anual, ¿qué tipo se usa en la fórmula?", "0,25% mensual", "3% mensual", "36% anual", "0,3% mensual", "3% / 12 = 0,25%, con n en meses."),
("¿Qué es el LTV?", "Préstamo dividido entre el valor de la vivienda", "Cuota dividida entre ingresos", "Valor dividido entre préstamo", "Intereses entre capital", "A menor LTV, más colchón para el banco."),
("¿Qué documentos impone la Ley 5/2019 antes de firmar?", "FEIN, FiAE y acta notarial previa", "DFI y folleto", "KID y test de idoneidad", "Modelo 720", "Refuerzan la transparencia del préstamo hipotecario."),
("c", "Préstamo de 100.000 € a 5 años al 4% con cuotas anuales (francés). ¿Cuota?", frances(100000, 0.04, 5), "€", 2, "a = 100.000 × 0,04 / (1 − 1,04⁻⁵) = 22.462,71 €."),
("c", "Hipoteca de 200.000 € a 25 años al 3% anual con cuotas mensuales. ¿Cuota?", frances(200000, 0.03/12, 300), "€", 2, "i = 0,25% mensual, n = 300: cuota = 948,42 €."),
("c", "Préstamo de 100.000 € a 5 años al 4%, sistema lineal. ¿Cuánto es la primera cuota anual?", 100000/5+100000*0.04, "€", 0, "Amortización 20.000 € + intereses 4.000 € = 24.000 €."),
]),
])

P6 = [
("Hipoteca de 200.000 € a 25 años al 3% mensual (cuota 948,42 €). ¿Cuánto son intereses en la primera cuota?", 200000*0.0025, "€", 2, "200.000 × 0,25% = 500 €; el resto amortiza capital."),
("Préstamo de 100.000 € a 5 años al 4% (francés anual). ¿Intereses totales pagados?", frances(100000,0.04,5)*5-100000, "€", 2, "5 × 22.462,71 − 100.000 = 12.313,55 €."),
("Préstamo de 100.000 € a 5 años al 4% (lineal anual). ¿Intereses totales pagados?", sum((100000-20000*k)*0.04 for k in range(5)), "€", 0, "4.000 + 3.200 + 2.400 + 1.600 + 800 = 12.000 €."),
("Local de 300.000 € alquilado por 1.500 € al mes. ¿Rentabilidad bruta?", 1500*12/300000*100, "%", 2, "18.000 / 300.000 = 6%."),
("Hipoteca de 160.000 € sobre una vivienda tasada en 200.000 €. ¿LTV?", 160000/200000*100, "%", 0, "160.000 / 200.000 = 80%."),
]

U7 = ("Crédito y financiación", [
("Productos de crédito", [
["Préstamo, crédito, leasing y renting", "**Préstamo**: intereses sobre todo el capital. **Crédito**: intereses solo sobre lo dispuesto, más comisión de disponibilidad.\n**Leasing**: financiación con opción de compra. **Renting**: alquiler con servicios y sin opción de compra."],
["Coste real", "La **TAE** incluye comisiones y frecuencia de pago. Crédito al consumo: **14 días** de desistimiento; compensación por amortización anticipada del **1%** (si queda más de 1 año) o **0,5%**.\nHipoteca fija: compensación del **2%** (10 primeros años) y **1,5%** después."],
["Fijo, variable e inversa", "Variable = **índice + diferencial**. **Euríbor**: índice del mercado monetario; **IRPH**: del mercado hipotecario.\n**Hipoteca inversa**: mayores de **65 años** o dependientes; la deuda se paga al fallecer."],
], [
("En una póliza de crédito se pagan intereses…", "Solo sobre lo dispuesto", "Sobre todo el límite", "Solo al vencimiento", "Nunca", "Lo no dispuesto suele llevar comisión de disponibilidad."),
("¿Qué diferencia el leasing del renting?", "El leasing incluye opción de compra", "El renting incluye opción de compra", "Son iguales", "El leasing solo es para particulares", "El renting es un alquiler con servicios."),
("¿Cuántos días de desistimiento tiene un crédito al consumo?", "14 días", "7 días", "30 días", "No tiene", "El consumidor puede desistir sin causa en ese plazo."),
("¿Qué edad mínima exige la hipoteca inversa (salvo dependencia)?", "65 años", "60 años", "70 años", "67 años", "La deuda se cancela con la vivienda al fallecer."),
("El IRPH es un índice…", "Del mercado hipotecario", "Del mercado monetario", "De inflación", "De la bolsa", "El euríbor es del mercado monetario."),
("¿Cuál es la compensación máxima por amortizar una hipoteca fija en los 10 primeros años?", "2%", "1,5%", "0,25%", "5%", "Después del décimo año, el 1,5%."),
("c", "Préstamo de 10.000 € a 3 años al 6% con cuotas mensuales (francés). ¿Cuota mensual?", frances(10000, 0.005, 36), "€", 2, "i = 0,5% mensual, n = 36: cuota = 304,22 €."),
]),
("Riesgo de crédito", [
["Pérdida esperada", "**PE = PD × LGD × EAD**. PD: probabilidad de impago. **LGD: severidad** (lo que se pierde). EAD: exposición en el impago.\nLa garantía reduce la **LGD**, no la PD."],
["Scoring y rating", "**Scoring**: particulares y operaciones masivas. **Rating**: sobre todo empresas.\nRiesgo **jurídico** (validez del contrato o garantía) ≠ riesgo **operacional** (fallos de procesos, personas o sistemas)."],
["Fases de la concesión", "**Estudio → concesión → formalización → seguimiento**.\nRatio de endeudamiento = **todas las cuotas / ingresos netos**, con referencia del 30–35%. Alertas típicas: retirada de la nómina y más deuda en la **CIRBE**."],
], [
("¿Qué factor reduce una buena garantía?", "La LGD (severidad)", "La PD", "La EAD", "El plazo", "Si el cliente no paga, se recupera más; la probabilidad de impago no cambia."),
("¿Para qué se usa sobre todo el scoring?", "Para particulares y operaciones masivas", "Para grandes empresas", "Para bonos soberanos", "Para seguros de vida", "El rating se usa sobre todo con empresas."),
("¿Cuál es el orden de las fases del crédito?", "Estudio, concesión, formalización y seguimiento", "Concesión, estudio, seguimiento y formalización", "Formalización, estudio, concesión y seguimiento", "Seguimiento, estudio, formalización y concesión", "Primero se analiza, luego se decide, se firma y se vigila."),
("El ratio de endeudamiento incluye…", "Todas las cuotas de deuda, incluida la nueva", "Solo la cuota nueva", "Solo la hipoteca", "El capital pendiente total", "Se compara con los ingresos netos."),
("Un error en la tramitación de una garantía es un riesgo…", "Operacional", "De mercado", "De tipo de interés", "Soberano", "Los fallos de procesos o personas son riesgo operacional."),
("c", "Préstamo de 150.000 € con PD del 2% y LGD del 40%. ¿Pérdida esperada?", 0.02*0.4*150000, "€", 0, "PE = 0,02 × 0,40 × 150.000 = 1.200 €."),
("c", "Ingresos netos de 3.200 € al mes, hipoteca nueva de 948,42 € y préstamo de coche de 250 €. ¿Ratio de endeudamiento?", (948.42+250)/3200*100, "%", 1, "(948,42 + 250) / 3.200 = 37,5%, por encima de la referencia."),
]),
("Garantías y apalancamiento", [
["Garantías", "**Fianza solidaria**: el banco reclama directamente al avalista. **Hipoteca**: la inscripción registral es constitutiva. **Prenda**: bienes muebles; sobre activos financieros, **pignoración** con aforos.\n**LTV = préstamo / garantía**; **cobertura = garantía / préstamo**."],
["Nuda propiedad", "Usufructo vitalicio = **89 − edad** (entre el 10% y el 70%); **nuda propiedad = 100% − usufructo**."],
["Apalancamiento", "**ROE = ROA + (ROA − i)·D/E**. Favorable si la inversión rinde más que el coste de la deuda; si rinde menos, reduce el ROE. Amplifica **en los dos sentidos**."],
], [
("Con una fianza solidaria, el banco…", "Puede reclamar directamente al avalista", "Debe reclamar antes al deudor", "No puede reclamar al avalista", "Solo cobra al fallecer el deudor", "No hay beneficio de excusión."),
("¿Qué activo tiene normalmente el aforo más alto al pignorarse?", "Un depósito", "Renta variable", "Renta fija high yield", "Criptoactivos", "Cuanto más seguro y líquido, más se admite como garantía."),
("¿Cuándo es favorable el apalancamiento?", "Cuando la inversión rinde más que el coste de la deuda", "Siempre", "Cuando los tipos suben", "Nunca", "Si rinde menos, el ROE cae por debajo del ROA."),
("En la fórmula del ROE, D/E es…", "Deuda entre fondos propios", "Deuda entre inversión total", "Deuda entre ingresos", "Fondos propios entre deuda", "Es el apalancamiento sobre el capital propio."),
("c", "Usufructuario vitalicio de 70 años. ¿Qué porcentaje vale la nuda propiedad?", 100-(89-70), "%", 0, "Usufructo = 89 − 70 = 19%; nuda propiedad = 81%."),
("c", "Inversión de 100.000 € que rinde un 8%, financiada con 60.000 € de deuda al 5%. ¿ROE?", 8+(8-5)*60000/40000, "%", 1, "ROE = 8% + (8% − 5%) × 1,5 = 12,5%."),
("c", "Hipoteca de 200.000 € sobre una vivienda tasada en 250.000 €. ¿Ratio de cobertura?", 250000/200000*100, "%", 0, "Cobertura = 250.000 / 200.000 = 125%."),
]),
("Gestión de la insolvencia", [
["Clasificación", "**Fase 1**: normal (provisión a 12 meses). **Fase 2**: vigilancia especial, aumento significativo del riesgo (típicamente más de 30 días de impago). **Fase 3**: dudoso, **más de 90 días**. Fases 2 y 3 → provisión por toda la vida."],
["Vencimiento anticipado", "Hipotecas (Ley 5/2019): **3% o 12 cuotas** en la primera mitad del plazo; **7% o 15 cuotas** en la segunda, con requerimiento y un mes de plazo."],
["Soluciones y vía judicial", "Carencia, alargar plazo, novación, reunificación, venta o dación. **Fallido ≠ deuda perdonada**: se sigue reclamando. En España **no hay dación en pago automática**. Particulares de buena fe: **segunda oportunidad**."],
], [
("¿A partir de cuántos días de impago una operación es dudosa por morosidad?", "Más de 90 días", "Más de 30 días", "Más de 15 días", "Más de 180 días", "Más de 30 días suele llevar a vigilancia especial (fase 2)."),
("¿Qué significa dar una deuda por fallida?", "Darla de baja del balance, pero seguir reclamándola", "Perdonarla", "Venderla siempre", "Que el cliente ya pagó", "Es un tratamiento contable, no una condonación."),
("En la primera mitad del plazo de una hipoteca, el vencimiento anticipado exige impagos de…", "3% del capital o 12 cuotas", "7% o 15 cuotas", "1 cuota", "6 cuotas", "En la segunda mitad: 7% o 15 cuotas."),
("¿Hay dación en pago automática en España?", "No: tras la subasta se sigue debiendo el resto", "Sí, siempre", "Solo en hipotecas variables", "Solo si lo pide el banco", "Salvo que se pacte o se aplique la segunda oportunidad."),
]),
])

P7 = [
("Préstamo de 10.000 € a 3 años al 6% mensual (cuota 304,22 €) y comisión de apertura del 2%. ¿Coste total (intereses + comisión)?", frances(10000,0.005,36)*36-10000+200, "€", 2, "Intereses = 36 × 304,22 − 10.000 = 951,90 €; más 200 € de comisión = 1.151,90 €."),
("Hipoteca variable de 200.000 € a 25 años. Si el tipo pasa del 3% al 5%, ¿cuál es la nueva cuota mensual?", frances(200000,0.05/12,300), "€", 2, "Con i = 5%/12 y n = 300: cuota = 1.169,18 €."),
("Euríbor al 3,314% más un diferencial del 0,75%. ¿Tipo aplicable?", 3.314+0.75, "%", 3, "3,314% + 0,75% = 4,064%."),
("Fondo pignorado de 50.000 € con un aforo del 70%. ¿Garantía admitida?", 50000*0.7, "€", 0, "50.000 × 70% = 35.000 €."),
("Inversión que rinde un 3%, con D/E de 1,5 y deuda al 5%. ¿ROE?", 3+(3-5)*1.5, "%", 1, "3% + (3% − 5%) × 1,5 = 0%: el apalancamiento juega en contra."),
("Usufructuario vitalicio de 30 años. ¿Valor del usufructo en %?", min(70,max(10,89-30)), "%", 0, "89 − 30 = 59%, dentro de los límites del 10% al 70%."),
]

U8 = ("Fiscalidad", [
("El IRPF", [
["Bases general y del ahorro", "**Base del ahorro**: intereses, dividendos, seguros y ganancias por transmisión.\n**Base general**: trabajo, actividades, **alquileres** y ganancias sin transmisión (premios).\nCompensación cruzada entre rendimientos y ganancias: límite del **25%**; el resto, en 4 años."],
["Mínimo personal y liquidación", "Mínimo personal: **5.550 €**. No se resta de la base: se aplica la escala sobre él y **se resta de la cuota**."],
["Ganancias patrimoniales", "Ganancia = transmisión − adquisición. **Antiaplicación de pérdidas**: si recompras en **2 meses** (cotizados) o **1 año** (no cotizados).\nCoeficientes de abatimiento: solo para la ganancia hasta el **19-01-2006** y con un límite de **400.000 €** de valor de transmisión."],
], [
("¿En qué base tributan los alquileres de inmuebles?", "En la base general", "En la base del ahorro", "Están exentos", "En el Impuesto sobre el Patrimonio", "Los rendimientos del capital inmobiliario van a la general."),
("¿En qué base tributa un premio de un concurso?", "En la general (ganancia sin transmisión)", "En la del ahorro", "En la de sociedades", "No tributa", "Las ganancias que no proceden de una transmisión van a la general."),
("¿Cuánto es el mínimo personal general?", "5.550 €", "15.000 €", "2.400 €", "700.000 €", "Se grava a la escala y se resta de la cuota."),
("Vendes acciones cotizadas con pérdidas y recompras a los 20 días. ¿Qué pasa?", "No puedes aplicar la pérdida hasta vender las nuevas", "La pérdida se aplica igual", "Pagas una multa", "Se convierte en ganancia", "Es la regla de los 2 meses para valores cotizados."),
("¿Qué límite tiene la compensación de pérdidas patrimoniales con rendimientos del capital mobiliario?", "El 25% de esos rendimientos", "El 100%", "El 10%", "No se pueden compensar", "El exceso se arrastra 4 años."),
("¿Hasta qué fecha se considera la ganancia para los coeficientes de abatimiento?", "19-01-2006", "31-12-1996", "01-01-2015", "No hay fecha", "Solo la parte generada hasta ese día se beneficia."),
("c", "Pérdida de 4.000 € al vender un fondo e intereses de 10.000 €. ¿Cuánta pérdida puedes compensar este año?", min(4000, 0.25*10000), "€", 0, "Máximo el 25% de 10.000 = 2.500 €; el resto, en los 4 años siguientes."),
]),
("Otros impuestos", [
["Sociedades e ISD", "**IS**: tipo general **25%**; exención del **95%** de dividendos y plusvalías de participaciones ≥ 5% mantenidas 1 año.\n**ISD**: paga el heredero. Plazos: **6 meses** (sucesiones) y **30 días hábiles** (donaciones). Seguro de vida con tomador distinto del beneficiario → ISD."],
["Residencia y no residentes", "Residente: más de **183 días** en España, núcleo de intereses económicos o presunción por cónyuge e hijos menores.\nIRNR: **24%** general; **19%** para UE/EEE y para dividendos, intereses y ganancias."],
["Patrimonio y modelo 720", "**IP**: mínimo exento **700.000 €**; vivienda habitual exenta hasta **300.000 €**. Límite conjunto IRPF + IP: **60%** de la base imponible del IRPF.\n**ITSGF**: desde 3 millones. **Modelo 720**: bienes en el extranjero de más de **50.000 €** por categoría."],
], [
("¿Cuál es el tipo general del Impuesto sobre Sociedades?", "25%", "19%", "30%", "15%", "Hay tipos reducidos para microempresas y entidades de reducida dimensión."),
("¿Qué plazo hay para liquidar el Impuesto sobre Sucesiones?", "6 meses", "30 días hábiles", "1 año", "3 meses", "Las donaciones tienen 30 días hábiles."),
("Un seguro de vida con tomador y beneficiario distintos tributa en…", "El ISD", "El IRPF como ahorro", "El IS", "No tributa", "Si coinciden, tributa en el IRPF."),
("¿Cuántos días de estancia hacen a alguien residente fiscal en España?", "Más de 183 días", "Más de 90 días", "Más de 365 días", "Más de 120 días", "También el núcleo de intereses económicos."),
("¿Cuál es el mínimo exento general del Impuesto sobre el Patrimonio?", "700.000 €", "300.000 €", "3.000.000 €", "50.000 €", "300.000 € es la exención de la vivienda habitual."),
("¿Cuándo hay que presentar el modelo 720?", "Si se superan 50.000 € por categoría de bienes en el extranjero", "Siempre que se tenga una cuenta fuera", "Solo con inmuebles", "Si se superan 700.000 €", "Se presenta del 1 de enero al 31 de marzo."),
]),
("Fiscalidad de las inversiones", [
["Depósitos y renta fija", "Intereses y cupones: **rendimientos del capital mobiliario**, base del ahorro y retención del **19%**. Las **Letras del Tesoro no tienen retención**.\n**Lavado de cupón**: antiaplicación de 2 meses."],
["Acciones", "Dividendos: rendimiento del capital mobiliario. Ventas: ganancia o pérdida con criterio **FIFO** (primero en entrar, primero en salir).\nVenta de **derechos de suscripción**: ganancia patrimonial con retención del 19%."],
["Fondos, derivados y cripto", "**Traspasos entre fondos sin tributar**, salvo los **ETF**. Las IIC tributan al **1%**.\nDerivados: ganancia o pérdida sin retención. **Criptoactivos**: también tributa la **permuta entre criptoactivos**; modelo 721."],
], [
("¿Qué retención tienen las Letras del Tesoro al amortizarse?", "Ninguna", "19%", "21%", "15%", "Es una de las excepciones a la retención."),
("¿Qué criterio se usa para calcular la ganancia al vender parte de unas acciones compradas en varias veces?", "FIFO: se venden primero las más antiguas", "LIFO: las más recientes", "Precio medio", "El que elija el contribuyente", "Primero en entrar, primero en salir."),
("¿Pueden traspasarse ETF sin tributar?", "No, el régimen de traspasos no aplica a los ETF", "Sí, como cualquier fondo", "Solo si son europeos", "Solo con más de 10 años", "Tributan como acciones al venderlos."),
("Cambiar bitcoin por ether…", "Tributa como ganancia o pérdida patrimonial", "No tributa hasta pasar a euros", "Tributa como rendimiento del trabajo", "Está exento", "La permuta entre criptoactivos es una alteración patrimonial."),
("La venta de derechos de suscripción genera…", "Una ganancia patrimonial con retención del 19%", "Un rendimiento del trabajo", "Una reducción del coste de las acciones sin tributar", "Nada", "Así es desde 2017."),
("c", "Un depósito paga 1.000 € de intereses brutos con retención del 19%. ¿Cuánto cobra el cliente?", 1000*0.81, "€", 0, "1.000 − 190 = 810 €."),
("c", "Compras 100 acciones a 10 € y luego 100 a 14 €. Vendes 150 a 16 €. ¿Ganancia por FIFO?", 100*(16-10)+50*(16-14), "€", 0, "100 × 6 + 50 × 2 = 700 €."),
("c", "Fondo A comprado por 10.000 € y traspasado a B cuando valía 15.000 €. Reembolsas B por 18.000 €. ¿Ganancia al reembolsar?", 18000-10000, "€", 0, "El traspaso conserva el coste de 10.000 €: ganancia de 8.000 €."),
]),
("Previsión social y seguros", [
["Planes de pensiones", "Reducción máxima de **1.500 €** (más **8.500 €** por aportaciones de empresa), con el límite del **30%** de los rendimientos del trabajo y actividades.\nAl cobrar: **rendimiento del trabajo**. Reducción del 40% en capital por aportaciones anteriores a 2007."],
["Seguros", "Tomador = beneficiario → **IRPF**; distintos → **ISD**. Renta vitalicia: tributa un porcentaje según la edad (a los 70 años o más, el **8%**).\nPIAS: 8.000 €/año y 240.000 € en total; **SIALP**: 5.000 €/año y garantía del 85%."],
["Planificación fiscal", "Planificación (legítima) ≠ fraude ≠ conflicto en la aplicación de la norma.\nAl heredar desaparece la plusvalía latente (**plusvalía del muerto**); donar sí genera ganancia al donante, salvo empresa familiar con reducción del 95%."],
], [
("¿Cuál es el límite general de reducción por aportaciones a planes individuales?", "1.500 €", "8.000 €", "8.500 €", "10.000 €", "Los 8.500 € adicionales son por contribuciones de la empresa."),
("Si fallece el partícipe de un plan de pensiones, el beneficiario tributa en…", "El IRPF, como rendimiento del trabajo", "El ISD", "No tributa", "El IS", "Es una excepción: no va al Impuesto sobre Sucesiones."),
("¿Qué porcentaje de una renta vitalicia tributa si se constituye a los 70 años o más?", "8%", "20%", "40%", "100%", "Cuanto más tarde se constituye, menos porcentaje tributa."),
("¿Qué es la plusvalía del muerto?", "La plusvalía latente que no tributa en el IRPF al heredar", "Un impuesto municipal", "La ganancia de vender una herencia", "Una deducción por fallecimiento", "El heredero adquiere al valor de la herencia."),
("¿Cuál es la aportación máxima anual a un SIALP?", "5.000 €", "8.000 €", "1.500 €", "10.000 €", "Debe garantizar al menos el 85% de lo aportado."),
("c", "Jubilado que constituye a los 67 años una renta vitalicia de 1.000 € al mes; tributa el 20%. ¿Cuánto integra al año en la base del ahorro?", 12000*0.2, "€", 0, "12.000 × 20% = 2.400 €."),
("c", "Autónomo con 40.000 € de rendimiento neto aporta 4.000 € a un plan individual. ¿Cuánto puede reducir?", min(4000,1500,0.3*40000), "€", 0, "Máximo 1.500 €; el límite del 30% (12.000 €) no limita."),
]),
])

P8 = [
("Segunda vivienda con un valor catastral revisado de 120.000 € (imputación del 1,1%). ¿Renta imputada?", 120000*0.011, "€", 0, "1,1% × 120.000 = 1.320 €."),
("Letra del Tesoro comprada por 9.700 € y amortizada por 10.000 €. ¿Rendimiento del capital mobiliario?", 300, "€", 0, "10.000 − 9.700 = 300 €, sin retención."),
("Patrimonio neto de 1.500.000 € con una vivienda habitual de 400.000 €. ¿Base liquidable del Impuesto sobre el Patrimonio (sin bonificaciones)?", 1500000-300000-700000, "€", 0, "1.500.000 − 300.000 (vivienda) − 700.000 (mínimo) = 500.000 €."),
("Dividendo bruto de 2.000 € con retención del 19%. ¿Importe neto cobrado?", 2000*0.81, "€", 0, "2.000 × 81% = 1.620 €."),
("Venta de un fondo con 5.000 € de ganancia. ¿Retención a cuenta (19%)?", 5000*0.19, "€", 0, "5.000 × 19% = 950 €."),
]

U9 = ("Cumplimiento normativo", [
("Servicios de inversión (MiFID II)", [
["Asesoramiento y entidades", "**Asesoramiento** = recomendación personalizada sobre un instrumento concreto. Lo dicho al público en general no es asesoramiento.\n**AV**: no negocia por cuenta propia. **SV**: sí. **SGC**: gestión y asesoramiento. **EAFN**: solo asesora y no tiene fondos ni valores de clientes."],
["Clientes", "Minorista, profesional y contraparte elegible. **Profesional a petición**: 2 de 3 requisitos (10 operaciones por trimestre durante 4 trimestres; cartera de más de 500.000 €; 1 año trabajando en el sector)."],
["Conveniencia e idoneidad", "**Conveniencia**: conocimientos y experiencia; si no es conveniente se advierte, pero se puede ejecutar.\n**Idoneidad** (asesoramiento y gestión): además situación financiera, objetivos y preferencias de sostenibilidad; si no es idóneo, **no se recomienda**.\n**Solo ejecución**: producto no complejo + iniciativa del cliente + advertencia."],
["Incentivos y competencias", "Asesoramiento independiente y gestión de carteras: **sin incentivos** (salvo beneficios no monetarios menores).\nGestión de carteras: informe trimestral y alerta por caída del **10%**.\nGuía Técnica 4/2017 de la CNMV: **80 h** para informar y **150 h** para asesorar, con 6 meses de experiencia."],
], [
("¿Qué entidad NO puede negociar por cuenta propia?", "La agencia de valores", "La sociedad de valores", "Un banco", "Ninguna puede", "La AV solo actúa por cuenta de terceros."),
("¿Qué evalúa el test de conveniencia?", "Conocimientos y experiencia del cliente", "Su situación financiera y objetivos", "Sus preferencias de sostenibilidad", "Su historial de crédito", "La idoneidad añade situación financiera, objetivos y sostenibilidad."),
("Si un producto no es idóneo para el cliente en asesoramiento…", "No se le puede recomendar", "Se le advierte y se ejecuta", "Se ejecuta sin más", "Se le cobra más", "En conveniencia sí se puede ejecutar con advertencia."),
("Para ser profesional a petición hay que cumplir…", "2 de los 3 requisitos", "Los 3 requisitos", "Solo tener más de 500.000 €", "Solo trabajar en el sector", "Operaciones frecuentes, cartera de más de 500.000 € y experiencia profesional."),
("¿Puede un asesor independiente quedarse incentivos de terceros?", "No, salvo beneficios no monetarios menores", "Sí, si los comunica", "Sí, siempre", "Solo si son pequeños", "Si los recibe, debe devolverlos al cliente."),
("¿Cuántas horas de formación exige la Guía Técnica 4/2017 para asesorar?", "150 horas", "80 horas", "20 horas", "300 horas", "80 horas son para informar."),
("¿Qué condiciones permiten el servicio de solo ejecución?", "Producto no complejo, iniciativa del cliente y advertencia", "Cualquier producto con advertencia", "Solo con clientes profesionales", "Producto complejo y firma del cliente", "Sin esas tres condiciones hay que evaluar la conveniencia."),
]),
("Abuso de mercado y blanqueo", [
["Información privilegiada", "Debe ser **concreta, no pública, referida a un emisor o instrumento y con efecto apreciable en el precio**.\nDirectivos: comunican sus operaciones en **3 días hábiles**; **periodo cerrado de 30 días** antes de los resultados. Las listas de iniciados se conservan **5 años**."],
["Manipulación", "Spoofing, wash trades, pump and dump o manipular índices. El **contrato de liquidez** es una práctica de mercado aceptada; recompras y estabilización tienen puerto seguro."],
["Blanqueo de capitales", "Fases: **colocación → estratificación → integración**. **Titular real**: más del 25% o control.\nDiligencia reforzada para **PRP** (personas con responsabilidad pública). Operación sospechosa: examen especial → comunicación al **SEPBLAC** → abstención y **no revelar** al cliente. Documentos: **10 años**."],
], [
("¿Cuál NO es un requisito de la información privilegiada?", "Que sea pública", "Que sea concreta", "Que afecte apreciablemente al precio", "Que se refiera a un emisor o instrumento", "Precisamente debe ser no pública."),
("¿Cuál es el orden de las fases del blanqueo?", "Colocación, estratificación e integración", "Integración, colocación y estratificación", "Estratificación, integración y colocación", "Colocación, integración y estratificación", "Primero se introduce el dinero, luego se oculta su rastro y al final se integra en la economía legal."),
("¿A partir de qué participación se es titular real?", "Más del 25% o control", "Más del 50%", "Más del 10%", "Cualquier participación", "Si no hay nadie, se consideran los administradores."),
("Ante una operación sospechosa, ¿qué NO debe hacer la entidad?", "Avisar al cliente de que se ha comunicado", "Hacer un examen especial", "Comunicarla al SEPBLAC", "Abstenerse de ejecutarla", "Está prohibido revelarlo al cliente."),
("¿Cuánto dura el periodo cerrado de los directivos antes de publicar resultados?", "30 días", "15 días", "3 días", "90 días", "Durante ese periodo no pueden operar con valores del emisor."),
("¿Durante cuánto tiempo hay que conservar la documentación de prevención del blanqueo?", "10 años", "5 años", "2 años", "20 años", "Las listas de iniciados se conservan 5 años."),
("Un contrato de liquidez es…", "Una práctica de mercado aceptada", "Una forma de manipulación", "Información privilegiada", "Un delito de blanqueo", "Está permitido con las condiciones de la CNMV."),
]),
("Datos, cripto y ética", [
["Protección de datos", "**RGPD** + **LOPDGDD** (Ley Orgánica 3/2018); la LOPD 15/1999 está derogada.\nDerechos: acceso, rectificación, supresión, oposición, limitación, portabilidad. Respuesta en **1 mes**. Brecha de seguridad: aviso a la **AEPD en 72 horas**. Multas de hasta **20 millones o el 4%** de la facturación mundial."],
["MiCA y finanzas digitales", "**EMT**: referenciado a una moneda oficial. **ART**: a otros activos o una cesta. Los NFT únicos y los security tokens quedan fuera de MiCA.\n**DORA** (resiliencia digital) se aplica desde el 17 de enero de 2025. En España, desde el **1 de julio de 2026** solo operan proveedores de criptoactivos autorizados."],
["Código Ético de EFPA", "El **interés del cliente** va por delante. Los conflictos de interés se gestionan y revelan. Si no dominas una materia, **deriva al especialista**. La confidencialidad cede ante obligaciones legales (SEPBLAC). Incumplir puede llevar a **retirar la certificación**."],
], [
("¿En cuánto tiempo hay que notificar una brecha de datos a la AEPD?", "72 horas", "1 mes", "7 días", "24 horas", "Es el plazo del RGPD."),
("¿Qué ley de protección de datos está derogada?", "La LOPD 15/1999", "El RGPD", "La LOPDGDD", "La LSSI", "Hoy rigen el RGPD y la LOPDGDD."),
("Una stablecoin referenciada a un único euro es, según MiCA…", "Un EMT (token de dinero electrónico)", "Un ART", "Un NFT", "Un security token", "El ART se referencia a otros activos o a una cesta."),
("¿Qué quedan fuera de MiCA?", "Los NFT únicos y los security tokens", "Las stablecoins", "Los utility tokens", "Los proveedores de custodia", "Los security tokens se rigen por MiFID."),
("Según el Código Ético de EFPA, si un asesor no domina una materia debe…", "Derivar al cliente a un especialista", "Asesorar igualmente", "Rechazar al cliente sin explicación", "Cobrar menos", "La competencia profesional incluye reconocer los propios límites."),
("La confidencialidad del asesor cede ante…", "Las obligaciones legales, como comunicar al SEPBLAC", "La petición de un familiar del cliente", "La petición de otro cliente", "Nada", "La ley prevalece sobre el deber de secreto."),
]),
])

P9 = []

U10 = ("Asesoramiento y planificación", [
("El cliente y los servicios", [
["Banca de clientes", "**Banca de productos**: parte de lo que la entidad quiere vender. **Banca de clientes**: parte de las necesidades y busca una relación a largo plazo.\n**Banca personal**: patrimonios medios. **Banca privada**: grandes patrimonios, equipo multidisciplinar y productos a medida."],
["Quién decide", "**Correduría**: decide el cliente sin recomendación. **Asesoramiento**: la entidad recomienda y el cliente decide. **Gestión discrecional**: decide la entidad dentro del mandato.\n**Family office**: gestión integral y entre generaciones de grandes fortunas."],
], [
("En la gestión discrecional, ¿quién toma las decisiones de inversión?", "La entidad, dentro del mandato", "El cliente", "El depositario", "La CNMV", "En el asesoramiento recomienda la entidad, pero decide el cliente."),
("La banca de clientes se caracteriza por…", "Partir de las necesidades del cliente y buscar una relación duradera", "Vender los productos de la entidad", "Atender solo a grandes fortunas", "No cobrar comisiones", "Es lo contrario de la banca de productos."),
("¿Qué servicio gestiona de forma integral el patrimonio de una gran familia entre generaciones?", "El family office", "La correduría", "La banca personal", "El asesoramiento puntual", "Puede ser single o multi family office."),
("En la correduría…", "Decide el cliente sin recomendación", "Recomienda la entidad", "Decide la entidad", "Decide un tribunal", "Es un servicio de ejecución de órdenes."),
]),
("El proceso de planificación", [
["Seis fases", "**Relación → datos y objetivos → análisis → plan → implantación → seguimiento**. Es un proceso **circular**, no un trabajo de una sola vez."],
["Ciclo de vida", "**Acumulación → consolidación → preservación (desacumulación) → transmisión**.\nEl **capital humano** de un joven (sus ingresos futuros) justifica más renta variable."],
["Objetivos y riesgo", "Objetivos **SMART**: con cifra y plazo. Prioridades: **fondo de emergencia, protección y deudas caras** antes de invertir.\n**Tolerancia** (querer) ≠ **capacidad** (poder) ≠ **necesidad** de riesgo. Se aplica la **menor** entre tolerancia y capacidad."],
], [
("¿Cuál es la última fase del proceso de planificación financiera?", "El seguimiento", "La implantación", "El análisis", "La firma del contrato", "Y vuelve a empezar: el proceso es circular."),
("¿Qué justifica que un joven tenga más renta variable?", "Su capital humano y su largo horizonte", "Que tiene más patrimonio", "Que necesita liquidez", "Que la renta fija está prohibida", "Sus ingresos futuros actúan como un activo estable."),
("Un cliente quiere mucho riesgo, pero su situación solo le permite un riesgo bajo. ¿Qué nivel se aplica?", "El menor: el que permite su capacidad", "El que quiere el cliente", "La media de ambos", "El máximo del producto", "Se aplica el menor entre tolerancia y capacidad."),
("¿Qué va antes de invertir para otros objetivos?", "Fondo de emergencia, protección y pagar deudas caras", "Comprar acciones", "Contratar un plan de pensiones", "Comprar una segunda vivienda", "Son la base de cualquier plan."),
("¿Qué significa que un objetivo sea SMART?", "Que tiene cifra concreta y plazo", "Que es ambicioso", "Que está diversificado", "Que es fiscalmente eficiente", "Se convierte un deseo en un objetivo medible."),
("c", "El cliente quiere 30.000 € en 5 años y lo tiene todo por ahorrar. Sin rentabilidad, ¿cuánto debe ahorrar al mes?", 30000/60, "€", 0, "30.000 / 60 meses = 500 € al mes (con rentabilidad, algo menos)."),
]),
("Diagnóstico y plan", [
["Estados del cliente", "**Balance** = foto: patrimonio neto = activo − pasivo. **Flujo de caja** = película: capacidad de ahorro.\nFondo de emergencia: **3–6 meses de gastos**. Endeudamiento ≤ 30–35%."],
["Riesgos olvidados", "Longevidad e inflación. **Riesgo de secuencia**: una gran caída justo antes o al inicio de la jubilación es la más dañina.\nAntes de cambiar una cartera, revisa las **plusvalías latentes** (traspasos, compensación)."],
["Reajuste y reequilibrio", "**Reajuste** (glide path): reducir el riesgo al acortarse el horizonte. **Reequilibrio**: volver a los pesos objetivo tras los movimientos del mercado.\nMejor reequilibrar con **traspasos o aportaciones** para reducir costes e impuestos."],
], [
("¿Qué muestra el balance personal?", "El patrimonio neto en un momento (activo − pasivo)", "La capacidad de ahorro mensual", "La rentabilidad de la cartera", "La pensión futura", "El flujo de caja muestra la capacidad de ahorro."),
("¿Qué fondo de emergencia se recomienda?", "Entre 3 y 6 meses de gastos", "Un año de ingresos", "Un mes de gastos", "No hace falta", "Si hay menos, lo primero es reforzarlo."),
("¿Qué es el riesgo de secuencia?", "Sufrir una gran caída justo antes o al inicio de la jubilación", "Que suban los tipos", "Que el cliente cambie de asesor", "Que falle la secuencia de órdenes", "Las retiradas en mercados bajistas consumen capital de forma irreversible."),
("Reducir el peso de la renta variable porque se acerca la jubilación es…", "Un reajuste (glide path)", "Un reequilibrio", "Market timing", "Una asignación táctica", "El reequilibrio solo devuelve la cartera a sus pesos objetivo."),
("Diferencia entre plan de inversión y planificación financiera:", "El plan de inversión cubre un objetivo; la planificación es integral y continua", "Son lo mismo", "La planificación solo trata impuestos", "El plan de inversión dura toda la vida", "El plan de inversión es una pieza dentro de la planificación."),
("c", "Cliente con 18.000 € en cuentas y 2.500 € de gastos al mes. ¿Cuántos meses de fondo de emergencia tiene?", 18000/2500, "meses", 1, "18.000 / 2.500 = 7,2 meses: bien cubierto."),
("c", "Cartera de 100.000 € al 60/40. La renta variable sube un 20% y la fija un 2%. ¿Cuánta renta variable vendes para volver al 60/40?", 72000-0.6*(72000+40800), "€", 0, "Total 112.800 €; objetivo 67.680 € en renta variable; se venden 72.000 − 67.680 = 4.320 €."),
]),
])

P10 = [
("Activos de 350.000 € y deudas de 140.000 €. ¿Patrimonio neto?", 350000-140000, "€", 0, "Patrimonio neto = activo − pasivo = 210.000 €."),
("Ingresos netos de 3.000 € al mes y gastos de 2.400 €. ¿Tasa de ahorro?", (3000-2400)/3000*100, "%", 0, "600 / 3.000 = 20%."),
("Renta de 1.000 € al mes durante 25 años con un 2% anual nominal (tipo mensual 2%/12, pagos a final de mes). ¿Capital necesario?", 1000*(1-(1+0.02/12)**-300)/(0.02/12), "€", 0, "i = 0,02/12, n = 300: VA = 1.000 × (1 − (1 + i)⁻³⁰⁰) / i = 235.930 €."),
("Gastos de 3.200 € al mes. ¿Fondo de emergencia de 6 meses?", 3200*6, "€", 0, "3.200 × 6 = 19.200 €."),
]
