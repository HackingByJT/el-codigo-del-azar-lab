import pandas as pd,numpy as np,json,hashlib
from collections import defaultdict
from pathlib import Path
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
a=pd.read_csv('datos/F_Cruces.csv')
a=a[a.liga_1=='MLB'].set_index('game_id_2')
t=pd.read_excel('Auditoria.xlsx',sheet_name='Partidos').set_index('id').loc[a.index]
tr=get(2024);te=get(2025);b=pd.concat([tr,te]);n=len(tr)
def calc(b):
 z=features(b,20);bins=np.digitize(z[:,0],[-100,-30,30,100])
 p=((1+np.bincount(bins[:n],weights=(tr.x>tr.y),minlength=5))/(2+np.bincount(bins[:n],minlength=5)))[bins[n:]]
 return pd.DataFrame(dict(Elo=z[n:,1],Bayes=p),index=te.index).loc[t.pk].to_numpy()
new=calc(b);b.release=b.date;old=calc(b)
for j,m in enumerate(['Elo','Bayes']):
 x,y=old[:,j],new[:,j];assert np.allclose(y,t[m])
 def choice(p):
  h=p*t.oh;v=(1-p)*t.ov
  return np.where(np.maximum(h,v)>1.15,np.where(h>=v,1,-1),0)
 u,v=choice(x),choice(y)
 print(m,'P cambia, antes, después, salen, entran, cambian lado:',sum(abs(x-y)>1e-12),sum(u!=0),sum(v!=0),sum((u!=0)&(v==0)),sum((v!=0)&(u==0)),sum(u*v<0))
