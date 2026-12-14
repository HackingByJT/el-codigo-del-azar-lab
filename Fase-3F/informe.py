from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-3F.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Consolidación de la fase 3')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 3F                                   SÍNTESIS          •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     CIERRE DOCUMENTAL                                                     0'+str(i)+'    /    06',9,'Helvetica-Bold',teal)
 y=663
def para(s):
 global y
 for l in simpleSplit(s,'Helvetica',11.4,510):line(42,y,l,11.4);y-=15
 y-=10
def head(s):
 global y
 line(42,y,s,15,'Helvetica-Bold',teal);y-=25
def table(rows,widths):
 global y
 for i,row in enumerate(rows):
  c.setFillColor(HexColor(navy if not i else ['#E2F2EF','#F3F7F9'][i%2]));c.rect(42,y-8,516,25,fill=1,stroke=0);x=50
  for v,w in zip(row.split('|'),widths):
   line(x,y,v,10,'Helvetica-Bold' if not i else 'Helvetica','#FFFFFF' if not i else navy);x+=w
  y-=25
 y-=16
def end():
 print(y);assert y>30;c.showPage()
page(1,'Fase 3  /  Qué sabemos y qué falta')
para('La revisión amplía la investigación de loterías y somete los pronósticos de béisbol y baloncesto a precios históricos. Ninguna de las pruebas económicas nuevas demuestra una ganancia neta sostenible. El expediente queda abierto para los documentos indicados en el inventario. La fase 4 sigue sin iniciar.')
head('Guía de lectura')
table(['Bloque|Qué se incorporó|Límite principal','3D.1 · Dominicana|Planes y escenarios por operador|Reglas para coincidencias','3D.2 · Internacional|Baloto, Mega-Sena y La Primitiva|Ventas, reparto y vigencia','3D.3 · Fiscalidad|12 ejemplos en ocho mercados|Perfil de cada ganador','3E.1 · Deportes|4.192 cruces con precios|Disponibilidad de la cuota','3F · Consolidación|56 tablas consultables en SQLite|Incluyen registros derivados'],[127,213,176])
head('El hallazgo contable')
para('La diferencia de 46,48 millones de euros observada en La Primitiva en 2025 queda reducida a un residuo de -363,72 euros al incorporar la variación del bote y la diferencia de reintegros. La página 3 detalla el cálculo. El residuo se conserva para una eventual conciliación oficial.')
head('El hallazgo deportivo')
para('Un ejemplo de MLB ilustra por qué hay que mostrar costos. Con una unidad por selección, el modelo de frecuencia histórica ganó en bruto un 0,37 %. Al añadir un gasto supuesto de 0,01 unidades por apuesta, el saldo medio bajó a -0,63 %. El intervalo incluye tanto pérdidas como ganancias.')
head('Cómo utilizar los archivos')
para('Laboratorio-3F contiene el inventario de pendientes, las fuentes y el detalle de las pruebas. Escenarios permite introducir valores faltantes en moneda local. Maestra.sqlite reúne las tablas de las seis entregas. El catálogo identifica la fase, la hoja y las filas de origen. Los materiales previos conservan su redacción original. Para los puntos revisados aquí, utilice esta actualización.')
end()
page(2,'República Dominicana  /  Quién paga')
para('Una tómbola determina el resultado y la entidad que vende el boleto establece las condiciones aplicables. Los portales de resultados sirven para identificar planes que deben contrastarse con el contrato de cada operador. No equivalen a una certificación del dividendo.')
head('Retornos brutos bajo dos reglas de pago')
table(['Producto|Solo el mayor|Acumulable|Base documental','Quiniela Nacional y Real|71,84 %|72,00 %|Secundaria','Quiniela La Suerte|71,84 %|72,00 %|Secundaria','Palé La Suerte|41,76 %|42,00 %|Secundaria','Palé Loteka|41,76 %|42,00 %|Operador','Palé La Primera|23,94 %|24,00 %|Operador','Tripleta con tres distintos|29,64 %|30,00 %|Escenario'],[172,101,98,145])
para('Se reutilizó la enumeración de un millón de ternas de la fase 3D. En la quiniela se supone un cobro de 60, 8 y 4 por peso. En tripleta, el extremo acumulable añade 100 por cada pareja incluso cuando se pagan 20.000 por los tres. Otras reglas de liquidación pueden cambiar estas cifras.')
head('LEIDSA  /  Loto Pool')
para('LEIDSA confirma cinco números de 31, tres categorías y precio de RD$20. Una fuente secundaria publica RD$1.000.000, RD$5.000 y RD$50 para cinco, cuatro y tres aciertos. Hay 1, 130 y 3.250 combinaciones favorables respectivas entre 169.911.')
para('Al dividir 1.812.500 entre 169.911 y después entre 20, se obtiene 53,34 % de retorno bruto. Si todos los pagos soportaran el 25 % sobre su importe, el escenario bajaría a 40,00 %. La tabla oficial y el tratamiento de cada categoría deben confirmarse antes de citar un retorno neto.')
head('Evidencia local')
para('Las fichas RDQ, RDP, RDT, PQ, PP, PT y LD proceden de operadores. Las referencias rd13, rd15, rd19, rd20 y rd21 son secundarias. La ficha de tripleta de Loteka conserva indicaciones incompatibles sobre cantidad de números y sorteo de referencia.')
end()
page(3,'España  /  Los 46 millones explicados')
para('Se ordenaron los 156 sorteos de 2025 y se añadió el del 1 de enero de 2026 exclusivamente para leer el siguiente saldo del bote. El acuerdo 15/2012 de SELAE documenta el 55 % para premios y un fondo del 45 % para categorías. La diferencia de diez puntos sirve como referencia para reintegros.')
table(['Partida anual|Euros','A   Fondo del 55 %|807.886.745,60','B   Suma de premios unitarios por ganadores|761.410.860,24','C   Diferencia A menos B|46.475.885,36','D   Bote inicial del 2 de enero de 2025|26.441.751,99','E   Bote inicial del 1 de enero de 2026|70.051.729,87','F   Variación E menos D|43.609.977,88','G   10 % de ventas menos reintegros adjudicados|2.866.271,20','Residuo C menos F menos G|-363,72'],[354,162])
head('Qué mide el residuo')
para('Se interpreta fondo_bote como saldo de entrada. Tras los seis sorteos con acertantes de la categoría especial, el campo del sorteo siguiente fue cero. La hipótesis se comprueba por fecha en la hoja España. Los residuos individuales oscilan entre -53,86 y 60,25 euros.')
para('El signo negativo indica que los dos componentes explicativos superan ligeramente la diferencia inicial. Podría intervenir el redondeo de premios unitarios. Se necesitaría el registro de ajustes para atribuirle el importe. Estas cifras no cuantifican el beneficio del operador.')
head('Impuestos como escenario')
para('Aplicar el gravamen individual del 20 % al exceso sobre 40.000 euros en cada premio por categoría daría 52,88 millones de euros. Una apuesta especial también percibe primera categoría. Se necesita la liquidación conjunta por boleto, además de la titularidad, para obtener el impuesto efectivo.')
end()
page(4,'Colombia y Brasil  /  Qué se reparte')
head('Baloto  /  Acuerdo 2 de 28 de abril de 2025')
para('El artículo 2.3.4 fija COP 6.000 por Baloto y COP 3.000 adicionales por Revancha, IVA incluido. El artículo 2.5.1 establece las ocho categorías excluyentes. El fondo mínimo equivale al 50 % de ingresos brutos del juego. Se consultaron las páginas 5 y 7 a 12 del documento oficial.')
table(['Aciertos principales|Superbalota|Porcentaje de ingresos','5|Sí|36,744 %','5|No|2,395 %','4|Sí|0,480 %','4|No|0,525 %','3|Sí|0,455 %','3|No|1,485 %','2|Sí|1,186 %','0 o 1|Sí|6,730 %'],[170,130,216])
para('La probabilidad combinada de premio, contando el reintegro, es 6,9533 %. La octava categoría devuelve el precio íntegro. La primera cuenta con un mínimo inicial de COP 4.300 millones y una reserva sujeta a condiciones. Los porcentajes de asignación y la probabilidad de ganar se calculan por separado.')
head('Mega-Sena  /  Matriz oficial confirmada')
para('El Ministerio de Hacienda brasileño confirma seis números entre 60 y premios compartidos por cuatro, cinco o seis aciertos. Las probabilidades son una entre 50.063.860 para seis, una entre 154.518,09 para cinco y una entre 2.332,35 para cuatro. El archivo de cálculo contiene las fracciones exactas.')
para('La referencia br11 identifica la modificación 1.656 de 2025 y cambios normativos de 2026. El documento consolidado y la tarifa aplicable a cada fecha siguen pendientes. Se retira la reserva sobre la matriz combinatoria y se mantiene la reserva sobre el retorno monetario.')
end()
page(5,'Fiscalidad  /  Del premio al cobro')
para('Los ejemplos suponen un ganador individual y el régimen local indicado. La cifra recibida al cobrar puede diferir de la obligación final. Cada importe usa moneda local. La hoja Fiscalidad reproduce los supuestos de cada cálculo.')
table(['Caso|Importe|Deducción|Tras deducción','RD · Loto general|1.000.000|250.000|750.000','RD · Banca|200.000|20.000|180.000','RD · Banca|750.000|112.500|637.500','RD · Banca|1.500.000|375.000|1.125.000','EE. UU. · Retención|100.002|24.000|76.002','España · SELAE|100.000|12.000|88.000','México · Federal bajo|100.000|1.000|99.000','México · Federal alto|100.000|21.000|79.000','Colombia · Ganancia gravable|100.000.000|20.000.000|80.000.000','Brasil · Base gravable|100.000|30.000|70.000'],[173,104,104,135])
para('RD. La DGII distingue el 25 % definitivo de lotos y las tasas de bancas del 10 %, 15 % y 25 % según importe. Los ejemplos evitan los límites cuya redacción requiere aclaración. La exención de ITBIS que confirma dg7 es independiente del ISR.')
para('En EE. UU. se supone boleto de dos dólares y retención federal ordinaria del 24 % sobre el premio menos el precio. México aplica las tasas federales alternativas si el gravamen local es como máximo 6 % o supera ese límite. Falta restar la carga local.')
para('El ejemplo colombiano usa el artículo 317 según una fuente secundaria. En Brasil la Ley 4.506, artículo 14, prevé retención del 30 %. La base gravable debe confirmarse y se evita descontar dos veces sobre premios publicados líquidos.')
para('Francia excluye el azar puro del supuesto descrito por BOFiP, apartado 400. Alemania se modela a cero para un premio ocasional por las categorías de la ley de renta. Es una interpretación pendiente. No se consideran donaciones, rentas posteriores ni tributación transfronteriza.')
end()
page(6,'Deportes  /  La prueba con precios')
para('Se cruzaron equipos, marcador y fecha con archivos secundarios de archangel0x01 publicados en Kaggle. Se rechazaron cruces ambiguos. En MLB se exigió además la línea de cierre disponible de ESPN BET. En NBA se usaron medias de mercado, sin hora de ejecución en la muestra reciente.')
table(['Serie|Evaluados|Sin cruce|Referencia','MLB 2025|2.392|38|Cierre publicado','NBA 2025/26|1.221|9|Cuota media','NBA marzo a mayo de 2021|579|Otra muestra|Pinnacle previa'],[177,87,94,158])
para('Los cruces MLB coincidieron en la fecha. En NBA hubo 164 diferencias de un día admitidas por los calendarios. En la réplica de 2021 se tomó el último precio previo con hora anterior al inicio registrado. Elo se inicializó en diciembre de 2020 y se actualizó tras cada fecha.')
head('Retorno neto e intervalo individual del 95 %')
table(['Serie y modelo|Jugadas|Retorno|Intervalo aproximado','MLB · Logística|1.107|-1,12 %|-8,48 % a +6,47 %','MLB · Elo|1.454|-2,12 %|-7,33 % a +3,13 %','NBA reciente · Elo|845|-17,75 %|-27,48 % a -6,92 %','NBA reciente · Bayes|907|-14,44 %|-24,40 % a -3,88 %','NBA 2021 · Elo|444|-7,25 %|-21,76 % a +8,14 %'],[158,79,87,192])
para('Se eligió el lado de mayor valor estimado si superaba el 5 %, con una unidad fija y gasto adicional de 0,01. Se remuestrearon fechas 5.000 veces. Los modelos comparten partidos. No se suman las jugadas como observaciones independientes. El costo es hipotético y los retornos excluyen fiscalidad personal.')
para('En MLB, la pérdida logarítmica del mercado fue 0,67691 frente a 0,67982 de la logística. En NBA reciente fue 0,56986 frente a 0,61035 de Elo. La comparación usa inversos de cuotas normalizados. Las medias no garantizan un precio contratable. Las muestras no justifican extrapolar una ventaja.')
end()
c.save()
