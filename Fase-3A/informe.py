from calculo import *
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as pm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
for f,t in zip('RBS',['Sans-Regular','Sans-Bold','Serif-Bold']):pm.registerFont(TTFont(f,'/usr/share/fonts/truetype/liberation/Liberation'+t+'.ttf'))
c=Canvas('Informe-3A.pdf',pagesize=(660,870),initialFontName='R');c.setTitle('El código del azar • Texas | Estadística descriptiva');c.setAuthor('Autor')
ink='#132F40';green='#006965';orange='#AB481D';light='#E9F4F1';num=0
def txt(x,y,s,z=11,f='R',col=ink,al=0):
 s=str(s);c.setFillColor(HexColor(col));c.setFont(f,z);[c.drawString,c.drawCentredString,c.drawRightString][al](x,y,s)
def box(x,y,w,h,col):
 c.setFillColor(HexColor(col));c.rect(x,y,w,h,fill=1,stroke=0)
def par(y,s,z=12):
 for a in simpleSplit(s,'R',z,566):txt(46,y,a,z);y-=z+5
 assert y>=35,(num,y)
 return y
def page(t,deck):
 global num
 if num:c.showPage()
 num+=1;box(0,860,660,10,green);txt(46,819,'EL CÓDIGO DEL AZAR     /     LABORATORIO  3A',10,'B',green);txt(614,819,'TEXAS     •     12 DIC 2026',10,'B',green,2)
 txt(46,770,t,min(32,568/pm.stringWidth(t,'S',1)),'S');par(738,deck)
 box(46,46,568,1,'#CCDCD9');txt(46,26,'Autor     /     TEXAS LOTTERY     •     FASE 2, FUENTES A',9,'B',green);txt(609,26,'%02d'%num,10,'B',green,2)
def section(y,s):txt(46,y,s,16,'B',green)
def table(y,head,lines,ws,h=25):
 for i,r in enumerate([head]+lines):
  box(46,y-h,568,h,ink if not i else light if i%2 else '#F6F8F8')
  x=46
  for j,(s,w) in enumerate(zip(r,ws)):
   assert pm.stringWidth(str(s),'B',10.5)<w-12,(s,w)
   txt(x+w-9 if j else x+9,y-h*.5-4,s,10.5,'B' if not i or not j else 'R','#ffffff' if not i else ink,2 if j else 0);x+=w
  y-=h
 return y
def n(a):return f'{a:,}'.replace(',','.')
def pc(a):return ('%.2f'%(a*100)).replace('.',',')+' %'
def d(a):return ('%.3f'%a).replace('.',',')
page('Dos maneras de repetir un número','En 46.716 sorteos de Texas, repetir un dígito dentro del código fue común. Ver el código entero dos veces seguidas en el mismo horario fue mucho menos frecuente.')
for j,(label,value,detail) in enumerate([('SORTEOS','46.716','8 series por horario'),('DÍGITOS','160.476','3 o 4 por resultado'),('PARES VECINOS','46.708','Sin mezclar horarios')]):
 x=46+j*192;box(x,588,184,98,light);txt(x+12,664,label,10,'B',green);txt(x+12,627,value,30,'S');txt(x+12,602,detail,10)
section(551,'Dentro del sorteo y entre sorteos')
table(534,['Medida','Pick 3','Daily 4'],[['Sorteos observados','26.388','20.328'],['Al menos un dígito repetido',pc(7332/26388),pc(10011/20328)],['Códigos distintos','1.000 de 1.000','8.724 de 10.000'],['Código idéntico al anterior','36 de 26.384','1 de 20.324'],['Mismo dígito en la misma posición',pc(7981/79152),pc(8174/81296)]],[292,138,138],28)
par(342,'En 707 se repite el 7 dentro del código. Para contar una repetición inmediata de 707, el resultado anterior del mismo turno también tendría que ser 707. En cambio, 707 seguido de 709 conserva dos posiciones y cambia la tercera.')
section(256,'Qué significa comparar horarios')
par(228,'El registro nocturno de Pick 3 empieza en 1993. Los horarios de mañana y tarde se incorporan en 2013. Los totales históricos dan más peso a las series largas. Para comparar posiciones en igualdad de cobertura usamos desde el 9 de septiembre de 2013 hasta el 12 de diciembre de 2026, con 4.152 sorteos por serie.')
par(122,'Las frecuencias observadas describen esta muestra. Por sí solas no indican qué número saldrá después ni prueban que un juego tenga un sesgo.',11.5)
page('Qué se contó y con qué frecuencia','Se incluyen los dígitos principales en el orden publicado. Los complementos, entre ellos Fireball, quedan fuera. Cada dígito repetido dentro del mismo código cuenta una vez por posición.')
section(673,'Cobertura por franja')
table(656,['Juego y horario','Primer sorteo','Sorteos','Dígitos','Distintos¹'],[[g+' · '+t,d,n(N),n(K),n(u)] for g,t,d,e,N,K,u,_ in sheets['Cobertura']],[186,116,89,81,96],23)
par(429,'¹ Códigos distintos dentro de cada franja. Un mismo código puede figurar en varias franjas.',10.5)
section(386,'Frecuencia de cada dígito en todas las posiciones')
v=[[r[5] for r in sheets['Frecuencias'] if r[0]==g and r[1]=='Global' and r[3]=='Todas'] for g in games]
table(367,['Dígito','Pick 3 · N','Pick 3 · %','Daily 4 · N','Daily 4 · %'],[[j,n(v[0][j]),pc(v[0][j]/79164),n(v[1][j]),pc(v[1][j]/81312)] for j in range(10)],[86,120,120,121,121],22)
par(100,'Las proporciones usan 79.164 dígitos de Pick 3 y 81.312 de Daily 4. Cada uno de los diez dígitos representa entre el 9,86 % y el 10,18 % de las observaciones de su juego.',11)
def shade(v,lim):
 t=min(1,abs(v-.10)/lim);a=[249,247,236];b=[10,112,125] if v<.10 else [184,74,29]
 return '#'+''.join('%02x'%round(i*(1-t)+j*t) for i,j in zip(a,b)),('#ffffff' if t>.66 else ink)
def legend(y,lim):
 txt(46,y,'Porcentaje',10,'B')
 for i in range(5):
  a=.1+(i-2)*lim/2;bg,fg=shade(a,lim);box(154+i*92,y-8,92,23,bg);txt(200+i*92,y,pc(a),10,'B',fg,1)
def matrix(y,labels,arr,lim,h,z=9):
 for j in range(10):txt(177+j*46,y+5,j,10,'B',green,1)
 for i,(a,row) in enumerate(zip(labels,arr)):
  box(46,y-h+1,107,h-1,light);txt(52,y-h*.5-3,a,z,'B')
  for j,v in enumerate(row):
   bg,fg=shade(v,lim);box(154+j*46,y-h+1,45,h-1,bg);txt(176.5+j*46,y-h*.5-3,('%.2f'%(100*v)).replace('.',','),z,'R',fg,1)
  y-=h
 return y
for g in games:
 page(g+' por posición y horario','Las columnas representan los dígitos del 0 al 9. Cada celda muestra el porcentaje de veces que salió el dígito en esa posición durante el periodo común de los ocho históricos.')
 legend(667,.012);section(616,'Periodo común    /    09.09.2013 – 12.12.2026')
 keys=[(g,t,j) for t in turns for j in range(1,int(g[-1])+1)]
 y=matrix(579,[ts[t]+' · P'+str(j) for _,t,j in keys],[heat[k] for k in keys],.012,25)
 par(y-26,'P1 es la posición izquierda. Cada fila reúne 4.152 sorteos y suma el 100 % antes de redondear. El color se centra en el 10 %, la referencia de reparto uniforme entre diez dígitos.',11.4)
 par(y-93,'Las dos páginas comparten escala. Los tonos azules indican una proporción inferior al 10 % y los naranjas una superior. El color representa magnitud, sin evaluar significación.',11.4)
for g in games:
 page('Historia anual de '+g,'Porcentaje de cada dígito entre todas las posiciones del año. La primera columna indica el año y el número de sorteos. El peso de cada horario cambia cuando se incorpora una nueva franja.')
 legend(666,.03)
 yy=sorted(y for game,y in years if game==g);arr=[years[g,y] for y in yy]
 matrix(620,[y+'  /  '+n(int(sum(v)//int(g[-1]))) for y,v in zip(yy,arr)],[v/sum(v) for v in arr],.03,14 if g=='Pick 3' else 23,8.5 if g=='Pick 3' else 9)
 par(118,'El primer año y 2026 son parciales. La variación entre años también depende del tamaño de cada muestra. La hoja Anual permite separar las cuatro franjas y consultar los recuentos sin redondear.',11.3)
page('Cuánto tarda en repetirse un dígito','Un intervalo mide los pasos desde una aparición hasta la siguiente para el mismo dígito, posición, juego y horario. Si aparece el lunes y vuelve el martes en sorteos sucesivos, la distancia es 1.')
section(676,'Distribución de los 160.196 intervalos cerrados')
a,b=[np.array([r[-1] for r in sheets['Distancias'] if r[0]==g]) for g in games]
table(655,['Medida en sorteos','Pick 3','Daily 4'],[['Intervalos',n(len(a)),n(len(b))]]+[[name,d(va),d(vb)] for name,va,vb in zip(['Media','Varianza','Desviación estándar','Mediana','Percentil 90','Máximo'],stat(a),stat(b))],[288,140,140],23)
pairs=[[r for r in sheets['Brechas'] if r[0]==g] for g in games]
def pct(x):return '< 0,01 %' if 0<x<.0001 else pc(x)
table(444,['Distancia','Pick 3 · N','Pick 3 · %','Daily 4 · N','Daily 4 · %'],[[r[1],n(r[2]),pct(r[-1]),n(s[2]),pct(s[-1])] for r,s in zip(*pairs)],[112,114,114,114,114],22)
section(210,'La diferencia entre 7 y 10')
par(184,'En ambos juegos, al menos la mitad de los intervalos se cerró en siete sorteos o menos. Las esperas largas elevan la media hasta casi diez. En cada juego hubo un solo intervalo de más de cien pasos. El máximo de una racha de apariciones seguidas fue de cinco en ambos juegos.',11.5)
par(104,'Se excluyen los extremos incompletos al inicio y al final. En Códigos, los intervalos del resultado completo solo se calculan si hay dos o más apariciones. Un dato vacío no equivale a cero.',11)
page('Repeticiones y secuencias','Para describir la forma de cada resultado contamos cuántas veces aparece cada dígito. Los grupos no dependen de su ubicación. Tanto 112 como 121 tienen el patrón 2 + 1.')
section(675,'Cuántos dígitos se repiten dentro del código')
r=[]
for g in games:
 for pat,cnt in sorted(distribution[g].items(),key=lambda t:-t[1]):r.append([g,pat,n(cnt),pc(cnt/results[g][0])])
table(655,['Juego','Patrón','Sorteos','Proporción'],r,[123,190,125,130],25)
section(393,'Escaleras de principio a fin')
table(373,['Tipo','Pick 3','Daily 4'],[['Ascendente, paso +1','215','18'],['Descendente, paso −1','219','22'],['Todos iguales','256','19']],[288,140,140],25)
par(247,'Una escalera ocupa el código entero. Por ejemplo, 012 y 6543 cumplen la definición. El cambio de 9 a 0 no cuenta como paso ascendente. La fila de dígitos iguales ya está incluida en los patrones de arriba.')
section(163,'Entre sorteos consecutivos del mismo turno')
par(137,'Pick 3 registró 36 repeticiones completas en 26.384 pares vecinos. Daily 4 registró una en 20.324. La hoja Consecutivos permite revisar todas las fechas. El número de códigos posibles difiere por un factor de diez entre ambos juegos.',11.5)
page('Qué dígito vino después','Cada fila identifica el dígito de origen y cada columna el dígito siguiente en la misma posición y horario. Se agrupan los recuentos de toda la historia de cada juego antes de calcular porcentajes.')
legend(664,.01)
for g,y in zip(games,[615,338]):
 section(y,g+'    /    '+n(results[g][6])+' pares de posición')
 matrix(y-32,[str(i)+'  →' for i in range(10)],trans[g],.01,20)
par(85,'La diagonal reúne repeticiones del mismo dígito. Las filas suman 100 % antes de redondear. En la hoja Transiciones se pueden consultar los recuentos y denominadores por horario y posición.',10.5)
page('Cómo se distribuyen las sumas','Los códigos son etiquetas. Para resumirlos medimos tanto los dígitos individuales como su suma. Por ejemplo, el código 035 aporta tres dígitos y una suma de 8.')
section(671,'Estadísticos poblacionales del periodo observado')
table(651,['Variable','N','Media','Varianza','Desv. estándar'],[[g+' · '+lab,n(results[g][j]),*map(d,results[g][i:i+3])] for g in games for lab,i,j in [('dígito',7,1),('suma',10,0)]],[164,94,90,100,120],28)
for g,y in zip(games,[338,139]):
 section(y+132,g+'   /   porcentaje de sorteos por suma')
 vals=sums[g]/sum(sums[g]);w=526/len(vals)
 for j in [0,4,8]:
  box(86,y+12*j,526,.6,'#C8D9D7');txt(78,y+12*j-3,str(j)+' %',9,'R',ink,2)
 for j,v in enumerate(vals):
  box(86+w*j,y,w-2,v*1200,green if g=='Pick 3' else orange)
  if j%3==0:txt(86+w*(j+.5),y-15,j,9,'R',ink,1)
par(93,'Las sumas centrales admiten más combinaciones que los extremos. En Pick 3, solo 000 suma cero. La suma 1 ya se puede conseguir con 001, 010 o 100. Cada barra representa una suma entera.',11)
page('Guía de lectura y comprobación','El análisis cubre las ocho series oficiales de Texas Lottery capturadas en la fase 1. El archivo más antiguo comienza el 25 de octubre de 1993. El último sorteo observado es del 12 de diciembre de 2026.')
for y,t,s in [(669,'01    Denominadores','La frecuencia relativa es el recuento dividido entre el total de la serie elegida. En Todas el total es el número de sorteos multiplicado por tres o cuatro. En los patrones y las sumas se divide entre sorteos. En las transiciones se divide entre las salidas del dígito de origen.'),(544,'02    Medidas','La media es la suma de los valores dividida entre N. La varianza poblacional promedia las diferencias cuadráticas respecto de esa media, también con divisor N. La desviación estándar es la raíz de la varianza. El percentil 90 usa interpolación lineal. Las medias de intervalos agrupan las distancias individuales.'),(419,'03    Reproducción','Los ocho CSV conservan el nombre original y se cotejan con sus huellas SHA-256. Se verifican fechas, longitud de códigos y orden cronológico. El Excel ofrece 18 hojas de detalle más un índice. Las filas de Datos se contrastaron con la vista base de la fase 2. Consultar LEEME.txt para repetir los cálculos.'),(294,'04    Exclusiones','Se analizan únicamente las posiciones principales. El indicador auxiliar Y/N pendiente de documentación en abril de 2011 no interviene en los cálculos. Se conservan los códigos con cero inicial. La fecha de un sorteo no une franjas distintas y el intervalo en pasos puede diferir de los días naturales.'),(169,'05    Alcance','Esta fase describe las observaciones. Para evaluar si las diferencias exceden lo esperable por azar habrá que definir hipótesis, controlar las comparaciones múltiples y utilizar datos de confirmación independientes. Las cifras de espera no son plazos para un resultado futuro.')]:
 section(y,t);par(y-25,s,11.5)
c.save()
