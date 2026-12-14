from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-3B.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Inferencia estadística en Texas')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 3B                                   TEXAS LOTTERY     •     12 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     ESTADÍSTICA INFERENCIAL                                                     0'+str(i)+'    /    03',9,'Helvetica-Bold',teal)
 y=663
def para(s):
 global y
 for l in simpleSplit(s,'Helvetica',12,510):line(42,y,l,12);y-=17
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
page(1,'¿Qué tan inusuales fueron los resultados?')
para('En 46.716 sorteos de Pick 3 y Daily 4, ninguna de las 180 pruebas alcanzó el umbral del 5 % tras aplicar la corrección de Holm. El análisis es exploratorio y utiliza el mismo historial que la fase 3A.')
head('Cómo cambia la conclusión al mirar el conjunto')
table(['Prueba|Total|p sin ajustar ≤ 0,05|Menor p|Tras Holm*','Uniformidad|28|3|0,011307|0','Independencia entre posiciones|36|4|0,003936|0','Independencia entre sorteos|28|1|0,005006|0','Autocorrelación|28|2|0,012430|0','Rachas por grupos|28|3|0,000799|0','Tiempo de espera|28|4|0,011839|0','Código consecutivo|2|0|0,063985|0','Repetición interna|2|0|0,315864|0','Total|180|17|0,000799|0'],[174,51,110,82,90])
para('* Número de pruebas con p ajustado menor o igual a 0,05. Cada fila resume los dos juegos. Los valores p se redondean después del ajuste.')
head('La cuarta posición de Daily 4 por la tarde')
para('Al separar los dígitos en bajos (0 a 4) y altos (5 a 9), el grupo cambió 1.967 veces en 4.151 transiciones. Se esperaban 2.075,5. La tasa observada fue del 47,39 % frente al 50 % del modelo.')
para('Fue el resultado más extremo. Su valor p pasó de 0,000799 a 0,143760. Esta serie también destacó en otras pruebas que usan los mismos dígitos. Para confirmar ese patrón harían falta sorteos nuevos y una hipótesis definida de antemano.')
end()
page(2,'¿Fue excepcional repetir 36 veces?')
para('En Pick 3, repetir el código completo del sorteo anterior en el mismo horario tiene probabilidad 1 entre 1.000 bajo el modelo uniforme e independiente. En Daily 4, la probabilidad es 1 entre 10.000. Los ceros iniciales cuentan.')
table(['Juego|Pares|Observado|Esperado|Rango 95 %|p bilateral','Pick 3|26.384|36|26,384|17 a 37|0,063985','Daily 4|20.324|1|2,0324|0 a 5|0,729386'],[83,75,90,88,90,80])
para('El rango contiene los cuantiles 2,5 % y 97,5 % del recuento binomial bajo el modelo. Los 36 casos de Pick 3 están cerca del extremo superior. Ambos recuentos se encuentran dentro de sus rangos.')
head('Un millón de simulaciones por juego')
para('En cada réplica se simuló el recuento binomial de repeticiones. Incluso cuando dos pares comparten un sorteo, la probabilidad de igualar el código anterior es constante dado todo el pasado. Por eso los indicadores de igualdad son independientes bajo el modelo.')
table(['Suceso|Simulación|Cálculo exacto|Error estándar','Pick 3, al menos 36|4,2857 %|4,3013 %|0,0203 pp','Daily 4, al menos 1|86,9065 %|86,8993 %|0,0337 pp'],[166,105,123,115])
para('La simulación mide una sola cola, en puntos porcentuales (pp) para el error. La prueba principal considera desviaciones en ambas direcciones y suma las probabilidades de resultados tan improbables como el observado o más. Elegir solo la cola superior después de ver los datos cambiaría la pregunta.')
head('Repetir un dígito dentro del mismo código')
para('En Pick 3 hubo 7.332 sorteos con algún dígito repetido (27,79 % frente al 28 % teórico). En Daily 4 fueron 10.011 (49,25 % frente al 49,60 %). La hoja Binomial incluye los intervalos exactos de confianza individuales del 95 % para estas proporciones y las demás pruebas binomiales.')
end()
page(3,'Cómo reproducir e interpretar las pruebas')
head('Datos e hipótesis')
para('Se usaron ocho archivos de Texas Lottery hasta el 12 de diciembre de 2026. Pick 3 comienza en octubre de 1993 y Daily 4 en octubre de 2007. Cada horario conserva su propia fecha inicial. Se excluyeron campos auxiliares. El modelo supone dígitos independientes y equiprobables del 0 al 9.')
head('Veintiocho series y cuatro horarios por juego')
para('Para cada posición y horario se aplicó chi-cuadrado de Pearson a las diez frecuencias (9 grados de libertad). Para evaluar independencia se usaron tablas de 10 por 10 (81 grados de libertad) entre cada par de posiciones y entre sorteos en pares disjuntos, primero con segundo, tercero con cuarto y así sucesivamente. Todas las frecuencias esperadas superaron cinco.')
para('Ljung-Box evalúa conjuntamente las autocorrelaciones numéricas de los retardos 1 a 5 con 5 grados de libertad. En las pruebas de rachas, el número de rachas equivale a uno más los cambios de grupo. Bajo el modelo, los cambios siguen una binomial con N menos uno ensayos y probabilidad 0,5.')
head('Espera geométrica sin contar dos veces un sorteo')
para('En bloques disjuntos de 11 sorteos, el primer dígito fija el objetivo. Se busca su primera reaparición en los diez pasos siguientes. La probabilidad del paso k es 0,1 × 0,9 elevado a (k menos 1). La última categoría conserva las esperas mayores de diez, con probabilidad 0,9 elevado a 10. Se omite el bloque final incompleto. Pearson compara las once categorías con 10 grados de libertad.')
head('Alcance y verificación')
para('Holm ordena los 180 valores p y los multiplica por 180, 179 y así hasta 1. Se toma el máximo acumulado con tope 1. El procedimiento limita el riesgo familiar de falsos positivos para esta batería, incluso con dependencia entre pruebas. Los intervalos de Clopper-Pearson son individuales.')
para('El análisis tiene sensibilidad limitada para efectos pequeños y no cubre todos los patrones posibles. No establece independencia perfecta ni rentabilidad. El paquete incluye fuentes, huellas digitales, programas y semilla 20261213. Ejecute pruebas.py y luego verificar.py para revisar el Excel.')
end()
c.save()
