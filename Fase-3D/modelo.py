from math import comb as C
import pandas as pd,numpy as np,json,hashlib
from pathlib import Path
src=pd.read_csv('fuentes.tsv',sep='\t')
for _,(f,url,h) in src.iterrows():assert hashlib.sha256(Path('fuentes',f).read_bytes()).hexdigest()==h
def df(cols,rows):return pd.DataFrame(rows,columns=cols.split('|'))
games=[];detail=[]
def game(name,n,k,b,r,c,unit,src,note,pays={},bonus=False):
 d=C(n,k)*C(b,r);ev=0;total=0
 for i in range(k+1):
  for j in range(r+1):
   a=C(k,i)*C(n-k,k-i)*(C(k-i,j)*C(n-2*k+i,1-j) if bonus else C(r,j)*C(b-r,r-j))
   if not a:continue
   v=pays.get((i,j));ev+=a*(v or 0)/d;total+=a
   detail.append([name,i,j,a,a/d,v,None if v==None else v*a/d])
 assert total==d
 games.append([name,f'{k}/{n}'+(f' + {r}/{b}' if r and not bonus else ''),d//(b if bonus else 1),unit,c,ev/c if pays else None,src,note])
pb={(5,0):1e6,(4,1):50000,(4,0):100,(3,1):100,(3,0):7,(2,1):7,(1,1):4,(0,1):4}
mm=dict(zip(pb,[1e6,10000,500,200,10,10,7,5]))
game('Powerball',69,5,26,1,2,'USD','PB / PBTX','Texas sin Power Play. Bote compartido en efectivo aparte.',pb)
game('Mega Millions',70,5,24,1,5,'USD','MM','Multiplicador medio 3 según ponderación 15, 10, 4, 2, 1 sobre 32. Bote aparte.',{i:v*3 for i,v in mm.items()})
game('Texas Two Step',35,4,35,1,1,'USD','TS / TexasTwoStep','Solo garantizados. Resto según reparto.',{(1,1):7,(0,1):5})
game('Lotto Texas',54,6,0,0,1,'USD','LT / LottoTexas','Solo tres aciertos. Sin Extra!',{(3,0):3})
game('Cash Five',35,5,0,0,1,'USD','CS / CashFive','Máximo en efectivo sin reinversión. Ver escenarios.',{(5,0):25000,(4,0):350,(3,0):15})
game('EuroMillions',50,5,12,2,2.5,'EUR','FR','Francia. Incluye My Million. Bote compartido.')
game('Eurojackpot',50,5,12,2,2,'EUR','EJ','Alemania. Más comisión. Tope de 120 millones y excedente a categorías inferiores.')
game('La Primitiva',49,6,10,1,1,'EUR','ES / ES2','Especial con reintegro. Matriz inferida del historial. Complementario fuera del cálculo.')
game('Mega-Sena',60,6,0,0,None,'BRL','BR4','Provisional. Historial secundario. Precio y distribución pendientes.')
game('Melate',56,6,50,1,15,'MXN','MX','Adicional extraído sin reposición. Solo categorías 6 a 9. Bolsa acumulable.',{(3,1):161.29,(3,0):43.01,(2,1):32.25,(2,0):26.88},True)
game('Baloto',43,5,16,1,None,'COP','COj','Sin Revancha. Falta plan completo y precio base validado.')
game('Lotto Loteka',38,6,0,0,30,'DOP','RDL','Solo componente de 20 millones sin acumulado, suponiendo pago íntegro.',{(6,0):2e7})
game('LEIDSA Loto Pool',31,5,0,0,20,'DOP','LD','Premios de 3 a 5. Falta tabla de pagos.')
assert [g[2] for g in games]==[292201338,290472336,1832600,25827165,324632,139838160,139838160,139838160,50063860,32468436,15401568,2760681,169911]
rd=[]
x,y,z=np.indices((100,100,100),dtype='int16').reshape(3,-1)
for op,code,m in [('Loteka','RD',1000),('La Primera','P',100)]:
 for mode,num,pr in [('Quiniela',1,[60,8,4]),('Palé',2,[1000,m,100]),('Tripleta',3,[100]*3)]:
  if num==1:hits=[x==0,y==0,z==0]
  else:hits=[(a<num)&(b<num)&(a!=b) for a,b in [(x,y),(x,z),(y,z)]]
  vals=[a*b for a,b in zip(pr,hits)]
  if num==3:vals.append(20000*(sum(hits)==3))
  top=np.maximum.reduce(vals);add=sum(vals)
  rd.append([op,mode,code+mode[0],str(pr),np.mean(top>0),top.mean(),add.mean(),(add-1).mean(),np.sum(top>0)])
cash=[]
for winners in [1,3,4,5,10]:
 v=(min(25000,75000/winners)+150*350+4350*15)/324632;q=40600/324632
 cash.append([winners,min(25000,75000/winners),v,q,v/(1-q),v+q])
es=[]
for f in ['ES','ES2']:
 for a in json.load(open('fuentes/'+f+'.json')):
  n=int(a['apuestas']);rev=int(a['recaudacion'])/100
  assert n==rev and a['game_id']=='LAPR'
  es.append([a['fecha_sorteo'][:10],n,rev,int(a['premios'])/100,sum(float(t['premio'].replace(',','.'))*int(t['ganadores']) for t in a['escrutinio'])])
assert len(set(r[0] for r in es))==len(es)==156
print(games[:5],rd,cash[:3],np.sum([a[1:] for a in es],axis=0))
T={'Fichas':df('Juego|Matriz|Uno entre|Moneda|Costo|RTP parcial|Fuente|Alcance',games),'Categorías':df('Juego|Principales|Extras|Casos|Probabilidad|Pago modelo|Aporte bruto',detail),'Dominicana':df('Operador|Modalidad|Fuente|Pagos parciales|Probabilidad|RTP mayor|RTP suma|VE suma|Aciertos por millón',rd),'Cash Five':df('Ganadores máximos|Pago por máximo|RTP efectivo|Probabilidad gratis|RTP recursivo|RTP nominal',cash),'España 2025':df('Fecha|Apuestas|Recaudación EUR|Fondo EUR|Adjudicado EUR',sorted(es)),'Fuentes':src}
T['Pendientes']=df('Mercado|Evidencia|Falta confirmar',[
['Lotería Nacional RD','DRportal','Reglamento, dividendos, series y condiciones de cobro'],
['La Suerte Dominicana','Registro de concesionarios. Quinielas diurna y noche','Premios de cada turno y simultaneidad'],
['Loto Real del Cibao','Registro de concesionarios. Quiniela Real','Plan por producto y equivalencia con la marca solicitada'],
['LEIDSA','LD. Tres tómbolas de 00 a 99','Dividendos de quiniela, palé y tripleta'],
['Loteka','RDT. Cita dos sorteos y dice escoger dos números','Regla escrita de tripleta y pagos simultáneos'],
['Fiscalidad EE. UU.','US. IRS Topic 419','Residencia, estado y tributación individual'],
['Fiscalidad restante','Valores brutos exclusivamente','Normas por jurisdicción, ejercicio, exenciones y residencia'],
['Mega-Sena','BR4. 2797 filas secundarias','Reglamento oficial y sorteo específico'],
['La Primitiva','ES y ES2. Historial de 2025','Reglamento vigente y conciliación de reservas']])
assert [row[-1] for row in rd]==[29701,594,1770]*2
assert abs(sum(r[3] for r in es)/sum(r[2] for r in es)-.55)<1e-9
assert all(abs(sum(r[4] for r in detail if r[0]==g[0])-1)<1e-10 for g in games)
with pd.ExcelWriter('Laboratorio-3D.xlsx',engine='xlsxwriter') as w:
 for name,d in T.items():
  d.to_excel(w,sheet_name=name,index=False);s=w.sheets[name];s.freeze_panes(1,1)
  s.add_table(0,0,len(d),len(d.columns)-1,{'columns':[{'header':c} for c in d],'style':'Table Style Medium 4'})
  for i,c in enumerate(d):
   fmt='0.00000000%' if c.startswith(('Probabilidad','RTP')) else '#,##0.00000000' if d[c].dtype.kind=='f' else '#,##0'
   s.set_column(i,i,95 if c in ['Enlace','Alcance','SHA256'] else 25,w.book.add_format({'num_format':fmt}))
