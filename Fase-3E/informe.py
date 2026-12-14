from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-3E.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Modelos deportivos')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 3E                                   DEPORTES          •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     MODELOS DEPORTIVOS                                                     0'+str(i)+'    /    04',9,'Helvetica-Bold',teal)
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
page(1,'¿Cuánto vale acertar al ganador?')
para('En 4.419 partidos de prueba, los modelos mejoraron la referencia histórica en baloncesto y béisbol. En las dos ligas de fútbol, las cuotas previas ajustadas de Bet365 ofrecieron probabilidades más precisas que los modelos propios. Solo el fútbol contaba con cuotas para medir rentabilidad.')
head('Separación temporal por competición')
table(['Liga|Temporada de ajuste|Temporada de prueba|Evaluados','Premier League|2023/24|2024/25|379','LaLiga|2023/24|2024/25|380','MLB|2024|2025|2.430','NBA|2024/25|2025/26|1.230'],[126,154,148,88])
para('Se usaron 4.419 partidos anteriores para ajustar los modelos. Se excluyó un partido inglés de la prueba por cuotas incompletas. Su resultado sí entra en la historia posterior. Los indicadores de equipo se actualizan después de cada fecha, sin utilizar marcadores de la propia fecha.')
head('El mejor porcentaje y la mejor probabilidad')
para('En la NBA, Bayes acertó el 67,80 % y Elo el 67,64 %. Solo los separan dos ganadores. Elo consiguió la menor pérdida logarítmica. Esta medida penaliza especialmente los fallos en los que un pronóstico expresaba mucha seguridad.')
table(['Modelo|Acierto MLB|Pérdida MLB|Acierto NBA|Pérdida NBA','Frecuencia histórica|54,28 %|0,6904|55,45 %|0,6874','Elo|56,17 %|0,6881|67,64 %|0,6106','Logística|57,37 %|0,6792|66,02 %|0,6282','Bayes|55,14 %|0,6852|67,80 %|0,6196'],[145,93,95,91,92])
para('En MLB, la regresión logística redujo la pérdida frente a la base en 0,0112, con intervalo individual del 95 % de 0,0064 a 0,0159 para la mejora. En NBA la mejora de Elo fue 0,0769, con intervalo de 0,0532 a 0,1003. Sin cuotas de estos partidos queda pendiente la comparación con el mercado.')
end()
page(2,'Fútbol  /  La prueba de las cuotas')
para('En cada partido se pronostican victoria local, empate y victoria visitante. La referencia principal se construye tomando los inversos de las cuotas previas de Bet365 y dividiendo cada uno entre la suma de los tres. La cuota justa según un modelo es el inverso de su probabilidad.')
head('Pérdida logarítmica media  /  Menor es mejor')
table(['Modelo o referencia|Premier League|LaLiga','Frecuencias de la temporada anterior|1,0842|1,0722','Elo con empate constante|1,0136|1,0049','Bayes por bandas de Elo|1,0302|0,9915','Regresión logística|1,0076|0,9871','Poisson independiente|0,9984|0,9852','Poisson bivariada|0,9970|0,9841','Ajuste Dixon-Coles|0,9938|0,9844','Bet365 previa|0,9704|0,9534','Betfair previa|0,9688|0,9512','Bet365 cierre|0,9674|0,9470','Betfair cierre|0,9666|0,9457'],[258,136,122])
para('En Inglaterra, Dixon-Coles quedó a 0,0234 de Bet365 previa. En España, la bivariada quedó a 0,0307. Los intervalos individuales del 95 % para estas diferencias fueron de 0,0064 a 0,0396 y de 0,0131 a 0,0482. Las comparaciones son exploratorias. Se eligieron los mejores modelos después de observar la prueba.')
head('La suma de probabilidades implícitas')
para('El exceso medio sobre el 100 % fue de 5,53 % y 5,65 % en Bet365 previa, y de 5,06 % y 4,79 % en Betfair previa, para Inglaterra y España respectivamente. Este exceso mide la estructura de precios. La ganancia real del operador también depende de los importes apostados y de los resultados.')
para('Las cuotas de cierre se reservan para comparar. Las instantáneas previas carecen de hora exacta de ejecución. Los resultados reflejan una reconstrucción histórica.')
end()
page(3,'Qué ocurrió con el capital simulado')
para('El ensayo usa cuotas previas de Bet365. Por partido se seleccionó el resultado con mayor valor estimado, calculado como probabilidad por cuota menos uno. Se exigió superar el 5 %. Se descontó un costo hipotético adicional de 0,01 por unidad, sin volver a descontar el margen incluido en el precio.')
head('Retorno neto con una unidad por selección')
table(['Modelo|Jugadas inglesas|ROI inglés|Jugadas españolas|ROI español','Logística|246|-14,06 %|273|-11,27 %','Poisson|273|-11,72 %|285|-8,73 %','Bivariada|259|-11,60 %|256|-13,39 %','Dixon-Coles|240|-11,76 %|254|-15,63 %'],[102,112,86,123,93])
para('Las ocho combinaciones también perdieron antes del costo adicional. El filtro de valor depende de que las probabilidades estén bien estimadas. ')
head('Riesgo con capital inicial de 100 unidades')
table(['Logística|Premier League|LaLiga','Saldo final con Kelly fraccionado|65,60|71,98','Caída máxima desde un pico diario|39,56 %|28,02 %','Riesgo simulado de tocar 50 o menos*|29,58 %|25,15 %','Riesgo simulado de tocar cero o menos*|0,175 %|0,100 %'],[252,135,129])
para('Kelly se simuló con un cuarto de la fracción teórica y un máximo del 1 % por partido sobre el saldo al inicio de la fecha. El tamaño se calculó antes del costo adicional. La caída máxima mide el descenso desde el mayor saldo anterior.')
para('* Las dos últimas filas usan apuestas fijas de una unidad. Se remuestrearon fechas completas de la temporada de prueba 20.000 veces por liga. Se miden barreras al cierre de cada fecha. Se suponen fechas intercambiables. Las cifras no estiman el riesgo de por vida.')
para('Arbitraje. Al combinar los mejores precios previos de ambas casas, en ninguno de los 759 partidos la suma de inversos fue inferior a uno. No se estudiaron otros operadores ni precios en directo.')
end()
page(4,'Cómo reproducir el experimento')
head('Estimación antes del partido')
para('Todos los equipos empiezan con el mismo Elo. El factor de actualización es 20, con ventaja local de 55 puntos en fútbol y 35 en los otros deportes. En fútbol se reserva la proporción histórica de empates. La regresión logística usa diferencia Elo dividida por 200 y diferencia de márgenes medios con diez partidos iniciales ficticios de margen cero.')
para('El modelo bayesiano agrupa la diferencia Elo en cinco bandas con cortes en -100, -30, 30 y 100. A cada recuento de resultados del entrenamiento se añade uno y luego se normaliza. Es la media posterior con una distribución inicial Dirichlet uniforme.')
head('Modelos de goles')
para('La tasa local parte de 1,5 goles y la visitante de 1,2. Cada tasa se multiplica por el ataque propio y la defensa rival relativos a 1,3 goles por encuentro. Cada media incorpora diez partidos ficticios a esa tasa. Se acumula la historia de las dos temporadas hasta la fecha anterior.')
para('La bivariada usa un componente Poisson compartido de media 0,1. Al calcular la diferencia de goles, ese componente se cancela. Dixon-Coles corrige las cuatro celdas de cero y un gol con parámetro fijo de -0,1. Son versiones simplificadas sin ajuste de parámetros por máxima verosimilitud.')
head('Medición y límites')
para('Se promedia el negativo del logaritmo natural de la probabilidad del resultado real. Brier suma los errores cuadrados de todas las clases por partido y luego promedia. Los intervalos remuestrean fechas 5.000 veces por liga. No se corrigen comparaciones múltiples ni la dependencia entre fechas.')
para('Football-Data aporta las cuotas y marcadores de fútbol. MLB procede de la fase 2, con el nombre Athletics unificado. Fixture Download aporta la NBA en UTC, excluyendo las finales de Copa. Se utilizan fechas registradas, sin reconstruir posibles partidos suspendidos. No se modelan lesiones, alineaciones ni lanzadores.')
para('La evidencia se limita a una temporada de prueba por liga. Una evaluación confirmatoria requiere congelar los parámetros antes de otra temporada y registrar precios con hora verificable.')
end()
c.save()
