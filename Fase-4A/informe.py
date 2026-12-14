from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-4A.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Auditoría matemática')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 4A                                   SÍNTESIS          •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     AUDITORÍA MATEMÁTICA                                                     0'+str(i)+'    /    03',9,'Helvetica-Bold',teal)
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
  c.setFillColor(HexColor(navy if not i else ['#E2F2EF','#F4A7F9'][i%2]));c.rect(42,y-8,516,25,fill=1,stroke=0);x=50
  for v,w in zip(row.split('|'),widths):
   line(x,y,v,10,'Helvetica-Bold' if not i else 'Helvetica','#FFFFFF' if not i else navy);x+=w
  y-=25
 y-=16
def end():
 print(y);assert y>30;c.showPage()
page(1,'Primera auditoría del laboratorio')
para('El código del azar  ·  Fase 4A  ·  Revisión interna con cálculos nuevos sobre el expediente cerrado. Se corrigió un error de consolidación. Los resultados revisados de Texas se mantienen. Dos resultados deportivos favorables requieren una muestra nueva antes de considerarlos evidencia de ventaja.')
head('La corrección de la base')
para('En las 18 hojas de detalle de 3A, el título se importó como nombre de columna y los encabezados quedaron como primera fila. Se promovieron los encabezados a nombres de columna, se retiraron esas filas y se actualizó el catálogo en una copia. El original conserva su huella.')
table(['Control|Antes|Después','Tablas analíticas|56|56','Filas de las tablas|305.703|305.685','Filas de A_Datos|46.717|46.716'],[257,130,129])
para('Las filas incluyen resultados derivados y pruebas que comparten observaciones. Para contar sorteos se utiliza A_Datos. Los nombres de columna de las tablas A cambiaron. Los programas que usaban las posiciones originales deben dejar de saltarse la primera fila.')
head('Texas  /  Inferencia reproducida')
table(['Juego|Sorteos|Pares consecutivos|Códigos idénticos','Pick 3|26.388|26.384|36','Daily 4|20.328|20.324|1'],[142,102,143,129])
para('Se reconstruyeron las series por horario, se comprobaron las medias y varianzas de los dígitos y se recalcularon las 180 pruebas. La diferencia absoluta máxima de los valores p fue menor que 0,000000000001. El menor valor ajustado por Holm fue 0,143760. Ninguno cruzó el umbral del 5 %.')
para('Conclusión admisible para el libro. Estas pruebas no detectaron una desviación estadísticamente significativa tras la corrección. La potencia depende de la magnitud y del tipo de efecto. No se ha demostrado aleatoriedad perfecta.')
end()
page(2,'Loterías  /  Qué se pudo reproducir')
head('Combinaciones y conciliación')
para('Se recuperaron los 13 denominadores de premio máximo mediante la distribución hipergeométrica y los factores de bolas adicionales. La coincidencia es matemática y depende de las matrices declaradas. Los dividendos dominicanos sin respaldo contractual mantienen la clasificación de escenarios.')
para('En Baloto, las ocho asignaciones suman 50 % y la probabilidad combinada de premio es 6,9533 %. En La Primitiva se comprobó la continuidad de los saldos de 156 fechas y el residuo anual de -363,72 euros. La causa del residuo sigue indeterminada. El ejercicio no verifica impuestos personales.')
head('Cash WinFall  /  Otra forma de simular el reparto')
para('Para cada volumen se simularon 50.000 sorteos con selecciones uniformes e independientes. Primero se generaron los ganadores totales por categoría. Luego se extrajo sin reposición el grupo de 200.000 boletos. Así se comprueba la implementación previa, que simulaba por separado al grupo y a los demás.')
table(['Boletos totales|Media teórica USD|Réplica USD|Riesgo de pérdida','1.200.000|2,4315|2,4235|13,84 %','1.400.000|2,1406|2,1258|36,52 %','1.600.000|1,9225|1,9220|68,66 %','1.800.000|1,7528|1,7484|88,88 %','2.200.000|1,5060|1,5096|97,47 %'],[130,134,115,137])
para('Las medias expresan cobro por boleto de 2 USD. El riesgo mide la probabilidad de que el grupo cobre menos de 400.000 USD. Se mantiene fijo el fondo supuesto de 2.443.383 USD y se excluyen jugadas gratuitas, gastos e impuestos.')
para('La mayor separación entre media simulada y teórica fue de 2,17 errores estándar en el escenario de 1,4 millones. Se conservó el cambio de signo del saldo esperado entre 1,4 y 1,6 millones. El modelo describe un mecanismo histórico bajo supuestos explícitos. El beneficio real de los participantes sigue sin verificarse.')
end()
page(3,'Deportes  /  El efecto de cambiar el filtro')
para('Se recalcularon las pérdidas logarítmicas y los aciertos desde las probabilidades archivadas. En fútbol se recuperaron también las cuotas previas y los marcadores de los CSV. Las 17 combinaciones de serie y modelo reprodujeron sus recuentos y retornos con el filtro original.')
head('Cuántas combinaciones acabaron en positivo')
table(['Umbral de valor estimado|Sin gasto|Costo 1 %|Costo 3 %','0 %|1 de 17|0 de 17|0 de 17','5 % · original|1 de 17|0 de 17|0 de 17','10 %|2 de 17|0 de 17|0 de 17','15 %|2 de 17|2 de 17|1 de 17'],[215,95,104,102])
para('Cada partido aporta como máximo una selección por modelo. Se usa una unidad fija si la probabilidad estimada multiplicada por la cuota, menos uno, supera el umbral. El gasto se resta por unidad. Con el filtro original y costo del 1 %, 11 de 17 resultados cambiaron de signo entre las dos mitades de fechas.')
head('Dos resultados que merecen réplica')
table(['MLB 2025 al 15 %|Selecciones|ROI al 1 %|Intervalo individual del 95 %','Elo|673|+6,08 %|-1,72 % a +13,95 %','Bayes|668|+1,25 %|-8,02 % a +10,43 %'],[127,94,96,199])
para('Los intervalos provienen de 5.000 remuestreos por fecha y combinación. Ambos incluyen cero. El análisis exploró 68 variantes que comparten partidos, sin corrección por selección posterior. Las cuotas medias de NBA siguen siendo referencias. Los intervalos suponen fechas intercambiables.')
head('Siguiente control de la fase 4')
para('Reservar datos nuevos y fijar por adelantado modelo, regla, costos y métrica principal. Evaluar una sola vez sobre esa muestra, controlar comparaciones múltiples y documentar precios disponibles antes del inicio. Reentrenar desde datos originales y revisar posibles filtraciones temporales sigue pendiente.')
para('Alcance. Esta revisión interna comprueba cálculos seleccionados. La validación externa y la revisión completa de la cadena de entrenamiento quedan fuera de esta entrega.')
end()
c.save()
