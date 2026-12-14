from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-4C.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Sobreajuste y sesgos')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 4C                                   SÍNTESIS          •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     SOBREAJUSTE Y SESGOS                                                     0'+str(i)+'    /    03',9,'Helvetica-Bold',teal)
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
  c.setFillColor(HexColor(navy if not i else ['#E2F2EF','#F4C7F9'][i%2]));c.rect(42,y-8,516,25,fill=1,stroke=0);x=50
  for v,w in zip(row.split('|'),widths):
   line(x,y,v,10,'Helvetica-Bold' if not i else 'Helvetica','#FFFFFF' if not i else navy);x+=w
  y-=25
 y-=16
def end():
 print(y);assert y>30;c.showPage()
page(1,'Qué cambia al elegir el mejor resultado')
para('La señal de Elo en MLB 2025 pierde fuerza al tener en cuenta las 68 variantes que dieron origen al hallazgo. La señal de Bayes cambia de signo al ampliar la cobertura. Ninguna de las dos justifica afirmar que se encontró una ventaja económica estable.')
head('El efecto de comparar 68 variantes')
para('Se reconstruyeron los retornos originales de la fase 4A con 17 parejas de modelo y serie, cuatro umbrales y un costo del 1 %. Los 68 recuentos y retornos coincidieron. Conservar esa muestra permite evaluar la búsqueda tal como se realizó, antes de corregir la cobertura.')
table(['MLB 2025 · filtro 15 %|ROI inicial|p aislado|p Holm|p del máximo','Elo|+6,08 %|0,0471|1,0000|0,5940','Bayes|+1,25 %|0,3878|1,0000|0,9986'],[157,85,82,74,118])
para('El valor p aislado es unilateral y usa una aproximación normal con errores agrupados por semana. La fase 4A había presentado intervalos bilaterales por fecha. Las dos medidas responden a preguntas distintas.')
head('Qué significa 0,594')
para('En el modelo de referencia, con retorno medio nulo en todas las variantes, alrededor del 59,4 % de las réplicas produjo al menos un resultado estandarizado tan alto como el observado para Elo. Esta cifra no mide la probabilidad de que Elo sea rentable.')
para('Se centró el saldo de cada semana restando el retorno observado por el número de selecciones. Se dividió por el total de selecciones y se estimó el error estándar mediante la raíz de la suma de cuadrados. Cada réplica aplicó el mismo multiplicador normal a las variantes de una misma semana. Así se conserva el solapamiento entre ellas.')
para('Con 30.000 réplicas por diseño, el máximo estandarizado observado fue 1,67 frente a un umbral del 95 % de 2,90. Al agrupar dos semanas, el p ajustado por máximo subió a 0,6913. La aproximación presupone independencia entre bloques. No cubre búsquedas externas a estas 68 variantes.')
end()
page(2,'Los 38 partidos que cambiaron el saldo')
para('En el cruce original de MLB 2025 se aceptaba una diferencia de un día. Hubo 19 parejas de partidos en los que los mismos equipos, con la misma localía, repitieron el marcador en días consecutivos. La regla descartó ambos encuentros de cada pareja por ambigüedad.')
para('Al exigir la fecha exacta se obtuvieron 2.430 vínculos únicos. Las cuotas de los 2.392 partidos anteriores se conservaron. Se reprodujeron primero las predicciones originales y luego se retrasó la incorporación de resultados suspendidos hasta después de su reanudación.')
head('Balance de la reconstrucción de 2025')
table(['Modelo y muestra|Selecciones|Saldo en unidades|ROI','Elo · original|673|+40,939|+6,08 %','Elo · fechas corregidas|673|+40,939|+6,08 %','Elo · 38 añadidos|7|-5,118|-73,11 %','Elo · serie completa|680|+35,821|+5,27 %','Bayes · original|668|+8,349|+1,25 %','Bayes · fechas corregidas|652|+7,759|+1,19 %','Bayes · 38 añadidos|8|-8,080|-101,00 %','Bayes · serie completa|660|-0,321|-0,05 %'],[182,105,129,100])
para('Para obtener la serie completa se suman los saldos de fechas corregidas y partidos añadidos. Los ocho casos seleccionados por Bayes entre los añadidos perdieron una unidad más 0,01 de costo cada uno. Esta pequeña submuestra explica el cambio de signo. No basta para inferir un patrón futuro.')
head('Cobertura y sesgo de supervivencia')
para('Se conservaron todos los partidos finalizados para producir predicciones, incluso sin precio. El retorno solo se calcula donde existe un cruce válido. En 2024 los locales ganaron el 52,41 % de los juegos con cuota y el 29,63 % de los 27 excluidos. La diferencia alerta sobre selección, pero el grupo ausente es pequeño.')
para('Los archivos solo documentan los operadores y precios disponibles. No permiten medir el efecto de casas desaparecidas ni garantizar qué cuota podía contratar cada persona.')
end()
page(3,'Validación progresiva y estabilidad')
para('Cada año se reinició el modelo con la temporada anterior y se actualizaron los equipos tras cada fecha disponible. Las reglas centrales conservan factor Elo 20, una pseudocuenta por clase para Bayes, umbral superior al 15 % y costo de 0,01 por unidad.')
table(['Temporada MLB|Con cuota / total|Elo|Bayes','2023|1.321 / 2.430|-6,24 %|-0,98 %','2024|2.402 / 2.429|-10,93 %|-5,32 %','2025|2.430 / 2.430|+5,27 %|-0,05 %','2026|2.427 / 2.429|-8,20 %|-2,01 %'],[155,150,100,111])
para('El proveedor etiqueta 2023 a 2025 como ESPN BET y 2026 como DraftKings. Se trata de cuatro ventanas históricas, con solapamiento entre entrenamiento y prueba de años sucesivos. La cobertura de 2023 es parcial. El cambio de proveedor impide atribuir diferencias exclusivamente al modelo.')
head('Sensibilidad a los parámetros')
para('En 2025, cambiar el factor de actualización Elo de 10 a 20 y después a 30 produjo retornos de +6,01 %, +5,27 % y -0,64 %. Los tres factores dieron pérdidas en las otras temporadas. Ninguna de las 12 combinaciones de año y pseudocuenta de Bayes terminó en positivo.')
head('Control de filtración temporal')
para('En cada temporada se eligieron tres fechas de corte. Se invirtieron los marcadores desde cada corte hasta el final. En los 12 ensayos la diferencia de puntuación Elo y la probabilidad del local permanecieron idénticas hasta el propio día de corte. Hubo cambios posteriores en todos los ensayos.')
para('El control cubre la actualización de estos indicadores de MLB. No certifica la hora de publicación de cada precio, la disponibilidad intradía ni otros deportes. El análisis es retrospectivo y utiliza datos que ya habían sido explorados.')
head('Decisión editorial')
para('Conservar ambos hallazgos como ejemplos de selección y sensibilidad. Retirar cualquier afirmación de ventaja sostenida. La fase 4D podrá estudiar exposición financiera y pérdidas sin presuponer rentabilidad.')
end()
c.save()
