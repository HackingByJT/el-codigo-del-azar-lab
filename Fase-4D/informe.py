from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-4D.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Robustez financiera')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 4D                                   SÍNTESIS          •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     ROBUSTEZ FINANCIERA                                                     0'+str(i)+'    /    04',9,'Helvetica-Bold',teal)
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
  c.setFillColor(HexColor(navy if not i else ['#E2F2EF','#F4D7F9'][i%2]));c.rect(42,y-8,516,25,fill=1,stroke=0);x=50
  for v,w in zip(row.split('|'),widths):
   line(x,y,v,10,'Helvetica-Bold' if not i else 'Helvetica','#FFFFFF' if not i else navy);x+=w
  y-=25
 y-=16
def end():
 print(y);assert y>30;c.showPage()
import pandas as pd
d=pd.read_excel('Laboratorio-4D.xlsx',sheet_name='Jornadas')
page(1,'¿Cuánto capital habría resistido?')
para('Con 100 unidades iniciales, la serie de NBA llegó a 0,18 unidades tras 665 selecciones. Ya no alcanzaba para la jornada siguiente. El retorno histórico de las 845 selecciones supone financiación adicional. Esta prueba detiene las apuestas fijas cuando falta efectivo.')
head('Capital final por cada 100 unidades iniciales')
table(['Serie y modelo|Fija|Kelly 1/4|Caída fija|Racha*','MLB 2023 · Elo|80,34|80,66|22,37 %|6','MLB 2024 · Elo|35,28|50,65|69,47 %|10','MLB 2025 · Elo|135,82|137,92|15,67 %|6','MLB 2026 · Elo|51,37|59,60|50,98 %|11','MLB 2023 · Bayes|97,73|95,91|14,89 %|9','MLB 2024 · Bayes|69,88|70,87|47,94 %|8','MLB 2025 · Bayes|99,68|94,91|25,65 %|12','MLB 2026 · Bayes|91,15|88,46|27,79 %|10','NBA 2025/26 · Elo|0,18|21,42|99,83 %|14','Premier 2024/25 · Logística|65,41|64,54|48,95 %|8','LaLiga 2024/25 · Logística|69,22|71,80|30,78 %|8'],[196,73,85,86,76])
para('* Mayor número de fechas activas consecutivas con saldo negativo en la serie completa de señales, incluso si se interrumpió la financiación. La caída se mide desde el máximo acumulado anterior hasta el mínimo posterior, al cierre de cada fecha.')
head('Cómo leer la comparación')
para('Cada fila empieza de nuevo con 100 unidades. Los modelos pueden compartir partidos. Solo Elo en MLB 2025 terminó por encima del capital inicial con ambos métodos. Ese período ya se utilizó para explorar parámetros y no acredita una ventaja futura.')
para('La fracción variable redujo algunas caídas, pero en 2025 la de Elo se amplió de 15,67 % a 17,26 %. El tamaño de una posición influye en el riesgo aun cuando las selecciones sean idénticas.')
end()
page(2,'La trayectoria del dinero')
para('Los gráficos mantienen la misma escala vertical. El eje horizontal muestra el avance de cada temporada por fechas con liquidaciones. La línea de referencia marca el capital inicial de 100 unidades.')
line(42,593,'Unidad fija',11,'Helvetica-Bold',teal);line(180,593,'Kelly fraccionado',11,'Helvetica-Bold','#B45122')
for top,g in zip([552,392,232],['MLB 2025','MLB 2026','NBA 25/26']):
 a=d[(d.Serie==g)&(d.Modelo=='Elo')]
 line(42,top,g+'   /   Elo',12,'Helvetica-Bold')
 for v in [0,50,100,150]:
  z=top-111+v*.6;c.setStrokeColor(HexColor('#94ABB3' if v==100 else '#E0E8EA'));c.setLineWidth(.6);c.line(72,z,543,z);line(45,z-3,str(v),8)
 for col,co in [('Capital fijo',teal),('Capital Kelly','#B45122')]:
  s=[100]+a[col].tolist();p=c.beginPath();p.moveTo(72,top-51)
  for i,v in enumerate(s):p.lineTo(72+i*471/(len(s)-1),top-111+v*.6)
  c.setStrokeColor(HexColor(co));c.setLineWidth(1.5);c.drawPath(p)
 line(72,top-125,'Inicio',8);line(474,top-125,str(len(a))+' fechas',8)
y=79;para('En NBA la línea fija queda horizontal al interrumpirse la financiación. La trayectoria variable admite fracciones arbitrariamente pequeñas y omite mínimos comerciales.',)
end()
page(3,'Qué podría perderse en una temporada')
para('Se simularon 10.000 trayectorias por serie y longitud de bloque. Los dos métodos de financiación recibieron exactamente las mismas jornadas. Las cifras siguientes usan bloques de cinco fechas activas y una unidad fija por selección.')
table(['Serie · Elo|Pierde*|Toca 50|Se detiene|VaR 95|CVaR 95','MLB 2024|99,72 %|78,97 %|10,58 %|97,07|98,16','MLB 2025|7,46 %|0,10 %|0,00 %|4,89|14,86','MLB 2026|96,45 %|54,56 %|4,46 %|92,78|96,30','NBA 2025/26|99,95 %|99,24 %|91,87 %|99,15|99,56'],[121,77,78,87,73,80])
para('* Termina por debajo de 100. Toca 50 significa alcanzar 50 o menos al cierre de cualquier jornada. La interrupción ocurre antes de financiar una jornada completa si el saldo disponible es insuficiente. El dinero restante se conserva. Una frecuencia simulada cero no excluye el riesgo.')
head('Un ejemplo de riesgo extremo')
para('En MLB 2026 el límite de entrada al peor 5 % de pérdidas finales fue de 92,78 unidades. Esa es la medida VaR al 95 %. La pérdida media dentro del mismo grupo fue de 96,30 unidades, el CVaR al 95 %. Ambas medidas se refieren al final del período y pueden diferir de la caída máxima dentro de él.')
para('Con Kelly fraccionado en esa serie, la probabilidad simulada de tocar 50 bajó al 29,52 %. Sin embargo, el 97,40 % de las trayectorias terminó con pérdida. La desviación estándar del capital final fue de 16,75 unidades frente a 25,75 con financiación fija.')
head('Alcance de la simulación')
para('Se extrajeron con reemplazo bloques circulares de 1, 5 y 10 fechas, hasta completar la longitud histórica de cada serie. El Excel recoge las 66 combinaciones y los niveles de riesgo del 95 % y 99 %. Las 330.000 trayectorias reutilizan el rendimiento observado. No representan nuevas temporadas reales.')
para('La frecuencia simulada depende de la muestra elegida. La rentabilidad de 2025 condiciona su bajo riesgo aparente. Un cambio de mercado, otra estructura de precios o una racha más larga que las observadas podría producir resultados diferentes.')
end()
page(4,'Costos, errores y premios compartidos')
head('Prueba de estrés  /  MLB 2025 con Elo')
table(['Escenario|Final fijo|Final Kelly','Supuestos originales|135,82|137,92','Gasto del 3 %|122,22|120,40','Ganancia por acierto reducida un 5 %|116,84|114,32','Tasa del 25 % sobre el beneficio final positivo|126,87|128,44','Probabilidades reducidas tres puntos|135,82|137,14','Cuatro cambios simultáneos|102,43|95,28'],[322,96,98])
para('Se conservan las selecciones originales. El ajuste de probabilidad solo afecta al tamaño variable. Para la cuota decimal o, el gasto unitario c y la probabilidad p, se usa una cuarta parte de (p × o - 1 - c) / (o - 1 - c), limitada entre 0 y 1 % por selección. Se admite gasto por jornada superior al 1 % cuando coinciden varios partidos.')
para('Se aplicó el gasto base del 1 % al calcular tanto la fracción como el saldo. En 3E se dimensionaba antes del gasto. Las liquidaciones se agrupan por fecha final y no se reserva efectivo para posiciones abiertas en días anteriores. Es una aproximación que puede subestimar la presión de liquidez.')
head('Cash WinFall  /  Ejemplo histórico hipotético')
para('Para un grupo de 200.000 boletos entre 1,4 millones, el fondo supuesto de 2.443.383 USD produjo una ganancia media ajustada de 28.173 USD. El 36,82 % de las réplicas perdió dinero. En el peor 5 %, la pérdida media alcanzó 329.398 USD, sobre un costo inicial de 400.000 USD.')
para('Con cinco centavos adicionales por boleto y una tasa del 25 % sobre beneficios positivos, la media ajustada fue de 1.509 USD, con error estándar de 176 USD. Con quince centavos y una tasa del 35 %, bajó a -21.705 USD. Los gravámenes son supuestos, sin efectos fiscales personales.')
para('Se simularon 100.000 sorteos por cada uno de cinco volúmenes. Para estimar la media se ponderaron tres grupos según su probabilidad teórica de seis aciertos, distinguiendo ausencia de ganadores, ganadores externos únicamente y al menos un acierto del grupo. Las demás medidas usan las frecuencias simuladas. El modelo financiero sigue siendo hipotético.')
end()
c.save()
