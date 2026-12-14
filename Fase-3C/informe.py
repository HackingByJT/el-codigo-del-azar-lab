from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-3C.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Economía del sorteo')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 3C                                   TEXAS Y MASS.     •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     ECONOMÍA DEL SORTEO                                                     0'+str(i)+'    /    04',9,'Helvetica-Bold',teal)
 y=663
def para(s):
 global y
 for l in simpleSplit(s,'Helvetica',12,510):line(42,y,l,12);y-=16
 y-=14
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
 y-=22
def end():
 print(y);assert y>30;c.showPage()
page(1,'¿Cuándo cambia el valor de un boleto?')
para('Un sorteo puede seguir siendo aleatorio aunque cambie lo que vale jugar. En Texas, las dos apuestas exactas estudiadas devuelven en promedio la mitad de lo gastado. En el antiguo Cash WinFall de Massachusetts, la redistribución del fondo podía cambiar el signo del resultado esperado.')
head('Texas  /  Apuesta de un dólar en orden exacto')
table(['Modalidad|Probabilidad|Cobro bruto|RTP|Saldo esperado','Pick 3 Exact|1 en 1.000|500 USD|50 %|-0,50 USD','Daily 4 Straight|1 en 10.000|5.000 USD|50 %|-0,50 USD'],[125,110,105,65,110])
para('El retorno al jugador (RTP) divide el cobro medio entre el precio. El margen matemático es uno menos ese retorno. El valor esperado neto (VE) suma los cobros ponderados por sus probabilidades y resta el precio y los gastos. El margen del 50 % es anterior a los gastos del operador.')
head('El límite de cubrir todas las combinaciones')
para('Si se pudiera adquirir una unidad de cada código para un sorteo, Pick 3 costaría 1.000 USD y pagaría 500. Daily 4 costaría 10.000 USD y pagaría 5.000. Cada cobertura produciría una pérdida segura bajo esos pagos. El cálculo excluye FIREBALL, modalidades desordenadas y restricciones de venta.')
head('Riesgo de agotar un presupuesto')
para('Con 100 USD iniciales y una apuesta exacta de 1 USD por sorteo independiente, el saldo llega a cero al cabo de 100 apuestas si se pierden todas. Basta un premio para evitarlo en ese horizonte. La probabilidad es (1 menos la probabilidad de acierto) elevada a 100.')
table(['Juego|Ruina en 100 jugadas|Pérdida media en 100 jugadas','Pick 3|90,48 %|50 USD','Daily 4|99,00 %|50 USD'],[115,175,225])
para('Una misma pérdida media puede corresponder a riesgos muy distintos. Este cálculo se limita a las 100 jugadas y presupone cobro íntegro, sin otros gastos.')
end()
page(2,'Cash WinFall y el reparto del fondo')
para('Massachusetts vendía por 2 USD una selección de seis números entre 46. Cuando el fondo alcanzaba el umbral de 2 millones y nadie acertaba los seis, el dinero pasaba a las categorías inferiores. El 8 de febrero de 2010 ocurrió ese reparto. Los pagos siguientes son históricos.')
table(['Aciertos|Casos favorables|Premio habitual|Ese día|Boletos ganadores','5|240|4.000 USD|22.096 USD|35','4|11.700|150 USD|807,52 USD|1.761','3|197.600|5 USD|26,85 USD|29.832'],[75,109,108,99,125])
para('Hay 9.366.819 combinaciones. Para obtener exactamente k aciertos se eligen k de los seis números ganadores y los restantes entre los otros 40. Con dos aciertos se recibía otra jugada. Su posible valor futuro queda fuera de todos los saldos en efectivo.')
head('Auditoría del ejemplo de 200.000 boletos')
para('El informe del Inspector General de Massachusetts, del 27 de julio de 2012, presenta un ejemplo ilustrativo con recuentos redondeados. Su cuadro suma 425.640 USD. En el texto aparece un beneficio del 12,8 %. Al dividir la diferencia de 25.640 USD entre 400.000 USD, el resultado es 6,41 %.')
table(['Cálculo para ese desembolso|Cobro en USD|Saldo en USD|Retorno neto','Cuadro oficial|425.640,00|25.640,00|6,41 %','Probabilidades sin redondear*|428.247,50|28.247,50|7,06 %'],[190,110,110,106])
para('* Se aplican los pagos publicados de tres a cinco aciertos a las probabilidades combinatorias sin condicionar. Si se excluye el seis, la media sube unos cinco centavos para el lote entero. El Excel presenta ambas versiones.')
head('Lo que el ejemplo deja abierto')
para('Los pagos se conocieron después del sorteo. Añadir participantes habría cambiado los importes por ganador. La media tampoco determina la probabilidad de superarla. Para estudiar esas dos cuestiones hay que modelar el reparto entre todos los boletos.')
end()
page(3,'Cuánto pesa cada participante adicional')
para('Experimento inspirado en 2010. Se mantiene fijo un fondo de 2.443.383 USD, suma de las tres partidas aproximadas del informe. Se varían las ventas totales, incluido un grupo de 200.000 boletos. Estos volúmenes son supuestos y el fondo real podía variar con las ventas.')
head('Resultado del grupo antes de gastos e impuestos')
table(['Boletos totales|RTP teórico|VE por boleto|Riesgo de pérdida|Mediana del saldo','1.200.000|121,57 %|+0,431 USD|13,91 %|+77.776 USD','1.400.000|107,03 %|+0,141 USD|36,79 %|+18.877 USD','1.600.000|96,12 %|-0,078 USD|68,97 %|-25.193 USD','1.800.000|87,64 %|-0,247 USD|88,88 %|-59.356 USD','2.200.000|75,30 %|-0,494 USD|97,52 %|-109.864 USD'],[99,83,100,113,121])
para('Si hay seis aciertos, los ganadores de esa categoría comparten el fondo. En caso contrario, las partidas de 652.000, 1.158.000 y 633.383 USD se reparten entre los boletos con tres, cuatro y cinco aciertos, respectivamente. Los premios base de esas categorías se pagan en ambos casos.')
head('Punto de equilibrio del modelo')
para('El cobro medio de las tres categorías base es 0,395332 USD. Al sumar el fondo dividido por el número total de boletos y restar 2 USD, el saldo cambia de signo cerca de 1.522.672 boletos. Esta aproximación supone que todas las partidas se distribuyen. El código descuenta las que quedan sin ganadores.')
head('Una media positiva puede ocultar pérdidas grandes')
para('Con 1,4 millones de boletos, el beneficio teórico del grupo ronda los 28.121 USD. Aun así, en el 11,93 % de las simulaciones pierde al menos 200.000 USD. Si otro participante acierta los seis y el grupo falla, el grupo conserva únicamente los premios menores ordinarios.')
para('El modelo supone selecciones uniformes e independientes con posibles duplicados. Una concentración de apuestas en determinados números modificaría el reparto. El punto de equilibrio pertenece a este experimento histórico.')
end()
page(4,'Gastos, incertidumbre y trazabilidad')
para('Con 1,4 millones de boletos totales y un desembolso inicial del grupo de 400.000 USD, se ensayaron cuatro tratamientos de costos. La tasa se aplica solo a la ganancia positiva después del gasto adicional. No se acredita una devolución por pérdidas.')
table(['Extra por boleto|Tasa hipotética|Saldo medio simulado|Riesgo de pérdida','0,00 USD|0 %|+26.306 USD|36,79 %','0,05 USD|0 %|+16.306 USD|43,58 %','0,05 USD|25 %|+13 USD|43,58 %','0,15 USD|35 %|-23.059 USD|57,95 %'],[110,109,158,139])
para('En la tercera fila el error estándar del saldo medio es de unos 780 USD. Los 13 USD estimados son demasiado pequeños para establecer el signo del resultado. Las tasas son ilustrativas y no representan legislación fiscal ni retenciones reales.')
head('Cómo se comprobó el cálculo')
para('Se generaron 100.000 sorteos por escenario de ventas, 500.000 en total, con semilla 31213. En cada uno se simularon por separado los recuentos multinomiales del grupo y del resto. Los escenarios fiscales reutilizan esos mismos resultados. El error estándar máximo de cada proporción de pérdida es 0,16 puntos porcentuales.')
para('Por simetría, cada boleto recibe en promedio la misma parte del fondo pagado. Una partida de categoría k queda sin repartir cuando ningún boleto acierta seis ni k. Su probabilidad es (1 menos p de seis menos p de k) elevado al total de boletos. Las cinco medias simuladas difieren de las teóricas en menos de dos errores estándar.')
head('Fuentes y límites para la publicación')
para('Texas Lottery, figuras 16 TAC §401.307(g)(4) y §401.316(g)(4), columnas de precio y premio base. Massachusetts Office of the Inspector General, revisión de Cash WinFall, 27 de julio de 2012, páginas 3 a 5 del PDF. El paquete conserva los documentos y sus enlaces.')
para('Clasificación final. Las apuestas exactas estudiadas tienen margen negativo para el jugador. Cash WinFall documenta un mecanismo histórico de redistribución. No se ha verificado una oportunidad vigente. Faltan ventas definitivas, condiciones fiscales individuales y datos operativos para reconstruir el beneficio real de un grupo.')
end()
c.save()
