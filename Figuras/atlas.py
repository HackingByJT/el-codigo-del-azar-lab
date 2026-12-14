from pathlib import Path
import csv, math, openpyxl
def book(k):return openpyxl.load_workbook('../Fase-'+k+'/Laboratorio-'+k+'.xlsx',read_only=True,data_only=True)
w=book('4D')
from collections import defaultdict, Counter
import numpy as np, matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime
from scipy.stats import binom
plt.rcParams.update({'font.size':8.6,'axes.spines.right':False,'axes.spines.top':False,'axes.grid':True,'grid.color':'.86','axes.axisbelow':True})
folder=Path('fig5i');folder.mkdir(exist_ok=True)
add=defaultdict(list);atlas=[];pics=[]
def fig():
 return plt.subplots(figsize=(5,2.33),layout='constrained')
def save(f):
 name=str(folder/(str(len(pics))+'.png'));f.savefig(name,dpi=275);plt.close(f);pics.append(name);return '^'+name
def Q(x,k=2):return f'{x:,.{k}f}'.replace(',','_').replace('.',',').replace('_','.')
def P(x):return Q(100*x)+' %'
def tab(lines):return '!'+'/'.join('|'.join(str(v) for v in line) for line in lines)
def page(tag,title,*pars):return '\n'.join((tag,title,*pars))
def ad(i,*a):add[i].append(page(*a))
def bars(labels,values,unit):
 f,ax=fig();ax.grid(axis='x');ax.grid(axis='y',visible=False);ax.barh(labels,values,color='.32');ax.invert_yaxis();ax.set_xlabel(unit);ax.axvline(0,color='k',lw=.7);return save(f)
def curve(xs,ys,xname,yname):
 f,ax=fig();ax.plot(xs,ys,color='.15');ax.set(xlabel=xname,ylabel=yname);return save(f)
tx={}
for game,n in [('pick3',3),('daily4',4)]:
 for hor,lab in [('morning','mañana'),('day','mediodía'),('evening','tarde'),('night','noche')]:
  raw=list(csv.reader(open('../Fase-3A/datos/'+game+hor+'.csv')))
  name=('Pick 3' if n==3 else 'Daily 4')+' · '+lab
  dates=[datetime(int(r[3]),int(r[1]),int(r[2])) for r in raw]
  assert dates==sorted(dates)
  z=np.array([list(map(int,r[4:4+n])) for r in raw]);N=len(z);tx[name]=(dates,z)
  mat=np.array([np.bincount(c,minlength=10) for c in z.T])
  f,ax=fig();ax.grid(False);ax.imshow(mat/N*100,cmap='Greys',vmin=7,vmax=13,aspect='auto')
  for (u,v),num in np.ndenumerate(mat):ax.text(v,u,str(num),ha='center',va='center',color='white' if num/N>.102 else 'k',size=8)
  ax.set(xticks=range(10),yticks=range(n),yticklabels=['Pos. '+str(j+1) for j in range(n)],xlabel='Dígito extraído')
  j,k=np.unravel_index(mat.argmax(),mat.shape);cnt=mat[j,k];allcode=''.join(map(str,mat.argmax(axis=1)));hits=int((z==mat.argmax(axis=1)).all(axis=1).sum())
  pairs=int((z[1:]==z[:-1]).all(axis=1).sum())
  atlas.append(page('Atlas A    /    Texas Lottery',name,save(f),f'Cada fila suma {Q(N,0)} sorteos. El {k} en la posición {j+1} aparece {cnt} veces, un {P(cnt/N)}. Si reunimos los máximos de cada fila, obtenemos {allcode}. El archivo contiene {hits} apariciones de ese código completo.',f'En los {Q(N-1,0)} pares sucesivos de este horario hubo {pairs} repeticiones exactas. Bajo uniformidad e independencia la media teórica sería {Q((N-1)/10**n)}.','~'+raw[0][0]+' • '+dates[0].strftime('%d/%m/%Y')+' – '+dates[-1].strftime('%d/%m/%Y')+'. Recuentos de 3A. Tono más oscuro para mayor frecuencia relativa. Escala común de 7 a 13 %. En empates se usa el dígito menor.'))
assert sum(len(z) for d,z in tx.values())==46716
cash=list(w['WinFall'].values)[1:]
for i,v in enumerate(cash[::4]):
 vol=v[0];pr=1-(1-1/9366819)**vol
 vals=cash[i*4:i*4+4]
 atlas.append(page('Atlas B    /    Cash WinFall',Q(vol,0)+' boletos en total',f'El grupo representa el {P(200000/vol)} de las jugadas. Si los códigos se eligen al azar con reemplazo, la probabilidad de que alguien acierte los seis números es del {P(pr)}.',tab([['Gasto unitario','Tasa','Media ajustada']]+[[Q(a[1]),P(a[2]),Q(a[12])] for a in vals]),f'Sin gastos, el saldo mediano de las réplicas fue de {Q(v[5])} dólares. El {P(v[6])} terminó en pérdida. En el {P(v[7])} la pérdida alcanzó al menos 200.000 dólares.','*Pregunta para comparar escenarios',['¿Puede una compra perder la mitad de su costo aunque sea favorable en promedio? Compara las dos probabilidades de este recuadro.','Compara el segundo y el tercer renglón. Mantienen el mismo gasto por boleto. La diferencia permite aislar la tasa sobre los resultados positivos.','Busca dónde cambió el signo de la primera fila respecto a la ficha anterior. La participación del grupo en el total vendido también cambió.','¿Cuánto del fondo correspondería al grupo si se repartiera por igual entre todos los boletos vendidos? Ese reparto imaginario es útil como referencia, aunque el juego paga por aciertos.','Compara la mediana con la primera media. Cuando hay una pequeña posibilidad de cobrar un premio enorme, un resultado típico y el promedio pueden quedar bastante separados.'][i],'~4D, WinFall • 100.000 sorteos por volumen, 200.000 boletos de 2 USD del grupo. Tasa sobre beneficio positivo. Fondo de 2.443.383 USD. Mediana y frecuencias empíricas, medias ponderadas por escenarios.'))
ft={}
for code,liga in [('E0','Premier'),('SP1','LaLiga')]:
 rowsf=list(csv.DictReader(open('../Fase-4B/datos/'+code+'2526.csv',encoding='utf-8-sig')))
 odds=np.array([[float(a['B365'+k]) for k in 'HDA'] for a in rowsf]);probs=1/odds;probs/=probs.sum(axis=1,keepdims=True);obs=np.array([[r['FTR']==k for k in 'HDA'] for r in rowsf],int)
 assert len(obs)==380 and obs.sum()==380
 ft[code]=rowsf,odds,probs,obs
 for j,label in enumerate(['victoria local','empate','victoria visitante']):
  order=np.argsort(probs[:,j],kind='stable');grp=np.split(order,5)
  preds=np.array([probs[u,j].mean() for u in grp]);freq=np.array([obs[u,j].mean() for u in grp]);sd=1.96;den=1+sd**2/76
  center=(freq+sd**2/152)/den;delta=sd*np.sqrt(freq*(1-freq)/76+sd**2/(4*76**2))/den
  f,ax=fig();ax.errorbar(np.arange(1,6)+.06,100*freq,yerr=100*np.array([freq-center+delta,center+delta-freq]),fmt='ko',capsize=3,label='Observado e intervalo')
  ax.plot(np.arange(1,6)-.06,100*preds,'ks',mfc='white',label='Pronóstico medio')
  ax.set(xticks=range(1,6),xlabel='Grupos de 76 partidos, de menor a mayor previsión',ylabel='Porcentaje');ax.legend(ncol=2,loc='lower center',bbox_to_anchor=(.5,1),fontsize=7.6)
  l=np.argmax(abs(freq-preds))
  atlas.append(page('Atlas C    /    Fútbol 2025–26',liga+' · '+label,save(f),f'En los 380 partidos se registraron {obs[:,j].sum()} casos. La suma de las probabilidades normalizadas fue de {Q(probs[:,j].sum())} casos esperados.',f'La mayor separación de estas cinco franjas aparece en el grupo {l+1}. Se estimó un {P(preds[l])} y se observó un {P(freq[l])}. El intervalo de Wilson para la frecuencia va de {P(center[l]-delta[l])} a {P(center[l]+delta[l])}.','~Football-Data, cuotas previas de Bet365. Intervalos orientativos del 95 % por grupo bajo un modelo binomial simple. Cada gráfico reordena los partidos según el desenlace estudiado.'))
history=list(w['Historia'].values)[1:];daily=list(w['Jornadas'].values)[1:]
for hst in history:
 serie,mod=hst[:2];d0=[u for u in daily if u[:2]==hst[:2]];fix=np.r_[100,[u[6] for u in d0]];kel=np.r_[100,[u[7] for u in d0]]
 assert abs(fix[-1]-hst[6])<1e-6
 fall=1-fix/np.maximum.accumulate(fix);low=int(np.argmax(fall));hi=int(np.argmax(fix[:low+1]));assert abs(fall[low]-hst[7])<1e-7
 f,ax=fig();ax.plot(fix,'k-',lw=1,label='Monto fijo');ax.plot(kel,'k--',lw=1,label='Kelly fraccionado');ax.scatter([hi,low],[fix[hi],fix[low]],s=18,color='k');ax.set(xlabel='Fecha activa en orden de liquidación',ylabel='Unidades');ax.legend(loc='lower center',bbox_to_anchor=(.5,1),ncol=2,fontsize=8)
 atlas.append(page('Atlas D    /    Capacidad financiera',serie+' · '+mod,save(f),tab([['Regla','Cierre','Caída máxima'],['Fija',Q(fix[-1]),P(hst[7])],['Fraccionada',Q(kel[-1]),P(hst[10])]]),f'Los puntos marcan la peor caída de la cuenta fija. Pasó de {Q(fix[hi])} en la fecha {hi} a {Q(fix[low])} en la {low}. Se financiaron {hst[13]} de {hst[2]} selecciones. La racha más larga de saldos diarios negativos en el registro íntegro fue de {hst[8]} fechas.','~Laboratorio 4D • '+d0[0][2]+' a '+d0[-1][2]+'. Se parte de 100 en la fecha cero. Un gasto del 1 % se aplica al monto de cada selección.'))
xs=np.arange(1,401)
ad(5, 'Capítulo 1    /    La espera', 'La mitad de las libretas', curve(xs, 100 * 0.99 ** xs, 'Sorteos transcurridos', 'Sin acierto (%)'))
ad(6, 'Capítulo 1    /    Una libreta abierta', 'La espera que quedó fuera')
ad(7, 'Capítulo 1    /    El tamaño de la muestra', 'El ancho de la incertidumbre', tab([['Sorteos', 'Aciertos medios', 'Desviación', 'En puntos']] + [[Q(n, 0), str(n // 10), Q(math.sqrt(n * 0.09)), Q(100 * math.sqrt(0.09 / n))] for n in (100, 400, 1600, 6400)]))
tot=[]
for name,(dates,z) in tx.items():
 v=z[np.array([dt.year==2025 for dt in dates]),-1];tot.append([name,len(v),int((v==9).sum()),P((v==9).mean())])
ad(10, 'Capítulo 2    /    Comparación de horarios', 'El mismo año en ocho series', tab([['Juego y horario', 'N', 'Nueves', 'Frecuencia']] + tot))
ns=np.array([sum(t[-1]==i for t in tx['Daily 4 · tarde'][1]) for i in range(10)])
ad(11, 'Capítulo 2    /    Escalas', 'La barra que cruza el cero', bars([str(i) for i in range(10)], ns - 415.2, 'Apariciones por encima o debajo de 415,2'))
ad(14, 'Capítulo 3    /    Una prueba a mano', 'Qué cuenta el chi cuadrado')
ad(16, 'Capítulo 3    /    Potencia', 'Una diferencia de dos puntos', tab([['Transiciones', 'Límite bajo', 'Límite alto', 'Potencia']] + [[str(n), str(int(binom.ppf(0.025, n, 0.5)) - 1), str(int(binom.ppf(0.975, n, 0.5)) + 1), P(binom.cdf(binom.ppf(0.025, n, 0.5) - 1, n, 0.48) + binom.sf(binom.ppf(0.975, n, 0.5), n, 0.48))] for n in (100, 500, 1000, 4000, 10000)]))
ad(18, 'Capítulo 4    /    Texas', 'La caja por partes')
ad(19, 'Capítulo 4    /    Cobertura exacta', 'Una factura de veinticuatro líneas')
us=[('Powerball',69,5,26),('Mega Millions',70,5,24),('Lotto Texas',54,6,1)]
ad(20, 'Capítulo 4    /    Loterías estadounidenses', 'Una bola de otro color', tab([['Matriz', 'Grupos base', 'Factor', 'Total']] + [[lab, Q(math.comb(n, k), 0), str(f), Q(math.comb(n, k) * f, 0)] for lab, n, k, f in us]))
ad(21, 'Capítulo 5    /    República Dominicana', '¿Qué significa «en cualquier orden»?')
ad(22, 'Capítulo 5    /    Repetición', 'El caso de dos números iguales')
ad(24, 'Capítulo 5    /    Loto Pool', 'Cuatro de cinco')
ns=np.arange(1,10)
ad(26, 'Capítulo 6    /    Canjes', '¿Cuándo dejar de sumar?', curve(ns, 50 * (1 - 0.2 ** ns), 'Extracciones máximas admitidas', 'Centavos esperados'))
ad(27, 'Capítulo 6    /    Dos sorteos', 'Un recibo para otro juego')
ad(30, 'Capítulo 7    /    Michigan y Massachusetts', 'El precio de imprimir deprisa')
M=math.comb(46,6)
def uniq(n):return -M*math.expm1(n*math.log1p(-1/M))
ad(30, 'Capítulo 7    /    Cobertura', 'El tamaño real de la pila', tab([['Jugadas', 'Distintas en media', 'Copias extra']] + [[Q(i, 0), Q(uniq(i), 0), Q(i - uniq(i), 0)] for i in [60000, 120000, 200000, 312000, 360000]]))
ad(30, 'Capítulo 7    /    10 de julio de 2008', 'La noche de los trece')
ad(30, 'Capítulo 7    /    Después del sorteo', 'El segundo viaje de los boletos')
ad(31, 'Capítulo 7    /    Diciembre de 2010', 'Un pronóstico que mueve las ventas')
ns=np.arange(1000000,2300001,10000)
ad(34, 'Capítulo 8    /    Sensibilidad', 'El punto donde se cruzan', curve(ns / 1000000.0, 100 * (1 - (1 - 1 / M) ** ns), 'Millones de boletos', 'Algún premio mayor (%)'))
basecash=sum(math.comb(6,k)*math.comb(40,6-k)*a/M for k,a in [(3,5),(4,150),(5,4000)])
ad(35, 'Capítulo 8    /    Prueba de equilibrio', 'Un fondo que crece con la venta', tab([['Boletos', 'Fondo de equilibrio en USD']] + [[Q(n, 0), Q((2 - basecash) * n)] for n in (1200000, 1400000, 1600000, 1800000)]))
es=list(book('3F')['España'].values)[1:157];assert len(es)==156
ad(38, 'Capítulo 9    /    España', 'Un bote visto desde arriba', curve(range(157), [es[0][4] / 1000000.0] + [v[5] / 1000000.0 for v in es], 'Sorteos de 2025 transcurridos', 'Bote en millones de euros'))
ad(39, 'Capítulo 9    /    Colombia', 'Ocho caminos al cobro', tab([['Principales', 'Superbalota', 'Resultados']] + [[str(r[1]), 'Sí' if r[2] else 'No', Q(r[3], 0)] for r in list(book('3F')['Baloto'].values)[1:9]]))
r,o,pr,ob=ft['SP1']
ad(44, 'Capítulo 10    /    Girona y Rayo Vallecano', 'Otro partido del mismo viernes', tab([['Resultado', 'Cuota', 'Inverso', 'Normalizada']] + [[lab, Q(o[0, j]), P(1 / o[0, j]), P(pr[0, j])] for j, lab in enumerate(['Girona', 'Empate', 'Rayo'])]))
ad(45, 'Capítulo 10    /    Dos ligas', 'Cuánto varía el margen', tab([['Competición', 'Mínimo', 'Mediana', 'Máximo']] + [[lab] + [P(v) for v in np.percentile((1 / ft[k][1]).sum(axis=1) - 1, [0, 50, 100])] for lab, k in [('Premier', 'E0'), ('LaLiga', 'SP1')]]))
ad(47, 'Capítulo 11    /    Una banda de incertidumbre', '¿Son muchos veinticinco?', tab([['Victorias', 'Partidos', 'Inferior', 'Superior']] + [[str(a), str(b), P(l), P(u)] for a, b in [(5, 7), (25, 35), (250, 350), (2500, 3500)] for z in [1.96] for p0 in [a / b] for den in [1 + z * z / b] for mid in [(p0 + z * z / (2 * b)) / den] for delta in [z * math.sqrt(p0 * (1 - p0) / b + z * z / (4 * b * b)) / den] for l, u in [(mid - delta, mid + delta)]]))
xs=np.arange(.01,1.01,.01)
ad(48, 'Capítulo 11    /    Medición', 'Un error diez veces más confiado', curve(xs * 100, -np.log(xs), 'Probabilidad asignada al desenlace real (%)', 'Pérdida logarítmica'))
ad(51, 'Capítulo 12    /    Dos relojes', 'Un partido que termina el martes')
audit=openpyxl.load_workbook('../Fase-4C/Auditoria.xlsx',data_only=True,read_only=True)
cc=[r for r in audit['Partidos'].values if r[0] in [778498,778480]]
ad(54, 'Capítulo 13    /    Auditoría de precios', 'El partido del miércoles', tab([['Fecha', 'Local', 'Visitante', 'Bayes local']] + [[r[1], Q(r[8]), Q(r[9]), P(r[13])] for r in cc]))
ad(56, 'Capítulo 13    /    Prueba de sensibilidad', 'El saldo bajo una lupa', bars(['Inicial', 'Solo calendario', 'Serie completa', 'Cambio hipotético'], [8.349, 7.759, -0.321, 1.979], 'Saldo de Bayes en unidades'))
fam=list(audit['Familia'].values)[1:]
ad(58, 'Capítulo 14    /    Umbrales', 'Las cuatro tarjetas de Elo', tab([['Filtro', 'Selecciones', 'ROI', 'Error semanal']] + [[P(r[2]), Q(r[3], 0), P(r[4]), P(r[5])] for r in fam if r[:2] == ('MLB', 'Elo')]))
ad(60, 'Capítulo 14    /    Miniatura del remuestreo', 'Dos tarjetas y tres semanas')
ad(61, 'Capítulo 14    /    Dependencia', 'Dos extremos para 68 pruebas')
ad(63, 'Capítulo 15    /    Comparar intervalos', 'El tamaño del margen de duda', tab([['Modelo', 'Selecciones', 'Inferior', 'Superior'], ['Elo', '593', '−17,99 %', '+0,87 %'], ['Bayes', '441', '−17,14 %', '+11,71 %']]))
ad(64, 'Capítulo 15    /    Cobertura', '¿Qué quedó fuera en 2023?')
ad(67, 'Capítulo 16    /    Recuperación', 'Una subida cada vez más larga', curve(np.arange(0, 91), 100 * np.arange(0, 91) / (100 - np.arange(0, 91)), 'Caída desde el máximo (%)', 'Recuperación exigida (%)'))
ad(68, 'Capítulo 16    /    Liquidación', 'La hora de devolver el dinero')
rng=np.random.default_rng(5109)
def liquidity(n):
 x=np.zeros(10000)+n;blocked=np.zeros(10000,bool)
 for i in range(30):
  gain=np.where(rng.random(10000)<.5,2,-2)
  blocked|=x<2;x=np.where(blocked,x,x+gain)
 return [str(n),P(blocked.mean()),P((x==0).mean()),Q(x.mean())]
states=[liquidity(i) for i in (4,8,12,16,20)]
ad(70, 'Capítulo 17    /    Simulación adicional', 'Cero en el último turno', tab([['Inicio', 'Interrupción', 'Final en cero', 'Media final']] + states))
ad(72, 'Capítulo 17    /    Kelly', 'Lo que esconde el promedio')
stress=[r for r in w['Estrés'].values if r[:2]==('MLB 2025','Elo')]
ad(75, 'Capítulo 18    /    Sensibilidad', 'Cambiar una condición cada vez', tab([['Escenario', 'Fijo', 'Fraccionado']] + [[r[2], Q(r[4]), Q(r[5])] for r in stress]))
ad(75, 'Capítulo 18    /    Límites del modelo', 'La columna que falta en el extracto')
