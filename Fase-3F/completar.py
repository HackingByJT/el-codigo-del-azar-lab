from deportes import *
import json,math,hashlib,os
from pathlib import Path
from decimal import Decimal as D
def df(cols,rows):return pd.DataFrame(rows,columns=cols.split('|'))
def load(f):return json.load(open('base/'+f))
a=sorted(load('ES.json')+load('ES2.json'),key=lambda x:x['fecha_sorteo'])+[load('es10')[-1]]
assert len(set(x['fecha_sorteo'] for x in a))==157 and a[-1]['fecha_sorteo'].startswith('2026-01-01')
recon=[]
for t,b in zip(a,a[1:]):
 u=D(t['recaudacion'])/100;w=D(t['premios'])/100;assert w==u*D('.55')
 z=t['escrutinio'];assert len(z)==7
 amounts=[D(x['premio'].replace(',','.')) for x in z];wins=[int(x['ganadores']) for x in z]
 gross=sum(p*n for p,n in zip(amounts,wins));rest=u/10-amounts[-1]*wins[-1]
 f=D(t['fondo_bote'])/100;end=D(b['fondo_bote'])/100
 delta=w-gross-(end-f)-rest
 tax=sum(max(0,p-40000)*n for p,n in zip(amounts,wins))/D(5)
 recon.append([t['fecha_sorteo'][:10],*map(float,[u,w,gross,f,end,end-f,rest,delta,tax,gross-tax])])
T['España']=df('Fecha|Ventas|Fondo|Adjudicado|Bote inicio|Bote siguiente|Variación|Desvío reintegro|Residuo|Impuesto ilustrativo|Neto ilustrativo',recon)
print(T['España'].iloc[:,1:].sum().round(2).to_dict())
C=math.comb
r=[]
for i,(j,k,f) in enumerate([(5,1,36.744),(5,0,2.395),(4,1,.48),(4,0,.525),(3,1,.455),(3,0,1.485),(2,1,1.186),(1,1,6.73)]):
 n=sum(C(5,m)*C(38,5-m)*(1 if k else 15) for m in ([0,1] if i==7 else [j]))
 r.append([i+1,str(j) if i!=7 else '0 o 1',k,n,n/15401568,f/100])
T['Baloto']=df('Categoría|Principales|Superbalota|Casos|Probabilidad|Fracción de ingresos',r)
assert abs(sum(x[-1] for x in r)-.5)<1e-12
print('Baloto',sum(x[-2] for x in r))
T['Brasil']=df('Aciertos|Casos|Probabilidad|Uno entre',[[j,C(6,j)*C(54,6-j),C(6,j)*C(54,6-j)/C(60,6),C(60,6)/(C(6,j)*C(54,6-j))] for j in [6,5,4]])
T['RD']=df('Producto|Plan DOP|RTP suma o único|RTP solo mayor|Fuente|Limitación',[
['Nacional quiniela','60 / 8 / 4',.72,.718404,'rd15','Referencia de banca, sin plan oficial'],
['Real quiniela','60 / 8 / 4',.72,.718404,'rd20','Secundaria. Falta palé y tripleta'],
['La Suerte ambos turnos','60 / 8 / 4',.72,.718404,'rd19 y rd21','Secundaria. Segundo turno descrito como tarde'],
['La Suerte palé','1000 / 1000 / 100',.42,.4176,'rd19 y rd21','Dos números distintos'],
['La Suerte tripleta','20000 / 100',.30,.2964,'rd19 y rd21','Tres distintos. Suma por par hipotética'],
['LEIDSA Loto Pool','1 millón / 5000 / 50',1812500/(169911*20),None,'LD y rd13','Solo matriz y precio oficiales. Supone pago íntegro'],
['Loteka quiniela','60 / 8 / 4',.72,.718404,'RDQ','Simultaneidad sin confirmar'],
['Loteka palé','1000 / 1000 / 100',.42,.4176,'RDP','Simultaneidad sin confirmar'],
['Loteka tripleta','20000 / 100',.30,.2964,'RDT','Texto contradictorio. Modelo provisional'],
['La Primera quiniela','60 / 8 / 4',.72,.718404,'PQ','Simultaneidad sin confirmar'],
['La Primera palé','1000 / 100 / 100',.24,.2394,'PP','Simultaneidad sin confirmar'],
['La Primera tripleta','20000 / 100',.30,.2964,'PT','Simultaneidad sin confirmar']])
sc=[
('RD loto','DOP',1000000,250000,'resp16','Pago definitivo bajo el supuesto de loto'),
('RD banca','DOP',200000,20000,'resp15','Ejemplo al 10 % sobre ganancia'),
('RD banca','DOP',750000,112500,'resp15','Ejemplo al 15 % sobre ganancia'),
('RD banca','DOP',1500000,375000,'resp15','Ejemplo al 25 % sobre ganancia'),
('Texas','USD',100002,24000,'irs','Lotería, precio 2. Retención federal regular, no impuesto final'),
('España','EUR',100000,12000,'taxes','Premio SELAE individual, apuesta de al menos 0,50'),
('México','MXN',100000,1000,'mx3','Federal si impuesto local hasta 6 %. Falta impuesto local'),
('México','MXN',100000,21000,'mx3','Federal si impuesto local mayor al 6 %. Falta impuesto local'),
('Colombia','COP',100000000,20000000,'taxco','Art. 317 sobre ganancia gravable. No incluye otros tributos'),
('Francia','EUR',100000,0,'fr4','Azar puro, sin rendimientos posteriores'),
('Alemania','EUR',100000,0,'de3','Hipótesis para particular ocasional por categorías de renta'),
('Brasil','BRL',100000,30000,'br18','Base gravable supuesta. Evitar descontar otra vez si ya es líquido')]
T['Fiscalidad']=df('Jurisdicción|Moneda|Importe supuesto|Deducción|Tras deducción|Fuente|Alcance',[[j,m,x,t,x-t,s,n] for j,m,x,t,s,n in sc])
T['Inventario']=df('Área|Estado|Conclusión o dato requerido',[
['3A y 3B','Integrado','Descriptiva e inferencia de Texas. Sin ventaja demostrada'],
['3C','Integrado','Cash WinFall histórico. Escenarios no transferibles a sorteos actuales'],
['RD Nacional, Real, Suerte','Parcial','Fichas secundarias. Requerir tabla contractual, fecha y canal'],
['RD Loteka y La Primera','Parcial','Confirmar coincidencias múltiples por boleto y texto de tripleta'],
['RD LEIDSA','Parcial','Plan oficial del Pool, Loto y complementos, quiniela, palé y tripleta'],
['Brasil','Parcial','Matriz oficial. Falta norma consolidada, precio y porcentajes de reparto'],
['España','Conciliación parcial','Acuerdo 2012 y 156 sorteos. Confirmar ajustes y texto vigente'],
['Baloto','Plan documentado','Precio y ocho categorías. Fondo distinto de retorno individual'],
['Fiscalidad','Escenarios','No extrapolar al no residente ni a condiciones fiscales distintas'],
['Retorno internacional','Parcial','Faltan ventas, botes líquidos, premios divididos, tasas y reglas por fecha'],
['MLB','Histórico','ESPN BET según archivo secundario, 38 sin cruce válido'],
['NBA','Histórico parcial','9 sin cruce. Medias 2025/26. Pinnacle con hora para 2021'],
['3F','Integrado','Base maestra de tablas, modelos y fuentes. Fase 4 sin comenzar']])
T['Fuentes']=pd.read_csv('fuentes.tsv',sep='\t')
for f,h in T['Fuentes'][['Archivo','SHA256']].values:assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
with pd.ExcelWriter('Laboratorio-3F.xlsx',engine='xlsxwriter') as w:
 for name in ['Inventario','RD','Baloto','Brasil','España','Fiscalidad','Deportes','Cruces','Selecciones','Sin cruce','Fuentes']:
  t=T[name];t.to_excel(w,sheet_name=name,index=False);s=w.sheets[name];s.freeze_panes(1,2)
  s.add_table(0,0,len(t),len(t.columns)-1,{'columns':[{'header':c} for c in t],'style':'Table Style Medium 4'})
  for j,c in enumerate(t):
   fmt='0.00000000%' if c.startswith(('RTP','ROI','Margen','Probabilidad','Fracción','Acierto','IC ROI')) else '#,##0.00' if name in ['España','Fiscalidad'] else '0.00000000' if t[c].dtype.kind=='f' else 'General'
   s.set_column(j,j,min(105,max(20,len(c)+4,t[c].astype(str).str.len().max()+3)),w.book.add_format({'num_format':fmt}))
