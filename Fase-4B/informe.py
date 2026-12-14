from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-4B.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Validación temporal')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 4B                                   SÍNTESIS          •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     VALIDACIÓN TEMPORAL                                                     0'+str(i)+'    /    03',9,'Helvetica-Bold',teal)
 y=663
def para(s):
 global y
 for l in simpleSplit(s,'Helvetica',11.4,510):line(42,y,l,11.4);y-=15
 y-=8
def head(s):
 global y
 line(42,y,s,15,'Helvetica-Bold',teal);y-=25
def table(rows,widths):
 global y
 for i,row in enumerate(rows):
  c.setFillColor(HexColor(navy if not i else ['#E2F2EF','#F4B7F9'][i%2]));c.rect(42,y-8,516,25,fill=1,stroke=0);x=50
  for v,w in zip(row.split('|'),widths):
   line(x,y,v,10,'Helvetica-Bold' if not i else 'Helvetica','#FFFFFF' if not i else navy);x+=w
  y-=25
 y-=16
def end():
 print(y);assert y>30;c.showPage()
page(1,'MLB  /  ¿Se repitió la ventaja de 2025?')
para('Los dos retornos favorables de 2025 desaparecieron en la réplica exploratoria de 2026. El archivo de precios cambió de operador. Por ello, la prueba principal con ESPN BET quedó sin estimación. El cambio impide atribuir la diferencia exclusivamente a la temporada o al modelo.')
head('Comparación de retornos netos históricos')
table(['Muestra y fuente|Elo|Bayes|Uso','2025 · ESPN BET|+6,08 %|+1,25 %|Hallazgo original','2026 · ESPN BET|Sin datos|Sin datos|Prueba prevista','2026 · DraftKings|-8,20 %|-2,01 %|Exploración aparte','2023 · Etiqueta ESPN BET|-6,24 %|-0,98 %|Control retrospectivo'],[179,86,86,165])
para('La comparación mantiene un umbral de valor esperado superior al 15 %, una unidad fija y un costo supuesto de 0,01 por selección. Los porcentajes de 2025 proceden del análisis exploratorio 4A. Esos mismos partidos no cuentan como prueba en 2026.')
head('Incertidumbre en las nuevas muestras')
table(['Serie|Selecciones|Saldo en unidades|IC individual del 95 %','2026 · Elo|593|-48,626|-17,99 % a +0,87 %','2026 · Bayes|441|-8,852|-17,14 % a +11,71 %','2023 · Elo|315|-19,662|-14,87 % a +3,17 %','2023 · Bayes|233|-2,274|-19,93 % a +18,25 %'],[111,92,123,190])
para('Los cuatro intervalos contienen el cero. Ninguna comparación aporta evidencia de retorno positivo con el ajuste de Holm. Este resultado tampoco permite afirmar que las estrategias pierdan siempre. Ambas usan partidos comunes y sus saldos no deben sumarse como si fueran pruebas independientes.')
head('Conclusión para el manuscrito')
para('En 2025 encontramos dos resultados positivos al probar distintos filtros. Al repetir la regla con otras muestras, ninguno conservó un rendimiento neto positivo. La evidencia disponible no respalda presentar esos resultados como una fuente estable de ingresos.')
end()
page(2,'Qué partidos entraron en la prueba')
para('El laboratorio reconstruyó los indicadores de equipo en orden cronológico. Cada temporada de prueba tiene una temporada anterior de ajuste. Las probabilidades se calculan antes de incorporar los marcadores de la fecha en curso.')
table(['Prueba|Ajuste|Evaluados|Con cuota|Sin cuota*','MLB 2026|2025|2.429|2.427|2','MLB 2023|2022|2.430|1.321|1.109','NBA 2023/24|2022/23|1.230|1.220|10','Premier 2025/26|2024/25|380|380|0','LaLiga 2025/26|2024/25|380|380|0','Total| |6.849|5.728|1.121'],[128,84,86,84,134])
para('* Casos sin cuota comparable. El rendimiento financiero se estimó únicamente para MLB. En los demás deportes se estudió la precisión. Todos los partidos entran en la evaluación predictiva de los modelos propios.')
head('Una doble jornada que no se puede asignar')
para('El 23 de septiembre de 2026, el archivo de precios registra dos juegos Baltimore contra Toronto con el mismo marcador de 4 a 2 y cuotas distintas. El cruce por fecha, equipos y resultado sería ambiguo. Se retiraron ambos de la prueba económica.')
head('El límite de 2023')
para('Las cuotas disponibles cubren un 54,36 % de los partidos de MLB 2023. El archivo usa una misma etiqueta de operador que no permite acreditar la identidad comercial en cada fecha. Las cuotas ausentes podrían concentrarse en partidos diferentes de los observados. El signo del retorno no puede extrapolarse al año entero.')
head('Fechas y fuentes')
para('Se combinaron calendarios de MLB, Fixture Download para NBA y Football-Data para fútbol con extractos históricos de archangel0x01 en Kaggle. El cruce de MLB requiere coincidencia de fecha, equipos y marcador. En NBA se acepta un día de diferencia por horarios. Se excluye la final de Copa NBA de 2023.')
para('El cálculo trata las reanudaciones registradas como resultados diferidos. El marcador y la variación Elo solo entran en el historial después de esa fecha. Sin horas completas de cotización no se puede certificar el precio que un usuario habría obtenido.')
end()
page(3,'Pronosticar y medir la incertidumbre')
para('La pérdida logarítmica penaliza especialmente los errores cometidos con alta confianza. En las cinco muestras, la referencia de mercado obtuvo una pérdida menor que el mejor modelo propio sobre los mismos partidos con cuotas.')
table(['Prueba|Modelo con menor pérdida|Modelo|Mercado','MLB 2026|Logística|0,68468|0,67907','MLB 2023|Logística|0,67986|0,67487','NBA 2023/24|Elo|0,61149|0,58083','Premier 2025/26|Dixon-Coles|1,03250|1,01855','LaLiga 2025/26|Poisson bivariada|0,98310|0,96366'],[130,190,95,101])
para('Se normalizaron los inversos de las cuotas. En NBA se usaron medias y en fútbol precios previos de Bet365. La tabla es descriptiva. Los modelos destacados fueron elegidos después de comparar los resultados. No se ha probado la significación de cada diferencia.')
head('Cómo se fijaron las reglas')
para('El plan interno se guardó antes de calcular rendimientos. Tras identificar el proveedor disponible se escribió una adenda separada para 2026. Se conservaron los parámetros de la fase 3, incluidos Elo con factor 20 y ventaja local de 35 en MLB, y Bayes con cinco bandas de Elo y un recuento inicial por resultado.')
para('Las dos hipótesis se evaluaron por separado en cada muestra disponible. Se reagruparon fechas por semana, de lunes a domingo. Con 27 semanas por muestra se realizaron 20.000 réplicas por modelo, conservando las semanas sin apuestas. Cada retorno divide el saldo simulado por las unidades seleccionadas.')
para('Los intervalos son percentiles individuales. La prueba unilateral centró las réplicas restando el retorno observado. Se ajustaron los dos valores p de cada muestra con Holm al 5 %. El método supone semanas intercambiables y puede omitir dependencia de mayor duración.')
head('Alcance del resultado')
para('Se trata de pruebas históricas fuera de muestra, sin registro prospectivo externo. Para probar la persistencia en el mismo operador se necesitaría una serie independiente con identidad y momento de cotización verificables. La fase 4C debe revisar el sobreajuste y los sesgos de cobertura.')
end()
c.save()
