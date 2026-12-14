from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-4E.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Dictamen de evidencia')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 4E                                   SÍNTESIS          •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     DICTAMEN EDITORIAL                                                     0'+str(i)+'    /    03',9,'Helvetica-Bold',teal)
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
  c.setFillColor(HexColor(navy if not i else ['#E2F2EF','#F4E7F9'][i%2]));c.rect(42,y-8,516,25,fill=1,stroke=0);x=50
  for v,w in zip(row.split('|'),widths):
   line(x,y,v,10,'Helvetica-Bold' if not i else 'Helvetica','#FFFFFF' if not i else navy);x+=w
  y-=25
 y-=16
def end():
 print(y);assert y>30;c.showPage()
page(1,'Qué puede afirmar el libro')
para('La evidencia permite explicar cómo una regla de premios cambia el valor de una jugada y cómo una selección de datos cambia el resultado observado. Ninguno de los ensayos acredita una ventaja vigente y sostenible. Esta clasificación interna fija el uso editorial de 46 afirmaciones para la fase 4F.')
head('Cinco niveles de evidencia')
table(['Nivel|Cantidad|Decisión para el manuscrito','A   Matemática|9|Mostrar la derivación y declarar los supuestos.','B   Empírica|11|Indicar fuente, muestra, período y medida.','C   Condicional|14|Presentar como escenario o reconstrucción.','D   Abierta|6|Reservar la conclusión hasta tener evidencia.','E   Descartada|6|Omitir o presentar junto con su refutación.'],[137,72,307])
para('Las 46 entradas son afirmaciones editoriales, no experimentos independientes. Una misma investigación puede respaldar una fórmula A, una observación B y un escenario C. Los códigos H01 a H46 enlazan cada entrada con las filas originales en el Excel.')
head('Tres ejemplos para abrir el manuscrito')
para('H01 y H42  /  Texas. Si un dólar tiene una probabilidad entre mil de cobrar 500, su cobro medio es de 50 centavos. Comprar cada código una vez aseguraría acertar el resultado, pero el desembolso superaría el premio.')
para('H09 y H41  /  Cash WinFall. El cuadro de 2012 presenta 425.640 USD en efectivo sobre 400.000 USD gastados. La diferencia de 25.640 USD equivale al 6,41 %. El 12,8 % que aparece en el texto no se obtiene con esas dos cifras. Tratar las jugadas gratuitas por separado.')
para('H12 y H13  /  Texas. De 180 contrastes, 17 cumplieron el umbral individual del 5 %. Tras corregir por comparaciones múltiples, el menor valor p fue 0,14376. La muestra no dio evidencia suficiente para rechazar las hipótesis evaluadas. No demuestra independencia perfecta.')
head('Regla de versión')
para('Cuando dos entregas difieran, conservar la cifra anterior solo para explicar el cambio. Usar la base corregida de 4A, las ventanas de 4C y los escenarios financieros de 4D.')
end()
page(2,'Por qué cambió el resultado de 2025')
para('Los mismos equipos repitieron marcador en 19 parejas de partidos de MLB jugados en días consecutivos. Exigir la fecha exacta permitió recuperar 38 partidos. También se retrasó la actualización de los resultados suspendidos hasta su reanudación.')
head('Retorno simulado sobre el importe apostado')
line(42,586,'Muestra inicial de 2.392 partidos',10,'Helvetica-Bold','#667D93')
line(300,586,'Serie revisada de 2.430 partidos',10,'Helvetica-Bold',teal)
for x0,v in [(117,0),(225,2),(333,4),(441,6)]:
 line(x0-5,553,str(v)+' %',9)
 c.setStrokeColor(HexColor('#CBD7D9'));c.line(x0,406,x0,544)
for j,(name,v0,v1) in enumerate([('Elo',6.0831,5.2678),('Bayes',1.2499,-.0486)]):
 yy=517-j*76;line(42,yy-9,name,12,'Helvetica-Bold')
 for i,v in enumerate([v0,v1]):
  color=['#667D93',teal][i];pos=yy-i*24
  c.setFillColor(HexColor(color));c.rect(117,pos,v*54,16,fill=1,stroke=0)
  line(max(117,117+54*v)+7,pos+4,('%+.2f'%v).replace('.',',')+' %',10,'Helvetica-Bold',color)
y=383
para('H28 y H29. El cálculo usa una unidad por selección, un costo de 0,01 y un filtro superior al 15 %. En Bayes, el cambio de fechas redujo el saldo de 8,349 a 7,759 unidades. Las ocho selecciones recuperadas restaron 8,080. El saldo final fue de -0,321 unidades en 660 selecciones.')
head('Dos preguntas distintas')
para('H30. ¿Era excepcional el mejor resultado inicial? Para Elo, el valor p de 0,0471 en la prueba individual pasó a 0,5940 al evaluar el máximo entre 68 variantes. Este ajuste corresponde a la búsqueda original. No debe colocarse al lado del retorno corregido como si se hubiera calculado sobre esa serie.')
para('H31 y H39. ¿Se repitió con los precios del mismo operador en 2026? La fuente utilizada solo ofrecía DraftKings. En esa exploración, Elo perdió un 8,20 % y Bayes un 2,01 %. La réplica prevista con el mismo proveedor sigue sin estimación.')
para('H44. El enunciado que sí queda descartado es que Elo ganara en todas las ventanas evaluadas. En el ensayo con factor 20, solo 2025 terminó con saldo positivo.')
end()
page(3,'Cómo contar el riesgo sin exagerarlo')
head('Cash WinFall  /  Reconstrucción, no beneficio personal')
para('H21 a H23. Bajo un fondo fijo y 1,4 millones de boletos totales, la ganancia media ajustada de un grupo con 200.000 boletos fue de 28.173 USD. El grupo perdió dinero en el 36,82 % de las réplicas. El promedio de pérdidas en el peor 5 % alcanzó los 329.398 USD. Las tres cifras describen el mismo escenario, sin gastos ni impuestos.')
para('Para el supuesto con cinco centavos adicionales por boleto y una tasa del 25 % sobre beneficios positivos, utilizar la media ajustada de 4D de 1.509 USD. El estimador pondera por probabilidad teórica la presencia de ganadores del premio mayor. El ejemplo no reconstruye el patrimonio de los Selbee.')
head('Deportes  /  Capital y capacidad de pago')
para('H32 y H46. La simulación de NBA con capital inicial de 100 unidades y monto fijo se detuvo tras financiar 665 de 845 selecciones, con 0,18 unidades disponibles. Las 845 señales describen el historial teórico. La cuenta sin crédito no pudo financiarlas todas.')
para('H33 y H45. En MLB 2026, la pérdida media del peor 5 % fue de 96,30 unidades en la simulación fija por bloques de cinco fechas. En MLB 2025, Kelly aumentó la caída de Elo del 15,67 % al 17,26 %. Son efectos observados en diseños concretos.')
head('Seis cuestiones que siguen abiertas')
para('H35 a H40. Reservar las reglas contractuales dominicanas, el retorno monetario actual de Mega-Sena, la causa del residuo español, el impuesto personal definitivo, la réplica de MLB con el mismo operador y la existencia de una ventaja sostenible. Las tres primeras pueden tratarse con fórmulas, datos observados o escenarios sin afirmar lo que se desconoce.')
head('Entrega para la síntesis de la fase 4F')
para('La matriz incluye 21 fórmulas y 12 recursos editoriales. Consultar Dictamen por ID, localizar su fila en Extractos y leer los nombres de las variables en Campos. La hoja Fuentes conserva las huellas de los diez libros de cálculo. Redibujar los gráficos y comprobar derechos antes de publicar material ajeno.')
end()
c.save()
