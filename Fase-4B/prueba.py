import json,hashlib,pandas as pd,numpy as np
from pathlib import Path
from collections import defaultdict
from sklearn.linear_model import LogisticRegression
from scipy.stats import skellam
for f in ['plan.sha256','datos.sha256']:
 for line in open(f):
  h,n=line.split();assert hashlib.sha256(Path(n).read_bytes()).hexdigest()==h
rng=np.random.default_rng(41326)
def season(g,y):
 if g=='MLB':
  games={}
  for day in json.load(open(f'datos/MLB{y}.json'))['dates']:
   for a in day['games']:
    if a['status']['detailedState'] not in ['Final','Completed Early']:continue
    h,v=[a['teams'][j] for j in ('home','away')]
    d=a['officialDate'];r=max(d,(a.get('resumeDate') or d)[:10])
    if a["gamePk"] in games:r=max(r,games[a["gamePk"]][1])
    games[a['gamePk']]=[d,r,h['team']['name'],v['team']['name'],h['score'],v['score']]
  b=pd.DataFrame(games.values(),columns='date release h v x y'.split())
  b['id']=list(games)
 else:
  a=pd.read_csv(f'datos/{g}{y}.csv')
  if g=='NBA':
   a=a[a['Match Number']!=1231];assert len(a)==1230 and (pd.concat([a['Home Team'],a['Away Team']]).value_counts()==82).all()
   b=a[['Home Team','Away Team']].copy();b.columns=['h','v'];b[['x','y']]=a.Result.str.split(' - ',expand=True).astype(int)
  else:
   b=a[['HomeTeam','AwayTeam','FTHG','FTAG','B365H','B365D','B365A']].copy()
   b.columns='h v x y oh od ov'.split();assert len(b)==380
  b['date']=pd.to_datetime(a.Date,dayfirst=True).dt.strftime('%Y-%m-%d');b['release']=b.date;b['id']=np.arange(len(b))
 return b.replace({'Oakland Athletics':'Athletics','LA Clippers':'Los Angeles Clippers'}).sort_values('date')
summary=[];scores=[];fin=[];logs=[];picks=[]
for g,y0,y1,nm in [('MLB',2025,2026,'MLB 2026'),('MLB',2022,2023,'MLB 2023'),('NBA',2022,2023,'NBA 23/24'),('E0',2425,2526,'Premier 25/26'),('SP1',2425,2526,'LaLiga 25/26')]:
 tr,te=season(g,y0),season(g,y1);assert tr.release.max()<te.date.min()
 foot=g in ['E0','SP1'];offset=55 if foot else 35
 data=pd.concat([tr,te],ignore_index=True)
 stat=defaultdict(lambda:np.zeros(4));queue=defaultdict(list);features=[];last=''
 for day,b in data.groupby('date'):
  for k in sorted(list(queue)):
   if k<day:
    for h,v,x,y,inc in queue.pop(k):
     stat[h]+=[inc,1,x,y];stat[v]+=[-inc,1,y,x]
    last=k
  assert last<day
  for a in b.itertuples():
   h,v=stat[a.h],stat[a.v];gap=h[0]-v[0];p=1/(1+10**(-(gap+offset)/400))
   features.append([gap,p,(h[2]-h[3])/(h[1]+10)-(v[2]-v[3])/(v[1]+10),1.5*(h[2]+13)*(v[3]+13)/(h[1]+10)/(v[1]+10)/1.69,1.2*(v[2]+13)*(h[3]+13)/(v[1]+10)/(h[1]+10)/1.69,last])
   queue[a.release].append((a.h,a.v,a.x,a.y,20*((1 if a.x>a.y else .5 if a.x==a.y else 0)-p)))
 assert data.date.is_monotonic_increasing
 data[['gap','elo','dif','l','r','prev']]=features
 for col in ['gap','elo','dif','l','r']:data[col]=data[col].astype(float)
 data['win']=np.select([data.x>data.y,data.x==data.y],[0,1],default=2 if foot else 1)
 if not foot:assert not (data.x==data.y).any()
 train=data.iloc[:len(tr)];t=data.iloc[len(tr):].copy()
 if not foot:
  o=pd.read_csv('datos/'+('na' if g=='NBA' else 'ma')+'.csv').replace({'Oakland Athletics':'Athletics','LA Clippers':'Los Angeles Clippers'})
  o=o.rename(columns=dict(date='pricedate',home_team='h',away_team='v',home_score='x',away_score='y',home_odds='oh',away_odds='ov'))
  u=t.merge(o,on=['h','v','x','y']);delta=(pd.to_datetime(u.date)-pd.to_datetime(u.pricedate)).dt.days.abs()
  u=u[(delta<=int(g=='NBA'))&(u.oh>1)&(u.ov>1)]
  u=u[~u.id.duplicated(False)&~u.game_id.duplicated(False)]
  t=t.merge(u[['id','oh','ov','pricedate','bookmaker','game_id']],on='id',how='left',validate='one_to_one')
  t['od']=np.nan
 else:t['bookmaker']='Bet365 previa';t['pricedate']=t.date;t['game_id']=t.id
 odds=t[['oh','od','ov'] if foot else ['oh','ov']].to_numpy()
 ok=np.all(odds>1,axis=1);market=1/odds;market/=market.sum(axis=1,keepdims=True)
 pred={};p=t.elo.to_numpy();base=np.bincount(train.win)/len(train)
 pred['Base']=np.tile(base,(len(t),1));pred['Elo']=np.c_[p*(1-base[1]),np.full(len(t),base[1]),(1-p)*(1-base[1])] if foot else np.c_[p,1-p]
 bins=lambda a:np.digitize(a.gap,[-100,-30,30,100])
 counts=np.ones((5,len(base)));np.add.at(counts,(bins(train),train.win.values),1)
 pred['Bayes']=(counts/counts.sum(axis=1,keepdims=True))[bins(t)]
 X=lambda a:np.c_[a.gap/200,a.dif]
 pred['Logística']=LogisticRegression(C=1).fit(X(train),train.win).predict_proba(X(t))
 if foot:
  for name,k in [('Poisson',0),('Bivariada',.1)]:
   l,r=t.l.values-k,t.r.values-k
   pred[name]=np.c_[skellam.sf(0,l,r),skellam.pmf(0,l,r),skellam.cdf(-1,l,r)]
  pred['Dixon-Coles']=pred['Poisson']+np.outer(.1*t.l*t.r*np.exp(-t.l-t.r),[-1,2,-1])
 pred['Mercado']=market
 summary.append([nm,len(tr),len(te),sum(ok),len(te)-sum(ok),train.release.max(),t.date.min(),t.date.max(),(data.date!=data.release).sum()])
 y=t.win.values
 for model,pr in pred.items():
  assert pr[ok].min()>0 and np.allclose(pr[ok].sum(1),1)
  loss=-np.log(pr[np.arange(len(y)),y])
  scores.append([nm,model,loss.mean(),loss[ok].mean(),np.mean(pr[ok].argmax(1)==y[ok]),np.mean((pr[ok]-np.eye(len(base))[y[ok]])**2)*len(base)])
  t[model+' L']=pr[:,0]
  if foot:t[model+' E']=pr[:,1]
  if g!='MLB' or model not in ['Elo','Bayes']:continue
  edge=pr*odds-1;side=edge.argmax(1);idx=np.arange(len(y));value=edge[idx,side];sel=ok&(value>.15)
  raw=np.where(side==y,odds[idx,side],0)-1
  dd=pd.DataFrame(dict(day=pd.to_datetime(t.date),units=sel.astype(int),profit=np.where(sel,raw-.01,0)))
  z=dd.groupby(dd.day.dt.to_period('W-SUN'))[['units','profit']].sum()
  w=rng.multinomial(len(z),np.ones(len(z))/len(z),size=20000)
  rev=dd.profit.sum()/sel.sum();boot=(w@z.profit)/(w@z.units)
  pval=(1+np.sum(boot-rev>=rev))/20001
  fin.append([nm,model,int(sel.sum()),rev+.01,rev,rev-.02,*np.percentile(boot,[2.5,97.5]),pval,0,len(z),dd.profit.sum()])
  for j in np.where(sel)[0]:picks.append([nm,model,t.id.iloc[j],t.date.iloc[j],t.h.iloc[j],t.v.iloc[j],['Local','Visita'][side[j]],pr[j,side[j]],odds[j,side[j]],value[j],raw[j]-.01])
 t['Serie']=nm;logs.append(t)
for pair in [fin[:2],fin[2:]]:
 a,b=sorted(pair,key=lambda r:r[8]);a[9]=min(1,2*a[8]);b[9]=max(a[9],b[8])
def df(s,a):return pd.DataFrame(a,columns=s.split('|'))
T={'Cobertura':df('Serie|Ajuste|Prueba|Con cuotas|Sin cruce|Fin ajuste|Inicio prueba|Fin prueba|Reanudados diferidos',summary),'Retorno':df('Serie|Modelo|N|ROI bruto|ROI neto|ROI costo 3%|IC bajo|IC alto|p unilateral|p Holm|Semanas|Saldo',fin),'Precisión':df('Serie|Modelo|Log total|Log con cuotas|Acierto con cuotas|Brier',scores),'Operaciones':df('Serie|Modelo|ID|Fecha|Local|Visita|Lado|Probabilidad|Cuota|Valor|Neto',picks),'Partidos':pd.concat(logs)}
for k in list(T)[:3]:print(T[k].round(5).to_string(index=False))
with pd.ExcelWriter('Validacion.xlsx',engine='xlsxwriter') as w:
 for k,a in T.items():
  a.to_excel(w,sheet_name=k,index=False);s=w.sheets[k];s.freeze_panes(1,2)
  s.add_table(0,0,len(a),len(a.columns)-1,{'columns':[{'header':v} for v in a],'style':'Table Style Medium 4'})
  for j,v in enumerate(a):
   s.set_column(j,j,28 if v in ['Local','Visita','h','v'] else 22,w.book.add_format({'num_format':'0.00%' if v.startswith(('ROI','IC ','Acierto')) else '0.000000' if a[v].dtype.kind=='f' else 'General'}))
