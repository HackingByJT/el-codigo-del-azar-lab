from pathlib import Path
import openpyxl as xl,hashlib,collections,math,fitz,shutil
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from docx import Document
from docx.shared import Pt,Inches,RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
for k,fn in [('R','Sans'),('B','Sans-Bold'),('T','Serif-Bold')]:pm.registerFont(TTFont(k,'/usr/share/fonts/truetype/dejavu/DejaVu'+fn+'.ttf'))
def read(p):return xl.load_workbook(p,read_only=True,data_only=True)
def vals(b,k):return list(b[k].values)[1:]
base=Path('../Fase-4E')
mat=read(base/'Matriz-4E.xlsx');h=vals(mat,'Dictamen');form=vals(mat,'Fórmulas')
assert collections.Counter(i[1] for i in h)==dict(A=9,B=11,C=14,D=6,E=6)
assert len(form)==21 and len(vals(mat,'Recursos'))==12
w={}
for k,file,sha in vals(mat,'Fuentes'):
 p=Path('../Fase-'+k)/file;assert hashlib.sha256(p.read_bytes()).hexdigest()==sha;w[k]=read(p)
assert sum(r[4]<.05 for r in vals(w['4A'],'Inferencia'))==17
assert min(r[7] for r in vals(w['4A'],'Inferencia'))>.14
assert round(sum(r[8] for r in vals(w['3F'],'España')),2)==-363.72
assert sum(r[6]>100 for r in vals(w['4D'],'Historia'))==1
assert sum(r[2] for r in vals(w['4B'],'Cobertura'))==6849
assert sum(r[3] for r in vals(w['4B'],'Cobertura'))==5728
for r in vals(w['4C'],'Puente 2025'):assert abs(r[4]/r[3]-r[5])<1e-8
print('10 huellas verificadas, 46 dictámenes, 21 fórmulas y 12 recursos.')
D=Document();sect=D.sections[0];sect.top_margin=sect.bottom_margin=Inches(.68);sect.left_margin=sect.right_margin=Inches(.83)
D.styles['Normal'].font.size=Pt(10);D.styles['Normal'].font.name='Calibri'
D.core_properties.author='Autor';D.core_properties.title='El código del azar · Informe científico 4F'
sect.header.paragraphs[0].text='EL CÓDIGO DEL AZAR      /      INVESTIGACIÓN  4F'
sect.footer.paragraphs[0].text='Autor      •      Versión 1.0      /      13 diciembre 2026'
c=Canvas('Informe-4F.pdf',pagesize=(612,842));c.setTitle(D.core_properties.title);c.setAuthor('Autor')
ink='#132F45';teal='#007269';rust='#A14028';white='#FFFFFF';n=0
def box(x,y,wid,hei,col):c.setFillColor(HexColor(col));c.rect(x,y,wid,hei,fill=1,stroke=0)
def txt(x,y,s,z=10,f='R',col=ink):
 assert x+pm.stringWidth(s,f,z)<608,(n,s)
 c.setFont(f,z);c.setFillColor(HexColor(col));c.drawString(x,y,s)
def page(label,title,ref):
 global y,n
 n+=1
 if n>1:D.add_page_break()
 D.add_heading(title,0 if n==1 else 1);D.add_paragraph(label+'    /    '+ref)
 c.bookmarkPage(str(n));c.addOutlineEntry(title,str(n))
 box(0,832,612,10,teal);txt(45,796,'EL CÓDIGO DEL AZAR     /     4F',9,'B',teal);txt(370,796,label,9,'B',teal)
 txt(45,743,title,min(24,521/pm.stringWidth(title,'T',1)),'T')
 box(45,51,522,1,'#B1CACE');txt(45,31,ref,8,'R');txt(540,31,'%02d'%n,9,'B',teal);y=704
def para(s):
 global y
 D.add_paragraph(s)
 for line in simpleSplit(s,'R',11.4,520):txt(45,y,line,11.4);y-=16
 y-=12
def head(s):
 global y
 D.add_heading(s,2);txt(45,y,s,14,'B',teal);y-=25
def table(data,widths):
 global y
 t=D.add_table(rows=0,cols=len(widths));t.style='Table Grid'
 for i,r in enumerate(data):
  v=r.split('|') if isinstance(r,str) else r;assert len(v)==len(widths)
  cells=t.add_row().cells
  lines=[simpleSplit(str(s),'R' if i else 'B',9.5,a-14) for s,a in zip(v,widths)]
  height=max(map(len,lines))*13+14;box(45,y-height+15,sum(widths),height,ink if not i else ('#E4F2F0' if i%2 else '#F2F5F7'))
  x=45
  for j,(l,a) in enumerate(zip(lines,widths)):
   cells[j].text=str(v[j]);cells[j].width=Inches(a/80)
   q=cells[j].paragraphs[0];q.paragraph_format.space_after=Pt(3)
   for run in q.runs:run.font.size=Pt(9);run.bold=not i
   if not i:
    sh=OxmlElement('w:shd');sh.set(qn('w:fill'),'CDE7E4');cells[j]._tc.get_or_add_tcPr().append(sh)
   for u,line in enumerate(l):txt(x+7,y-2-u*13,line,9.5,'R' if i else 'B',ink if i else white)
   x+=a
  y-=height
 y-=15
def end():
 print(n,round(y));assert y>47;c.showPage()
page('INFORME CIENTÍFICO','El código del azar','Autor    /    13 de diciembre de 2026    /    Versión 1.0')
head('Autor   ·   Síntesis de la investigación')
para('¿Cuándo puede cambiar el valor de una apuesta aunque la probabilidad de acertar siga igual? Cash WinFall ofrece un caso histórico. Al redistribuir el fondo entre premios menores, una misma combinación podía valer más. El resultado dependía también de cuántos boletos compartieran el dinero.')
para('En los mercados estudiados, la investigación no estableció una ventaja rentable y sostenible. En el béisbol, una señal positiva perdió fuerza al tener en cuenta las 68 variantes examinadas. Otra cambió de signo cuando se recuperaron 38 partidos.')
head('Decisión de cierre')
para('La fase 4 se cierra como revisión científica interna. El manuscrito puede desarrollarse con 20 afirmaciones matemáticas o empíricas y 14 escenarios identificados como tales. Se reservan seis hipótesis y se descartan seis afirmaciones dentro del alcance evaluado.')
head('Guía del informe')
table(['Páginas|Contenido','02–03|Método, controles de calidad y evidencia de Texas','04–05|Loterías internacionales, República Dominicana y fiscalidad','06–07|Jerry y Marge Selbee, reparto y riesgo de Cash WinFall','08–10|Predicción deportiva, sesgos y resistencia del capital','11–14|Dictamen, límites y repertorio de 21 fórmulas','15–16|Bibliografía y plan para el manuscrito','17|Acta de cierre de la fase 4'],[100,422])
para('Los códigos H01 a H46 remiten a la matriz adjunta. Las referencias S identifican fuentes de la página 15. La fecha de corte corresponde al expediente y no garantiza la vigencia posterior de las reglas.')
end()
page('MÉTODO','Qué se midió y cómo','H10–H13, H16–H20    /    Informes 4A, 4B y 4C')
head('Tres preguntas, tres medidas')
table(['Pregunta|Unidad de observación|Criterio','¿Hay un patrón inusual?|Dígito, posición y horario|Pruebas ajustadas por multiplicidad','¿Mejora la predicción?|Partido en una temporada posterior|Pérdida logarítmica en la misma muestra','¿Se conserva el capital?|Saldo por fecha y por temporada|Retorno, caída máxima y pérdida de cola'],[156,165,201])
para('Los resultados de sorteos se conservaron como texto para mantener los ceros iniciales. Los intervalos cuentan pasos entre apariciones cerradas dentro de la misma serie. En deportes se separó la fecha de juego de la fecha a partir de la cual se admitió el resultado de un encuentro suspendido.')
head('De la fuente a la conclusión')
para('La fase 3 recopiló registros y construyó los modelos. En 4A se revisaron combinaciones, probabilidades y saldos. En 4B se separaron temporadas de ajuste y de prueba. En 4C se examinó la selección de parámetros, y en 4D se simuló la capacidad de financiar las operaciones. La matriz 4E asignó el uso editorial de cada afirmación.')
para('La base corregida conserva 56 tablas y 305.685 filas analíticas. Se retiraron 18 encabezados que se habían contado como registros. Una fila puede representar una estimación derivada del mismo evento. Por ello los recuentos de tablas, partidos y simulaciones nunca se suman como observaciones independientes.')
head('Qué se verificó al cerrar')
para('Se cotejaron las huellas digitales de diez libros de cálculo con la matriz 4E. Se revisaron el ajuste de Texas, el residuo español, la cobertura deportiva, los saldos de MLB y el recuento de series con ganancia. Esta síntesis conserva las revisiones originales y documenta qué versión debe citarse.')
end()
page('LOTERÍAS    /    TEXAS','El tiempo de espera no es un plazo','H01–H02, H10–H13, H42    /    S1    /    Texas Lottery')
para('Si el dígito 7 ocupa hoy la primera posición y vuelve a ocuparla en el siguiente sorteo del mismo horario, la distancia es uno. Volver a ver el código completo es un suceso distinto. Separar ambas preguntas evita presentar una repetición frecuente como un premio probable.')
table(['Serie hasta el 12 de diciembre de 2026|Pick 3|Daily 4','Sorteos|26.388|20.328','Códigos distintos observados|1.000|8.724','Mediana entre apariciones de un dígito|7 pasos|7 pasos','Pares consecutivos comparables|26.384|20.324','Repeticiones del código completo|36|1','Repeticiones esperadas bajo uniformidad|26,384|2,0324','Valor p binomial bilateral|0,063985|0,729386'],[298,112,112])
head('Por qué la mediana es siete')
para('Bajo independencia, la probabilidad de no ver un dígito en siete intentos es 0,9 elevado a siete, aproximadamente 47,83 %. La posibilidad de que ya haya aparecido supera así la mitad. Después de siete ausencias, el modelo sigue asignando al siguiente intento un 10 % de probabilidad.')
head('La señal más extrema')
para('En la cuarta posición de Daily 4 por la tarde se registraron 1.967 cambios entre los grupos 0–4 y 5–9 en 4.151 transiciones. El valor p individual fue 0,000799. El ajuste de Holm lo situó en 0,14376. De 180 pruebas, 17 alcanzaron el 5 % por separado y ninguna lo mantuvo tras el ajuste.')
para('Estas pruebas permiten decir que la batería no detectó una desviación significativa. No demuestran aleatoriedad perfecta. Con los premios exactos base de Texas, sin FIREBALL, un dólar devuelve en promedio 0,50 USD. Cubrir todos los códigos una vez conserva esa pérdida del 50 %.')
end()
page('LOTERÍAS    /    MERCADOS','La probabilidad del premio máximo','H03–H06, H08, H14–H15, H36–H37    /    S2–S5')
table(['Juego y modalidad|Matriz|Una entre','Powerball|5/69 + 1/26|292.201.338','Mega Millions|5/70 + 1/24|290.472.336','EuroMillions y Eurojackpot|5/50 + 2/12|139.838.160','La Primitiva especial|6/49 + reintegro|139.838.160','Mega-Sena|6/60|50.063.860','Melate|6/56|32.468.436','Lotto Texas|6/54|25.827.165','Baloto|5/43 + 1/16|15.401.568','Lotto Loteka|6/38|2.760.681','Texas Two Step|4/35 + 1/35|1.832.600','Cash Five|5/35|324.632','LEIDSA Loto Pool|5/31|169.911'],[225,157,140])
para('En el modelo de La Primitiva, seis números entre 49 y un reintegro entre diez producen el mismo denominador que cinco entre 50 y dos entre doce. Cambian el precio, las categorías y los fondos. Revisar la vigencia de la modalidad antes de publicar una cifra comercial.')
head('Baloto y Mega-Sena')
para('El Acuerdo 2 colombiano de 2025 fija COP 6.000 para Baloto. Las ocho categorías dan una probabilidad conjunta del 6,9533 %, incluida la devolución. El 50 % mínimo asignado a premios se refiere a ingresos brutos. Brasil confirma aciertos de cuatro, cinco y seis entre 60. El retorno vigente requiere la tarifa y el reparto aplicables.')
end()
page('LOTERÍAS    /    PAGOS','Lo que llega al ganador','H07, H14–H15, H24–H27, H35, H37–H38    /    S3, S6 y S7')
head('República Dominicana')
para('Si un palé contiene 12 y 34, el resultado 12, 77, 34 acierta primera y tercera. Para esa pareja, las fichas consultadas indican 1.000 por peso en Loteka y 100 en La Primera. Hay dos órdenes posibles entre 10.000 por par de posiciones. La diferencia de 900 explica 18 puntos de retorno bajo pagos aditivos.')
table(['Escenario por peso|Solo mayor|Acumulable','Quiniela con pagos 60, 8 y 4|71,84 %|72,00 %','Palé Loteka|41,76 %|42,00 %','Palé La Primera|23,94 %|24,00 %','Tripleta de tres distintos, supuesto|29,64 %|30,00 %'],[273,120,129])
para('Las tómbolas se suponen independientes y uniformes. En Loto Pool, a 20 DOP por jugada, los pagos secundarios de un millón, 5.000 y 50 DOP producen un retorno modelado del 53,34 %. No presentar estas liquidaciones como pactos verificados con todas las bancas.')
head('España  /  Conciliación de 156 sorteos de 2025')
table(['Partida|EUR','Fondo del 55 % menos premios adjudicados|46.475.885,36','Menos aumento del bote entre inicios de año|43.609.977,88','Menos desviación de reintegros respecto del 10 %|2.866.271,20','Residuo sin causa documentada|−363,72'],[360,162])
para('Los premios adjudicados equivalieron al 51,84 % de ventas. El residuo no permite atribuir un beneficio al operador. En fiscalidad, un premio individual elegible de 100.000 EUR con exención de 40.000 y tasa del 20 % sobre el exceso dejaría 88.000 EUR. Cada jurisdicción requiere verificar base y titularidad.')
end()
page('CASO HISTÓRICO','Jerry y Marge Selbee','H09, H21–H23, H41    /    S2, páginas 3–5 y 9–10 del PDF')
para('El informe de 2012 del Inspector General de Massachusetts recoge la explicación de Gerald Selbee. Después del cierre de Winfall en Michigan en 2005, su grupo estudió Cash WinFall en Massachusetts. Gerald y Marjorie viajaron al estado. Según el testimonio de Gerald, el grupo reunía a 32 personas.')
head('La regla que hizo posible el caso')
para('El juego de Michigan utilizaba seis números entre 49. El de Massachusetts empleaba seis entre 46. En este último, al alcanzarse el umbral de dos millones de dólares sin un ganador de seis aciertos, el fondo pasaba a las categorías inferiores. El 8 de febrero de 2010 se produjo esa redistribución.')
table(['Aciertos|Pago ordinario|Pago ese día|Ganadores','5|4.000 USD|22.096 USD|35','4|150 USD|807,52 USD|1.761','3|5 USD|26,85 USD|29.832','2|Jugada gratis|Jugada gratis|Más de 209.000'],[86,129,156,151])
head('Una discrepancia que importa')
para('El ejemplo ilustrativo de la página 5 suma 425.640 USD de cobros en efectivo sobre 400.000 USD de desembolso. La diferencia es 25.640 USD. Dividirla entre lo invertido da 6,41 %. La cifra de 12,8 % impresa en el texto no se obtiene de esos importes. Las jugadas gratuitas no se contabilizaron como dinero.')
para('Aplicar las probabilidades combinatorias sin redondear a los pagos observados para tres, cuatro y cinco aciertos produce 428.247,50 USD para 200.000 boletos. Es un segundo ejercicio con pagos fijos. Comprar más boletos podía modificar esos pagos, y los importes efectivos solo se conocieron al terminar el sorteo.')
para('Para el manuscrito, atribuir la historia al expediente público y distinguir el ejemplo de los saldos personales de la familia. El artículo de Jason Fagone inspiró el proyecto. Las cifras de este apartado se sustentan en la revisión oficial.')
end()
page('MODELO    /    REPARTO','Una media positiva y una pérdida grande','H21–H23    /    3C Fondo, 4A Cash WinFall y 4D WinFall')
para('El modelo mantiene un fondo aproximado de 2.443.383 USD y supone un grupo de 200.000 boletos de dos dólares dentro de ventas variables. Cada boleto se elige de forma uniforme e independiente. El fondo se divide entre quienes aciertan los seis números o se redistribuye si nadie lo consigue.')
table(['Boletos totales|Cobro medio por boleto|Probabilidad de pérdida del grupo','1.200.000|2,4315 USD|13,84 %','1.400.000|2,1406 USD|36,52 %','1.600.000|1,9225 USD|68,66 %','1.800.000|1,7528 USD|88,88 %','2.200.000|1,5060 USD|97,47 %'],[133,160,229])
para('La segunda columna es teórica. La tercera procede de 50.000 réplicas por volumen en 4A. Los pagos compartidos hacen que el saldo esperado cambie de signo cerca de 1,52 millones de boletos. Este umbral depende del fondo fijo supuesto y no se traslada a otro sorteo.')
head('Qué ocurre en el extremo desfavorable')
para('En 4D se usaron 100.000 sorteos por volumen. Con 1,4 millones de boletos, el grupo obtuvo una media ajustada de +28.173 USD y una frecuencia de pérdida del 36,82 %. En el peor 5 %, la pérdida media fue de 329.398 USD. Las diferencias con la tabla proceden de simulaciones distintas.')
table(['Gasto por boleto|Tasa sobre beneficio positivo|Media ajustada del grupo','0 USD|0 %|+28.173 USD','0,05 USD|25 %|+1.509 USD','0,15 USD|35 %|−21.705 USD'],[136,192,194])
para('Se ponderaron tres situaciones por sus probabilidades teóricas. Nadie acertó seis, solo acertaron terceros o acertó al menos un miembro del grupo. Se excluye el valor de canjes. Las tasas ilustran sensibilidad y carecen de valor como liquidación tributaria.')
end()
page('DEPORTES    /    PREDICCIÓN','La precisión frente al mercado','H16–H19, H31, H39    /    S8–S10    /    Validación 4B')
para('Se evaluaron 6.849 partidos en cinco períodos. En 5.728 se pudieron asociar precios. El ajuste utilizó la temporada anterior, con actualización de indicadores al concluir cada fecha disponible. Se contrastaron frecuencias históricas, Elo, regresión logística, Bayes y, para fútbol, modelos de goles.')
table(['Prueba|Con cuota|Mejor modelo propio|Pérdida|Mercado','MLB 2026|2.427|Logística|0,68468|0,67907','MLB 2023|1.321|Logística|0,67986|0,67487','NBA 2023/24|1.220|Elo|0,61149|0,58083','Premier 2025/26|380|Dixon-Coles|1,03250|1,01855','LaLiga 2025/26|380|Poisson bivariada|0,98310|0,96366'],[116,78,142,91,95])
para('Una menor pérdida logarítmica indica una mejor asignación de probabilidades al resultado observado. La referencia de mercado, construida al normalizar los inversos de las cuotas, obtuvo el menor valor en cada muestra. La comparación es descriptiva. Evitar comparar directamente pérdidas de mercados binarios con las de fútbol de tres desenlaces.')
head('El momento del precio también importa')
para('La NBA reciente usa precios medios que podrían no estar disponibles para una persona concreta. En las ligas europeas se emplearon cuotas previas de Bet365. En las dos temporadas de fútbol 2024/25, las ocho combinaciones del ensayo financiero original perdieron dinero incluso antes del gasto adicional.')
para('En MLB, la pregunta principal era si una señal hallada en 2025 persistía con el mismo proveedor. El archivo de 2026 solo identificaba DraftKings. La réplica exploratoria produjo −8,20 % para Elo y −2,01 % para Bayes. La prueba con el mismo proveedor sigue abierta.')
head('Control temporal')
para('Se alteraron los marcadores desde doce cortes de MLB. Las probabilidades de Elo anteriores y las del día del corte permanecieron intactas. Este control no prueba la disponibilidad de precios intradía ni descarta filtraciones en otros deportes.')
end()
page('DEPORTES    /    SESGOS','Los 38 partidos que cambiaron el saldo','H18, H28–H30, H43–H44    /    Auditoría 4C, hojas Familia y Puente 2025')
para('Diecinueve parejas de partidos repetían equipos, localía y marcador en días consecutivos. Aceptar un día de diferencia hacía ambiguo el enlace con la cuota. Exigir la fecha exacta recuperó los 38 partidos. Además, se difirió la incorporación del resultado de los encuentros suspendidos.')
table(['MLB 2025|Muestra inicial|Fechas corregidas|Serie completa','Partidos|2.392|2.392|2.430','Elo · ROI|+6,08 %|+6,08 %|+5,27 %','Bayes · ROI|+1,25 %|+1,19 %|−0,05 %','Bayes · saldo|+8,349|+7,759|−0,321'],[123,125,147,127])
para('El filtro exigía un valor estimado superior al 15 %, con una unidad por selección y gasto de 0,01. Bayes seleccionó ocho de los 38 partidos recuperados. Las ocho pérdidas restaron 8,08 unidades. No se puede inferir de ese subgrupo una pauta para otros partidos.')
head('El efecto de escoger el mejor ensayo')
para('Sobre la muestra inicial se reconstruyeron 68 variantes, con 17 parejas de serie y modelo y cuatro filtros. Para Elo, el valor p unilateral aislado de 0,0471 pasó a 0,5940 al comparar el máximo estandarizado con 30.000 réplicas semanales. Con bloques de dos semanas dio 0,6913. Esos valores corresponden a la búsqueda inicial, no al retorno corregido.')
table(['Ventana retrospectiva|Elo, factor 20|Bayes, pseudocuenta 1','2023|−6,24 %|−0,98 %','2024|−10,93 %|−5,32 %','2025|+5,27 %|−0,05 %','2026|−8,20 %|−2,01 %'],[183,132,207])
para('En 2023 solo el 54,36 % de los partidos tuvo cuota comparable. Las ventanas comparten antecedentes y el operador cambió en 2026. No sumar los rendimientos de las filas como si fueran independientes.')
end()
page('FINANZAS    /    RIESGO','Cuándo deja de alcanzar el dinero','H32–H34, H45–H46    /    4D Historia, Simulación y Estrés')
para('Para cada serie se partió de 100 unidades. La apuesta fija se detiene cuando el saldo no financia toda la jornada. Kelly fraccionado ajusta el monto al capital y permite fracciones arbitrariamente pequeñas. El cálculo por fecha de liquidación puede subestimar las necesidades de efectivo mientras haya posiciones abiertas.')
table(['Serie con Elo|Final fijo|Final Kelly|Caída fija|Caída Kelly','MLB 2024|35,28|50,65|69,47 %|54,81 %','MLB 2025|135,82|137,92|15,67 %|17,26 %','MLB 2026|51,37|59,60|50,98 %|42,82 %','NBA 2025/26|0,18|21,42|99,83 %|80,84 %'],[138,95,96,94,99])
head('Dos formas de confundir riesgo y rentabilidad')
para('El registro NBA contiene 845 selecciones, pero solo se financiaron 665 con monto fijo. Al terminar la fecha activa número 131 quedaban 0,18 unidades. Publicar el saldo de las 845 señales como una trayectoria realizable con 100 unidades implicaría crédito adicional.')
para('En MLB 2025 la caída desde el máximo anterior fue mayor con Kelly que con la unidad fija. En el escenario combinado de estrés, los saldos finales bajaron a 95,28 y 102,43 respectivamente. El escenario reunió gasto del 3 %, reducción del 5 % de la ganancia por acierto, tasa del 25 % sobre beneficio positivo y reducción de tres puntos en la probabilidad usada para dimensionar.')
head('Qué mide la cola de pérdidas')
para('En MLB 2026, con bloques de cinco jornadas y monto fijo, la frontera del peor 5 % de pérdidas fue de 92,78 unidades. Dentro de esa cola la pérdida media fue de 96,30. Son VaR y CVaR del 95 % sobre pérdida final, distintos de la caída máxima durante la temporada.')
para('Las 330.000 trayectorias deportivas se obtuvieron remuestreando bloques de 1, 5 y 10 fechas en once series. Los dos métodos comparten trayectorias. Las probabilidades simuladas dependen del historial reutilizado y no pronostican el próximo año.')
end()
page('DICTAMEN    /    4E','Las seis afirmaciones que se descartan','Matriz 4E    /    H41–H46    /    Cada corrección tiene un alcance concreto')
para('Las 46 entradas se clasificaron por su uso editorial. A contiene nueve derivaciones matemáticas. B recoge once observaciones empíricas. C reúne catorce escenarios. En D quedan seis cuestiones abiertas. Las seis entradas E tienen un contraejemplo o una contradicción verificable.')
table(['ID|Afirmación descartada|Corrección para el manuscrito']+[[r[0],r[3],r[4]] for r in h if r[1]=='E'],[48,216,258])
head('Cómo evitar una conclusión más fuerte que la prueba')
para('El contraejemplo basta para descartar una afirmación universal, como que Kelly reduzca siempre la caída. Para afirmar que uno de los dos métodos es superior en promedio haría falta definir antes la población, los costos, el horizonte y la medida de riesgo.')
para('En el manuscrito, colocar la afirmación y su corrección en el mismo pasaje. Si se presenta como ejercicio, incluir la solución inmediatamente después. Evitar titulares que conviertan una premisa falsa en una promesa de portada.')
end()
page('LÍMITES    /    VERSIONES','Qué permanece abierto','H35–H40    /    Registro de excepciones científicas')
table(['ID|Pregunta o hipótesis|Qué se necesita']+[[r[0],r[3],r[4]] for r in h if r[1]=='D'],[46,216,260])
head('Límites transversales')
para('El proyecto combinó registros públicos, precios de terceros y modelos propios. Una etiqueta histórica de operador no acredita por sí sola que todos los precios fueran contratables. Las ausencias de cuotas pueden concentrarse en partidos distintos de los observados. Los métodos tampoco reconstruyen todos los impuestos y gastos individuales.')
para('La separación temporal permite evaluar predicciones con resultados posteriores al ajuste. Los datos históricos ya existían cuando se planificaron las réplicas. Una confirmación prospectiva exigiría registrar reglas, fuentes, fecha de corte y criterio de éxito antes de recibir resultados nuevos.')
head('Precedencia documental')
para('Aplicar las cifras corregidas de 4A a la base. Usar 4B para el cambio de operador, 4C para la cobertura de MLB 2025 y 4D para los saldos con restricciones de capital. Si aparece evidencia nueva, fechar una revisión y registrar qué afirmación cambia. Conservar los expedientes anteriores.')
end()
form=[list(r) for r in form]
for j,s in {0:'n_i / N',3:'p*(i) = min[1, max para j ≤ i de (m−j+1) p(j)]',6:'VE = Σ p(i) G(i) − C',13:'p(i) = (1/o(i)) / Σ (1/o(j))',15:'R nuevo = R anterior + K (resultado − expectativa)',17:'max sobre i de ROI(i) / EE(i)',18:'max sobre t de [1 − capital(t) / máximo hasta t]',19:'min[0,01 • max(0 • (p o − 1 − c) / (4 (o − 1 − c)))]'}.items():form[j][1]=s
form[19][1]='min[1 %; max(0; (p o − 1 − c) / (4 (o − 1 − c)))]'
for i,(title,part) in enumerate([('Del sorteo al valor esperado',form[:11]),('Del precio al riesgo de pérdida',form[11:])]):
 page('FÓRMULAS    /    '+str(i+1)+' DE 2',title,'Repertorio de 21 expresiones    /    Los códigos H remiten al dictamen 4E')
 table([['Concepto','Expresión','Condición y referencia']]+[[a,b,d+'  '+e] for a,b,d,e in part],[122,189,211])
 if not i:para('N es el total elegible. En Holm, m es el número de pruebas y p(j) el valor p ordenado. O y E son recuentos observados y esperados. En el canje, E representa el efectivo medio inicial. Al calcular el retorno de una jugada gratuita, evitar sumarla de nuevo a su valor nominal.')
 else:para('En las cuotas, o es el precio decimal que incluye la devolución y c es el gasto por unidad. En Kelly se usa la probabilidad estimada p. EE es el error estándar. Para VaR y CVaR se ordenan las pérdidas de mayor a menor y se usa el mismo conjunto de resultados extremos.')
 end()
page('REFERENCIAS','Fuentes documentales y métodos','Registro de enlaces y archivos    /    Fuentes-4F.xlsx')
table(['Clave|Documento o colección|Localización en el expediente',
'S1|Texas Lottery. Históricos Pick 3 y Daily 4. Figuras 16 TAC 401.307 y 401.316.|3A Fuentes y 3C fuentes',
'S2|Massachusetts Office of the Inspector General. Revisión de Cash WinFall dirigida a Steven Grossman, 27 de julio de 2012.|WinFall.pdf, pp. 3–5 y 9–10',
'S3|SELAE. Acuerdo 15/2012 del 28 de septiembre y escrutinios de La Primitiva 2025 y enero de 2026.|3F España y SELAE.pdf',
'S4|Coljuegos. Acuerdo 2 del 28 de abril de 2025, artículos 2.3.4 y 2.5.1. Ministério da Fazenda, Brasil, Loterias.|3F Fuentes, acuerdo y br6',
'S5|Texas Lottery, Mega Millions, FDJ, LOTTO.de, Lotería Nacional de México y Baloto. Fichas de juego.|3D Fichas y Fuentes',
'S6|Loteka, La Primera y LEIDSA. Fichas comerciales. Loterías Dominicanas como referencia secundaria.|3F RD y Fuentes',
'S7|DGII, IRS, BOE y legislación tributaria citada para cada caso. Verificar fecha y residencia.|3F Fiscalidad y Fuentes',
'S8|MLB Stats API. Temporadas regulares de 2022 a 2026. Fixture Download. Calendarios NBA en UTC.|4B y 4C, datos de entrada',
'S9|Football-Data. Divisiones E0 y SP1, resultados y cuotas desde 2023/24 hasta 2025/26.|3E y 4B, CSV por liga',
'S10|archangel0x01. Archivos de béisbol y baloncesto publicados en Kaggle. Fuente secundaria de precios.|3F, 4B y 4C, extractos'],[47,302,173])
para('Referencias metodológicas para edición. Holm, S. (1979), “A Simple Sequentially Rejective Multiple Test Procedure”, Scandinavian Journal of Statistics, 6, 65–70. Dixon, M. J. y Coles, S. G. (1997), “Modelling Association Football Scores and Inefficiencies in the Football Betting Market”, Applied Statistics, 46, 265–280. La implementación de fútbol es una adaptación simplificada.')
end()
page('EDICIÓN    /    FASE 5','Propuesta de recorrido del lector','Guía de redacción    /    Los títulos y el orden son provisionales')
para('Abrir con el 8 de febrero de 2010. Mostrar el mismo boleto antes y después de la redistribución, con el cambio de 4.000 a 22.096 USD por cinco aciertos. Preguntar al lector qué dato faltaba antes de comprar. Volver a esa pregunta al introducir el número de ganadores.')
table(['Parte sugerida|Pregunta del lector|Prueba o recurso','I. La espera|¿Qué significa que un número lleve tiempo sin salir?|Mapa de Texas y espera geométrica. H10–H13.','II. El precio|¿Qué compro cuando pago una jugada?|Cobertura exacta, palé y canje. H01, H07–H08.','III. El reparto|¿Cuándo cambia el valor de un premio?|Selbee, cuadro de 2010 y escenarios. H09, H21–H23.','IV. El pronóstico|¿Qué ocurre si acierto más partidos?|Precios y pérdidas logarítmicas. H16–H17.','V. La prueba|¿Por qué desapareció una ganancia?|Los 38 partidos y las 68 variantes. H28–H31.','VI. El capital|¿Puedo terminar la temporada?|Curvas de saldo, caídas y pérdidas extremas. H32–H34.'],[120,180,222])
head('Criterios de redacción')
para('Cada capítulo debe declarar qué se observa, cómo se calcula, qué puede fallar y qué cambia la conclusión. Presentar el ejemplo numérico antes de la fórmula. En cada figura indicar moneda, denominador, período y si describe datos reales o simulados.')
para('Atribuir las entrevistas al expediente que las recoge. Verificar licencias y enlaces de terceros antes de publicar. Redibujar los gráficos a partir de los datos. Evitar promesas de ganancias y separar cualquier ejemplo fiscal de una recomendación profesional.')
end()
page('ACTA    /    13 DIC 2026','Cierre de la fase científica','El código del azar    /    Acta interna 4F    /    Versión 1.0')
head('Obra de Autor')
para('Queda cerrada la fase 4 de investigación y validación interna de El código del azar, con corte documental al 13 de diciembre de 2026. La fase 5 de redacción queda habilitada. Este acto registra una decisión editorial del proyecto y no acredita revisión externa por pares.')
head('Material que pasa a redacción')
table(['Nivel|Entradas|Tratamiento','A · Matemático|9|Demostrar bajo supuestos explícitos.','B · Empírico|11|Citar período, población y fuente.','C · Condicional|14|Identificar siempre el escenario.','D · Abierto|6|Reservar la conclusión.','E · Descartado|6|Eliminar o refutar con evidencia.'],[156,83,283])
para('El expediente de referencia incluye el informe maestro, la matriz 4E de 46 dictámenes, el inventario de 21 fórmulas y 12 recursos editoriales, el registro de fuentes y los controles de integridad. Los 34 enunciados de A a C pueden desarrollarse con su alcance correspondiente.')
head('Conclusión que se autoriza a desarrollar')
para('Las reglas de reparto, los precios y los costos pueden cambiar el valor esperado sin alterar la probabilidad de acertar. En las muestras estudiadas, los resultados favorables aislados no demostraron una ventaja rentable y sostenible. Un saldo medio positivo puede coexistir con pérdidas severas.')
head('Condiciones de actualización')
para('Las seis cuestiones abiertas se conservan en la página 12 y en H35–H40. No bloquean la redacción. Todo cambio de clasificación requerirá evidencia identificable y una nueva versión fechada. El registro conserva el expediente anterior como referencia histórica.')
end()
c.save();D.save('Informe-4F.docx')
pdf=fitz.open('Informe-4F.pdf');assert len(pdf)==17
act=fitz.open();act.insert_pdf(pdf,from_page=16,to_page=16);act.save('Acta-4F.pdf')
shutil.copy(base/'Matriz-4E.xlsx','Matriz-4E.xlsx')
