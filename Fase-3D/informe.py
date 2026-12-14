from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.utils import simpleSplit
from reportlab.lib.colors import HexColor
c=Canvas('Informe-3D.pdf',pagesize=(600,800))
c.setTitle('El código del azar | Comparación internacional')
navy='#143346';teal='#006D68'
def line(x,y,s,size=11,f='Helvetica',color=navy):
 c.setFillColor(HexColor(color));c.setFont(f,size);assert c.stringWidth(s,f,size)<601-x;c.drawString(x,y,s)
def page(i,title):
 global y
 line(42,755,'EL CÓDIGO DEL AZAR     /     LABORATORIO 3D                                   INTERNACIONAL     •     13 DIC 2026',9,'Helvetica-Bold',teal)
 line(42,701,title,25,'Times-Bold')
 line(42,31,'Autor     /     ECONOMÍA DEL SORTEO                                                     0'+str(i)+'    /    05',9,'Helvetica-Bold',teal)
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
page(1,'El precio de acertar')
para('Tres juegos dan exactamente la misma probabilidad de alcanzar la categoría máxima. Sin embargo, una apuesta sencilla puede costar desde un euro hasta dos euros y medio, con servicios y premios distintos. La probabilidad del máximo por sí sola no permite ordenar los juegos por rentabilidad.')
head('Probabilidad por combinación simple')
table(['Juego y mercado|Selección|Una entre|Precio local','La Primitiva especial · España*|6/49 y reintegro|139.838.160|1 EUR','EuroMillions · Francia|5/50 + 2/12|139.838.160|2,50 EUR','Eurojackpot · Alemania|5/50 + 2/12|139.838.160|2 EUR + tasa','Powerball · Texas|5/69 + 1/26|292.201.338|2 USD','Mega Millions · Texas|5/70 + 1/24|290.472.336|5 USD','Texas Two Step|4/35 + 1/35|1.832.600|1 USD','Lotto Texas|6/54|25.827.165|1 USD','Cash Five · Texas|5/35|324.632|1 USD','Lotto Loteka · R. Dominicana|6/38|2.760.681|30 DOP','Loto Pool · LEIDSA|5/31|169.911|20 DOP','Melate · México|6/56|32.468.436|15 MXN','Baloto · Colombia|5/43 + 1/16|15.401.568|Pendiente','Mega-Sena · Brasil*|6/60|50.063.860|Pendiente'],[175,112,104,125])
para('* Modelos provisionales. La Primitiva se apoya en el archivo de 2025 y Mega-Sena en una serie secundaria de 2.797 filas. Los límites observados requieren confirmación reglamentaria. Los demás precios se refieren a las modalidades de los documentos consultados.')
head('Por qué coinciden los tres primeros')
para('Hay 13.983.816 grupos de seis entre 49. Exigir además un reintegro concreto entre diez multiplica esa cifra por diez. En los otros juegos se multiplican 2.118.760 grupos de cinco entre 50 por 66 parejas entre 12. Ambas operaciones dan 139.838.160.')
end()
page(2,'República Dominicana  /  Tres tómbolas')
para('Se enumeraron los 1.000.000 de resultados ordenados de tres tómbolas independientes del 00 al 99, conservando las repeticiones. Las selecciones del jugador contienen números distintos. Se interpretó cada pago publicado como el cobro total por peso.')
head('Probabilidad de cobrar y retorno bruto por peso')
table(['Producto|Casos por millón|Solo mayor|Suma de premios','Quiniela · ambos operadores|29.701|71,8404 %|72,00 %','Palé · Loteka|594|41,76 %|42,00 %','Palé · La Primera|594|23,94 %|24,00 %','Tripleta · La Primera*|1.770|29,64 %|30,00 %','Tripleta · Loteka*|1.770|29,64 %|30,00 %'],[177,111,94,134])
para('Las últimas dos columnas son escenarios. Una paga solo el premio más alto por boleto y la otra suma cada categoría válida. En quiniela, el plan 60, 8 y 4 da un retorno acumulable de (60 + 8 + 4) / 100. Confirmar el tratamiento de coincidencias múltiples antes de publicar un retorno contractual.')
head('El mismo palé, dos planes de premios')
para('Con 12 y 34, el resultado 12, 77, 34 acierta primera y tercera. Loteka publica 1.000 pesos por peso para esa pareja y La Primera publica 100. Los otros dos pagos coinciden. En cada par de posiciones hay dos órdenes entre 10.000. La diferencia de 900 multiplicada por 2/10.000 explica los 18 puntos de diferencia en el modelo acumulable.')
head('Qué requiere la tripleta')
para('* Se modelan 20.000 por tres aciertos y 100 por cada pareja válida. De los 1.770 resultados con premio, solo seis contienen los tres números distintos elegidos. Los demás dan aciertos parciales. Cuando coinciden los tres, la suma incluye también las tres parejas.')
para('La ficha de Loteka menciona tanto la Quiniela Nacional como la de Loteka y dice escoger dos números. La simulación de tres números es una hipótesis. La Primera sí especifica tres. Ningún cálculo se extrapola a otras bancas.')
end()
page(3,'Estados Unidos  /  Qué incluye el retorno')
para('El retorno bruto esperado (RTP) divide el cobro medio por el precio. El valor esperado neto resta el precio y los demás gastos al cobro medio. Cada fila siguiente cubre solo los componentes indicados. Un dato parcial carece de valor para clasificar juegos completos.')
table(['Juego|Pagos incluidos|RTP parcial','Powerball|Ocho categorías inferiores, sin Power Play|15,99 %','Mega Millions|Ocho inferiores con multiplicador medio|22,37 %','Texas Two Step|Solo 0 o 1 acierto y bola extra|15,45 %','Lotto Texas|Solo tres aciertos sin Extra!|4,02 %'],[129,270,117])
para('En Mega Millions se modelan multiplicadores 2, 3, 4, 5 y 10 con pesos 15, 10, 4, 2 y 1 sobre 32, coherentes con las probabilidades redondeadas del operador. La media es 3. Para incluir un bote falta el valor en efectivo y el reparto entre ganadores. Las mensualidades o anualidades futuras exigen descuento financiero.')
head('Cash Five  /  Cuánto vale una jugada gratis')
para('Entre 324.632 combinaciones, una acierta cinco, 150 aciertan cuatro, 4.350 aciertan tres y 40.600 aciertan dos. Estas últimas dan otra jugada. Su valor nominal es un dólar, pero su cobro esperado depende de lo que se pueda ganar al repetir.')
table(['Ganadores del máximo*|Premio por ganador|Efectivo inicial|Con canjes','1 a 3|25.000 USD|43,97 %|50,26 %','4|18.750 USD|42,05 %|48,06 %','5|15.000 USD|40,89 %|46,74 %'],[150,148,110,108])
para('* Escenarios condicionados a acertar el máximo. Con más de tres ganadores se dividen 75.000 USD. La tabla supone el mismo escenario de reparto en los canjes, sin costos, y que se canjea cada jugada gratuita hasta obtener efectivo o perder.')
para('Si E es el cobro inicial medio y q la probabilidad de obtener otra jugada, el valor efectivo V satisface V = E + qV. De ahí V = E / (1 - q). Con hasta tres ganadores, sumar el dólar nominal elevaría el cálculo al 56,48 %, por encima del efectivo esperado.')
end()
page(4,'Europa  /  Del fondo al dinero adjudicado')
para('La Primitiva ofrece una prueba práctica de la diferencia entre dotar un fondo y adjudicar premios. Se combinaron los dos extractos de SELAE que cubren 156 fechas distintas del 2 de enero al 29 de diciembre de 2025. El análisis excluye el juego Joker.')
table(['Concepto|Total en euros|Sobre recaudación','Recaudación|1.468.884.992,00|100,00 %','Fondo registrado en premios|807.886.745,60|55,00 %','Premios por categoría y ganadores|761.410.860,24|51,84 %','Diferencia de los dos últimos|46.475.885,36|3,16 puntos'],[228,149,139])
para('Recaudación y fondo se interpretaron en céntimos. La recaudación convertida coincide con el número de apuestas en cada sorteo. Se multiplicó cada premio unitario del escrutinio en euros por el número de ganadores y se sumaron las siete categorías, incluido el reintegro.')
head('Lo que no se puede deducir del saldo')
para('El 51,84 % refleja adjudicaciones del período. No mide cuánto cobraron realmente los ganadores ni predice el sorteo siguiente. Para explicar la diferencia de 46,48 millones hacen falta saldos de apertura y cierre, traspasos y ajustes. Atribuirla directamente al operador inflaría su margen estimado.')
head('Dos maneras de tratar un acumulado')
para('En Alemania, LOTTO.de indica que Eurojackpot tiene un límite de 120 millones de euros. El exceso pasa a una categoría inferior. El tope no obliga a distribuir en ese momento todo el premio mayor. Para valorar el exceso se necesitan los importes por categoría y los ganadores efectivos.')
para('En Francia, la tarifa de EuroMillions incluye un código My Million. Su valor depende de cuántos códigos participen. La coincidencia de probabilidades del premio principal entre ambos juegos deja fuera este beneficio y las diferencias de comisiones.')
end()
page(5,'América Latina  /  Límites de la evidencia')
head('México y Colombia')
para('Melate añade una séptima esfera a los seis números naturales. Con tres aciertos, quedan tres de los números elegidos entre 50 esferas posibles. La probabilidad condicional de acertar la adicional es 3/50. Las categorías fijas sexta a novena aportan el 23,40 % del precio de 15 pesos. Las cinco superiores dependen del reparto.')
para('Baloto requiere cinco números de 43 y una superbalota entre 16. Los 3.000 pesos colombianos citados en la guía corresponden al recargo de Revancha. Se deja vacío el precio base hasta validarlo. En Brasil, la serie de Mega-Sena contiene seis valores distintos por concurso. Se mantiene provisional el modelo 6/60.')
head('Otros productos dominicanos')
para('Lotto Loteka anuncia 20 millones de pesos más el acumulado. El componente de 20 millones equivale al 24,15 % del precio de 30 pesos si se paga íntegro. Faltan las condiciones de reparto para cerrar el retorno. LEIDSA publica para Loto Pool premios con tres, cuatro o cinco aciertos. Se validaron el precio y la matriz.')
para('El registro de concesionarios identifica las quinielas de La Suerte y Loto Real del Cibao. Se necesitan sus dividendos y la confirmación de la marca Real. El portal de Lotería Nacional aporta una referencia de resultados. Falta un plan de premios aplicable a cada modalidad.')
head('Fiscalidad y control editorial')
para('Todos los cálculos son brutos. El IRS trata las ganancias de juego como ingreso gravable en EE. UU. El impuesto final depende del contribuyente. Quedan pendientes las reglas fiscales por residencia y jurisdicción. No se han aplicado tasas supuestas ni convertido monedas.')
para('El archivo Excel enlaza las fuentes y separa celdas pendientes de valores calculados. Los archivos conservados permiten revisar las cifras. Una brecha económica exigiría estimar todos los pagos, ventas, impuestos y gastos con información disponible antes del sorteo. Esta fase no demuestra una ventaja vigente.')
end()
c.save()
