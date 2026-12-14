import pandas as pd,numpy as np,glob,hashlib
from collections import defaultdict
from scipy.stats import skellam
from sklearn.linear_model import LogisticRegression
rng=np.random.default_rng(31213)
sources=[]
for f in sorted(glob.glob('datos/*csv')):
 n=f.split('/')[1]
 urls=['https://statsapi.mlb.com/api/v1/schedule?sportId=1&season=%s&gameType=R'%y for y in (2024,2025)] if n=='mlb.csv' else ['https://fixturedownload.com/download/nba-'+n[3:7]+'-UTC.csv' if n.startswith('nba') else 'https://www.football-data.co.uk/mmz4281/'+n[:4]+'/'+n[4:]]
 for url in urls:sources.append([n,url,hashlib.sha256(open(f,'rb').read()).hexdigest()])
def data(g):
 if g=='MLB':
  d=pd.read_csv('datos/mlb.csv').iloc[:,:5].replace('Oakland Athletics','Athletics')
  d.columns=['date','h','a','x','y'];d['test']=d.date>='2025';return d
 ds=[]
 for t in [0,1]:
  if g=='NBA':
   a=pd.read_csv('datos/nba%d.csv'%(2024+t));a=a[a['Match Number']!=1231]
   assert len(a)==1230 and (pd.concat([a['Home Team'],a['Away Team']]).value_counts()==82).all()
   x,y=a.Result.str.split(' - ',expand=True).astype(int).values.T
   d=pd.DataFrame(dict(h=a['Home Team'],a=a['Away Team'],x=x,y=y))
  else:
   a=pd.read_csv('datos/'+['2324','2425'][t]+g+'.csv')
   d=pd.DataFrame(dict(h=a.HomeTeam,a=a.AwayTeam,x=a.FTHG,y=a.FTAG))
   if t:
    for key in ['B365','BF','B365C','BFC']:
     for j in 'HDA':d[key+j]=a[key+j]
  d['date']=pd.to_datetime(a.Date,dayfirst=True).dt.strftime('%Y-%m-%d');d['test']=bool(t);ds.append(d)
 return pd.concat(ds).sort_values('date').reset_index(drop=True)
def loss(p,y):return -np.log(p[np.arange(len(y)),y])
def poisson(l,r):
 return np.stack([skellam.sf(0,l,r),skellam.pmf(0,l,r),skellam.cdf(-1,l,r)],axis=1)
metrics=[];pred=[];finance=[];prices=[];paths=[];coverage=[];cal=[]
for g in ['E0','SP1','MLB','NBA']:
 d=data(g);foot=g in ['E0','SP1'];name=dict(E0='Premier',SP1='LaLiga').get(g,g)
 if not foot:assert (d.x!=d.y).all()
 d['res']=np.where(d.x>d.y,0,np.where(d.x==d.y,1,2 if foot else 1))
 stat=defaultdict(lambda:np.zeros(4));feats=[];off=55 if foot else 35
 for day,b in d.groupby('date',sort=True):
  for a in b.itertuples():
   h,v=stat[a.h],stat[a.a];diff=h[0]-v[0]
   feats.append([diff,(h[2]-h[3])/(10+h[1])-(v[2]-v[3])/(10+v[1]),1.5*(h[2]+13)/(h[1]+10)*(v[3]+13)/(v[1]+10)/1.69,1.2*(v[2]+13)/(v[1]+10)*(h[3]+13)/(h[1]+10)/1.69])
  for a,z in zip(b.itertuples(),feats[-len(b):]):
   delta=20*((1 if a.x>a.y else .5 if a.x==a.y else 0)-1/(1+10**(-(z[0]+off)/400)))
   stat[a.h]+=[delta,1,a.x,a.y];stat[a.a]+=[-delta,1,a.y,a.x]
 d[['elo','dif','l','r']]=feats
 train=d[~d.test];test=d[d.test].dropna().copy()
 coverage.append([name,len(train),len(d)-len(train),len(test),train.date.max(),test.date.min(),test.date.max()])
 def X(a):return np.array([a.elo/200,a.dif]).T
 y=test.res.values;n=len(y);u=train.res.value_counts(normalize=True).sort_index().values
 P={'Base':np.tile(u,(n,1)),'Logística':LogisticRegression(C=1).fit(X(train),train.res).predict_proba(X(test))}
 e=1/(1+10**(-(test.elo.values+off)/400))
 if foot:
  l,r=test.l.values,test.r.values
  P['Elo']=np.stack([e*(1-u[1]),np.full(n,u[1]),(1-e)*(1-u[1])],1)
  P['Poisson']=poisson(l,r);P['Bivariada']=poisson(l-.1,r-.1)
  m=.1*np.exp(-l-r)*l*r
  P['Dixon-Coles']=P['Poisson']+np.outer(m,[-1,2,-1])
  for key in ['B365','BF','B365C','BFC']:
   odds=test[[key+j for j in 'HDA']].values
   v=1/odds;P[key]=v/v.sum(1,keepdims=True)
   prices.append([name,key,n,v.sum(1).mean()-1])
  odds=test[['B365'+j for j in 'HDA']].values
  best=np.maximum(odds,test[['BF'+j for j in 'HDA']].values)
  for model in ['Logística','Poisson','Bivariada','Dixon-Coles']:
   p=P[model];ev=p*odds-1;j=ev.argmax(1);k=np.arange(n);a=ev[k,j];o=odds[k,j]
   gains=np.where(j==y,o,0)-1;mask=a>.05;net=(gains-.01)*mask
   f=np.where(mask,np.minimum(.01,.25*a/(o-1)),0)
   bank=100;curve=[bank]
   for date in test.date.unique():
    ix=test.date.values==date;bank*=1+f[ix]@net[ix];curve.append(bank)
   c=np.array(curve)
   finance.append([name,model,mask.sum(),gains[mask].mean(),net.sum()/mask.sum(),bank,max(1-c/np.maximum.accumulate(c))])
   if model=='Logística':
    for row in zip(test.date,test.h,test.a,j,o,a,mask,net,f,(1/best).sum(1)):paths.append([name,*row])
    z=pd.Series(net).groupby(test.date.values).sum().values
    sim=100+rng.choice(z,(20000,len(z))).cumsum(1)
    finance[-1]+=[np.mean(sim.min(1)<=50),np.mean(sim.min(1)<=0),*np.percentile(sim[:,-1],[2.5,97.5])]
  ref='B365'
 else:P['Elo']=np.stack([e,1-e],1);ref='Base'
 bins=lambda a:np.digitize(a.elo.values,[-100,-30,30,100])
 counts=np.ones((5,len(u)));np.add.at(counts,(bins(train),train.res.values),1)
 P["Bayes"]=(counts/counts.sum(1,keepdims=True))[bins(test)]
 dates,groups=np.unique(test.date,return_inverse=True);w=rng.multinomial(len(dates),np.ones(len(dates))/len(dates),size=5000)
 for model,p in P.items():
  assert np.allclose(p.sum(1),1) and p.min()>0
  diff=loss(p,y)-loss(P[ref],y)
  ci=np.percentile((w@np.bincount(groups,weights=diff))/(w@np.bincount(groups)),[2.5,97.5])
  metrics.append([name,model,n,(p.argmax(1)==y).mean(),loss(p,y).mean(),((p-np.eye(len(u))[y])**2).sum(1).mean(),ref,diff.mean(),*ci])
  for lo in range(0,100,10):
   ix=(p[:,0]>=lo/100)&(p[:,0]<(lo+10)/100)
   if ix.any():cal.append([name,model,lo,ix.sum(),p[ix,0].mean(),(y[ix]==0).mean()])
  for row,ps in zip(test.itertuples(),p):pred.append([name,model,row.date,row.h,row.a,row.x,row.y,ps[0],ps[1] if foot else None,ps[-1],1/ps[0]])
def df(h,r):return pd.DataFrame(r,columns=h.split('|'))
T={'Resultados':df('Liga|Modelo|N|Acierto|Log loss|Brier|Referencia|Diferencia|IC inferior|IC superior',metrics),'Cobertura':df('Liga|Entrenamiento|Prueba|Usados|Fin ajuste|Inicio prueba|Fin prueba',coverage),'Finanzas':df('Liga|Modelo|Jugadas|ROI bruto|ROI neto|Capital Kelly|Caída Kelly|Toca 50|Toca cero|P2,5 final|P97,5 final',finance),'Márgenes':df('Liga|Serie|N|Exceso implícito',prices),'Ensayo':df('Liga|Fecha|Local|Visita|Índice|Cuota|VE estimado|Incluida|Saldo fijo|Fracción|Suma inversas',paths),'Calibración':df('Liga|Modelo|Inicio %|N|Pronóstico local|Real local',cal),'Pronósticos':df('Liga|Modelo|Fecha|Local|Visita|Puntos L|Puntos V|P local|P empate|P visita|Cuota justa local',pred),'Fuentes':df('Archivo|Origen|SHA256',sources)}
for name in ['Resultados','Finanzas','Márgenes','Cobertura']:print(T[name].round(5).to_string(index=False))
with pd.ExcelWriter('Laboratorio-3E.xlsx',engine='xlsxwriter') as w:
 for name,d in T.items():
  d.to_excel(w,sheet_name=name,index=False);s=w.sheets[name];s.freeze_panes(1,2)
  s.add_table(0,0,len(d),len(d.columns)-1,{'columns':[{'header':c} for c in d],'style':'Table Style Medium 4'})
  for i,c in enumerate(d):s.set_column(i,i,85 if c in ['Origen','SHA256'] else 27 if c in ['Local','Visita'] else 19,w.book.add_format({'num_format':'0.000000' if d[c].dtype.kind=='f' else 'General'}))
print((T['Ensayo']['Suma inversas']<1).sum())
