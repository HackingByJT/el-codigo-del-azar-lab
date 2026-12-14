import pandas as pd,numpy as np,hashlib,math
from pathlib import Path
assert hashlib.sha256(Path('datos/selecciones.csv').read_bytes()).hexdigest()==open('datos.sha256').read().split()[0]
a=pd.read_csv('datos/selecciones.csv');assert not a.duplicated(['Serie','Modelo','ID']).any()
rng=np.random.default_rng(41413);N=10000
def df(h,x):return pd.DataFrame(x,columns=h.split('|'))
def risk(loss):
 s=np.sort(loss)[::-1];return [s[len(s)//20-1],s[:len(s)//20].mean(),s[len(s)//100-1],s[:len(s)//100].mean()]
def run(negative):
 cur=0;maxr=0
 for v in negative:
  cur=cur+1 if v else 0;maxr=max(cur,maxr)
 return maxr
def dd(x):return np.max(1-x/np.maximum.accumulate(x))
history=[];mc=[];stress=[];daily=[];loto=[];curves={}
for (g,m),b in a.groupby(['Serie','Modelo']):
 b=b.sort_values('Cobro').copy();p=b.P.values;o=b.Cuota.values;z=b.Neto.values
 hit=z>0;assert np.allclose(z,hit*o-1.01)
 for label,c,t,hair,err in [('Base',.01,0,0,0),('Sin gasto',0,0,0,0),('Costo 3%',.03,0,0,0),('Premio reducido',.01,0,.05,0),('Impuesto',.01,.25,0,0),('Error -3 pp',.01,0,0,.03),('Combinado',.03,.25,.05,.03)]:
  odds=1+(o-1)*(1-hair);r=hit*odds-1-c
  frac=np.clip(.25*((p-err)*odds-1-c)/(odds-1-c),0,.01)
  b['r']=r;b['k']=frac*r;b['exp']=frac*(1+c)
  v=b.groupby('Cobro').agg(total=('r','sum'),kf=('k','sum'),n=('r','size'),exp=('exp','sum'))
  assert v.exp.max()<1 and v.kf.min()>-1
  pre=100+v.total.cumsum()-v.total
  v['activa']=~(pre+1e-10<v.n*(1+c)).cummax()
  x=np.r_[100,100+v.total.where(v.activa,0).cumsum()];y=np.r_[100,100*(1+v.kf).cumprod()]
  stress.append([g,m,label,r.mean(),x[-1]-t*max(0,x[-1]-100),y[-1]-t*max(0,y[-1]-100),dd(y),frac.mean()])
  if label=='Base':base=v.copy();xx=x;yy=y
 v=base;x=xx;y=yy
 history.append([g,m,len(z),len(v),z.mean(),z.std(ddof=1),x[-1],dd(x),run(v.total<0),y[-1],dd(y),v.exp.max(),v.activa.sum(),v.n[v.activa].sum(),x.min()])
 for date,profit,n,k,fix,kel in zip(v.index,v.total,v.n,v.kf,x[1:],y[1:]):daily.append([g,m,date,n,profit,k,fix,kel])
 curves[g,m]=x,y
 for length in [1,5,10]:
  D=len(v);idx=(rng.integers(0,D,(N,math.ceil(D/length),1))+np.arange(length)).reshape(N,-1)[:,:D]%D
  gain=v.total.values[idx];need=v.n.values[idx]*1.01
  start=100+np.cumsum(gain,axis=1)-gain
  stop=np.maximum.accumulate(start+1e-10<need,axis=1)
  for kind in ['Fija','Kelly 1/4']:
   fixed=kind=='Fija'
   track=100+np.cumsum(np.where(stop,0,gain),axis=1) if fixed else 100*np.cumprod(1+v.kf.values[idx],axis=1)
   end=track[:,-1];peak=np.maximum.accumulate(np.maximum(track,100),axis=1)
   fall=(1-track/peak).max(axis=1);assert end.min()>=-1e-8
   mc.append([g,m,length,kind,end.mean(),np.median(end),end.std(),np.mean(end<100-1e-9),np.mean(track.min(axis=1)<=50+1e-9),np.mean(stop[:,-1]) if fixed else None,np.median(fall),np.percentile(fall,95),*risk(100-end)])
p=np.array([math.comb(6,i)*math.comb(40,6-i)/math.comb(46,6) for i in range(7)])
for M in [1200000,1400000,1600000,1800000,2200000]:
 x=rng.multinomial(200000,p,100000);v=x+rng.multinomial(M-200000,p,100000)
 share=x/np.maximum(1,v)
 payout=x[:,3:6]@[5,150,4000]+np.where(v[:,6]>0,2443383*share[:,6],share[:,3:6]@[652000,1158000,633383])
 for cost,tax in [(0,0),(.05,0),(.05,.25),(.15,.35)]:
  net=payout-400000-cost*200000;net-=tax*np.maximum(net,0)
  group=np.where(x[:,6]>0,2,(v[:,6]>0).astype(int));p0=(1-p[6])**M;pa=(1-p[6])**200000;weights=np.array([p0,pa-p0,1-pa]);parts=[net[group==j] for j in range(3)]
  adj=weights@np.array([u.mean() for u in parts]);err=np.sqrt(sum(w*w*u.var(ddof=1)/len(u) for w,u in zip(weights,parts)))
  if cost==0:assert abs(adj-200000*(p[3:6]@[5,150,4000]+2443383/M-2))<5*err
  loto.append([M,cost,tax,net.mean(),net.std()/np.sqrt(len(net)),np.median(net),np.mean(net<0),np.mean(net<=-200000),*risk(-net),adj,err])
tail='|VaR 95|CVaR 95|VaR 99|CVaR 99'
T={'Historia':df('Serie|Modelo|Jugadas|Fechas|ROI sin límite|DE por jugada|Final fijo|Caída fija|Racha fechas|Final Kelly|Caída Kelly|Exposición máx.|Fechas financiadas|Jugadas financiadas|Mínimo fijo',history),'Simulación':df('Serie|Modelo|Bloque|Método|Media final|Mediana final|DE final|P pérdida|P tocar 50|P interrupción|Caída mediana|Caída P95'+tail,mc),'Estrés':df('Serie|Modelo|Escenario|ROI teórico sin límite|Final fijo|Final Kelly|Caída Kelly previa|Fracción media',stress),'WinFall':df('Boletos|Costo extra|Tasa|Media USD|Error estándar|Mediana USD|P pérdida|P perder 200k'+tail+"|Media ajustada USD|EE ajustado",loto),'Jornadas':df('Serie|Modelo|Fecha|Jugadas|Saldo del día|Retorno Kelly|Capital fijo|Capital Kelly',daily),'Selecciones':a}
for k in ['Historia','Simulación','WinFall']:
 t=T[k]
 if k=='Simulación':t=t[t.Bloque==5]
 print(t.round(4).to_string(index=False))
with pd.ExcelWriter('Laboratorio-4D.xlsx',engine='xlsxwriter') as w:
 for k,d in T.items():
  d.to_excel(w,sheet_name=k,index=False);s=w.sheets[k];s.freeze_panes(1,2)
  s.add_table(0,0,len(d),len(d.columns)-1,{'columns':[{'header':c} for c in d],'style':'Table Style Medium 4'})
  for j,c in enumerate(d):
   fmt='0.00%' if c.startswith(('ROI','P ','Caída','Tasa','Fracción','Exposición','Retorno')) else '#,##0.0000' if d[c].dtype.kind=='f' else 'General'
   s.set_column(j,j,24 if c!='ID' else 40,w.book.add_format({'num_format':fmt}))
