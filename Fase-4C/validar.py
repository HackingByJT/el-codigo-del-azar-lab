import pandas as pd,numpy as np,json,hashlib
from collections import defaultdict
from pathlib import Path
from scipy.stats import norm
for name in ['datos','plan']:
 for l in open(name+'.sha256'):
  h,f=l.split();assert hashlib.sha256(Path(f).read_bytes()).hexdigest()==h
rng=np.random.default_rng(41213)
def read(t):
 d=pd.read_csv('datos/'+t+'.csv',float_precision='round_trip');d.columns=range(len(d.columns));return d
e=read('E_Pronosticos');a=read('F_Cruces')
hist=pd.read_excel('datos/Controles.xlsx',sheet_name='Sensibilidad')
variants=[];blocks=[]
for g,m,k,n,_,roi,*rest in hist.values:
 if g in ['Premier','LaLiga']:
  d=e[(e[0]==g)&(e[1]==m)]
  raw=pd.read_csv('datos/2425'+('E0' if g=='Premier' else 'SP1')+'.csv').set_index(['HomeTeam','AwayTeam']).loc[list(zip(d[3],d[4]))]
  o=raw[['B365H','B365D','B365A']].values;y=raw.FTR.map({'H':0,'D':1,'A':2}).values;p=d[[7,8,9]].values
 else:
  d=a[a[0]==g];o=d[[8,9]].values;y=(d[6]<d[7]).values.astype(int)
  u=d[{'Elo':11,'Base':12,'Logística':13,'Bayes':14}[m]].values;p=np.c_[u,1-u]
 ix=np.arange(len(d));ev=p*o-1;j=ev.argmax(1);sel=ev[ix,j]>k
 profit=(o[ix,j]*(j==y)-1.01)*sel
 assert sel.sum()==n and abs(profit.sum()/n-roi)<1e-10
 w=(pd.to_datetime(d[2])-pd.Timestamp('2020-01-06')).dt.days//7
 blocks.append(pd.Series((profit-roi*sel)/n,index=w.to_numpy()).groupby(level=0).sum())
 variants.append([g,m,k,n,roi])
R=pd.DataFrame(variants,columns=['Serie','Modelo','Umbral','N','ROI']);assert len(R)==68
stats=[]
for b in [1,2]:
 U=pd.concat(blocks,axis=1).fillna(0);U=U.groupby(U.index//b).sum().values
 se=np.sqrt((U**2).sum(axis=0));t=R.ROI.values/se
 p0=norm.sf(t);idx=p0.argsort();holm=np.empty(len(idx));holm[idx]=np.minimum(1,np.maximum.accumulate(p0[idx]*np.arange(len(idx),0,-1)))
 z=rng.standard_normal((30000,len(U)))@(U/se)
 mx=z.max(axis=1);pm=(1+(mx[:,None]>=t).sum(axis=0))/30001
 for v,col in zip([se,t,p0,holm,pm],['EE','Z','p simple','Holm','p máximo']):R[col+' '+str(b)]=v
 stats.append([b,t.max(),np.quantile(mx,.95),pm.min(),np.mean((z*se).max(1)>=R.ROI.max()),np.median((z*se).max(1))])
print(R.nlargest(2,'ROI').to_string(index=False),stats)
def get(y):
 games={}
 for day in json.load(open(f'datos/MLB{y}.json'))['dates']:
  for a in day['games']:
   if a['status']['detailedState'] not in ['Final','Completed Early']:continue
   h,v=[a['teams'][j] for j in ('home','away')]
   d=a['officialDate'];r=max(d,(a.get('resumeDate') or d)[:10])
   if a["gamePk"] in games:r=max(r,games[a["gamePk"]][1])
   games[a['gamePk']]=[d,r,h['team']['name'],v['team']['name'],h['score'],v['score']]
 return pd.DataFrame(games.values(),columns='date release h v x y'.split(),index=list(games)).replace('Oakland Athletics','Athletics').sort_values('date')
def features(d,k):
 rating=defaultdict(float);pending=defaultdict(list);out=[]
 for day,f in d.groupby('date'):
  for key in sorted(list(pending)):
   if key>=day:continue
   for h,v,inc in pending.pop(key):rating[h]+=inc;rating[v]-=inc
  for r in f.itertuples():
   diff=rating[r.h]-rating[r.v];pr=1/(1+10**(-(diff+35)/400));out.append((diff,pr))
   pending[r.release].append((r.h,r.v,k*((r.x>r.y)-pr)))
 return np.array(out)
prices=pd.read_csv('datos/odds.csv').replace('Oakland Athletics','Athletics')
prices.columns='id date h v x y oh ov fuente'.split()
walk=[];cov=[];checks=[];details=[]
for yr in range(2023,2027):
 train=get(yr-1);test=get(yr);n=len(train)
 assert train.release.max()<test.date.min()
 data=pd.concat([train,test]);assert not (data.x==data.y).any()
 t=test.reset_index(names='pk')
 u=t.merge(prices,on=['date','h','v','x','y']);u=u[~u.pk.duplicated(False)&~u.id.duplicated(False)]
 t=t.merge(u[['pk','id','oh','ov','fuente']],on='pk',how='left',validate='one_to_one')
 ok=t.oh.notna().values;win=(t.x>t.y).to_numpy()
 cov.append([yr,n,len(t),ok.sum(),(~ok).sum(),win[ok].mean(),win[~ok].mean() if (~ok).any() else None,t.fuente.dropna().iloc[0]])
 for k in [10,20,30]:
  z=features(data,k)
  if k==20:
   for quant in [.25,.5,.75]:
    cut=t.date.iloc[int(quant*len(t))];tmp=data.copy();flag=tmp.date>=cut
    tmp.loc[flag,['x','y']]=tmp.loc[flag,['y','x']].to_numpy()
    zz=features(tmp,k);pre=data.date<=cut
    checks.append([yr,cut,int(flag.sum()),abs(z[pre]-zz[pre]).max(),np.count_nonzero(z[~pre,1]!=zz[~pre,1])])
    assert checks[-1][3]==0 and checks[-1][4]>0
  models=[('Elo',k,z[n:,1])]
  if k==20:
   bins=np.digitize(z[:,0],[-100,-30,30,100]);cnt=np.bincount(bins[:n],minlength=5);wins=np.bincount(bins[:n],weights=(train.x>train.y),minlength=5)
   for alpha in [.5,1,2]:models.append(('Bayes',alpha,((wins+alpha)/(cnt+2*alpha))[bins[n:]]))
  for m,param,p in models:
   h=p*t.oh;v=(1-p)*t.ov;sel=(np.maximum(h,v)>1.15).values
   returns=np.where(h>=v,t.oh*win,t.ov*(~win))-1.01
   loss=-np.log(np.where(win,p,1-p))
   walk.append([yr,m,param,sum(sel),returns[sel].mean(),returns[sel].sum(),loss.mean(),loss[ok].mean(),loss[~ok].mean() if (~ok).any() else None])
   if (m,param) in [('Elo',20),('Bayes',1)]:
    t[m]=p;t[m+' saldo']=np.where(sel,returns,np.nan)
 details.append(t)
def df(s,r):return pd.DataFrame(r,columns=s.split('|'))
T={'Ventanas':df('Año|Modelo|Parámetro|N|ROI|Saldo|Pérdida total|Con cuota|Sin cuota',walk),'Cobertura':df('Año|Ajuste|Prueba|Con cuota|Sin cuota|Local con cuota|Local sin cuota|Proveedor',cov),'Familia':R,'Máximos':df('Semanas|Z mayor|Crítico 95%|p máximo mínimo|Pr mejor ROI|Mediana mejor ROI',stats),'Temporal':df('Año|Corte|Alterados|Cambio previo|Cambio posterior N',checks),'Partidos':pd.concat(details)}
print(T['Ventanas'].round(4).to_string(index=False));print(T['Cobertura'])
old=a[a[0]=='MLB'].set_index(1);t=details[2].set_index('id')
assert len(old)==2392 and old.index.isin(t.index).all()
same=t.loc[old.index]
assert np.allclose(same.oh,old[8]) and np.allclose(same.ov,old[9])
extra=t[~t.index.isin(old.index)]
print('Extra',extra.h.value_counts().head(),extra.v.value_counts().head())
tr=get(2024);te=get(2025);b=pd.concat([tr,te]);b.release=b.date
z=features(b,20);n=len(tr);bins=np.digitize(z[:,0],[-100,-30,30,100])
pbay=((1+np.bincount(bins[:n],weights=(tr.x>tr.y),minlength=5))/(2+np.bincount(bins[:n],minlength=5)))[bins[n:]]
items=[]
for model,col,base in [('Elo',11,z[n:,1]),('Bayes',14,pbay)]:
 original=pd.Series(base,index=te.index).loc[same.pk].values
 print('diferencia',model,np.max(np.abs(original-old[col].values)))
 for label,sub,p in [('4A',same,old[col].values),('Fecha inicial',same,original),('Reanudación',same,same[model].values),('Agregados',extra,extra[model].values),('Todo 4C',t,t[model].values)]:
  h=p*sub.oh;v=(1-p)*sub.ov;sel=np.maximum(h,v)>1.15
  gain=np.where(h>=v,sub.oh*(sub.x>sub.y),sub.ov*(sub.y>sub.x))-1.01
  items.append([model,label,len(sub),sum(sel),gain[sel].sum(),gain[sel].mean() if sel.any() else None])
T['Puente 2025']=df('Modelo|Paso|Partidos|Selecciones|Saldo|ROI',items)
print(T['Puente 2025'].to_string(index=False),T['Cobertura'].iloc[:,:5])
with pd.ExcelWriter('Auditoria.xlsx',engine='xlsxwriter') as w:
 for name,d in T.items():
  d.to_excel(w,sheet_name=name,index=False);s=w.sheets[name];s.freeze_panes(1,2)
  s.add_table(0,0,len(d),len(d.columns)-1,{'columns':[{'header':c} for c in d],'style':'Table Style Medium 4'})
  for i,c in enumerate(d):
   s.set_column(i,i,28 if c in ['h','v'] else 22,w.book.add_format({'num_format':'0.00%' if c in ['ROI','Umbral','Local con cuota','Local sin cuota','Pr mejor ROI','Mediana mejor ROI'] else '0.000000' if d[c].dtype.kind=='f' else 'General'}))
