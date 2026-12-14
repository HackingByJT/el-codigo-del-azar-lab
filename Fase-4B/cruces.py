import json,hashlib,pandas as pd,numpy as np
from pathlib import Path
from collections import defaultdict
from sklearn.linear_model import LogisticRegression
from scipy.stats import skellam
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
for g,y in [('MLB',2026),('MLB',2023),('NBA',2023)]:
 t=season(g,y)
 o=pd.read_csv('datos/'+('na' if g=='NBA' else 'ma')+'.csv').replace({'Oakland Athletics':'Athletics','LA Clippers':'Los Angeles Clippers'})
 o=o.rename(columns=dict(date='pricedate',home_team='h',away_team='v',home_score='x',away_score='y',home_odds='oh',away_odds='ov'))
 u=t.merge(o,on=['h','v','x','y']);delta=(pd.to_datetime(u.date)-pd.to_datetime(u.pricedate)).dt.days.abs()
 def report(x):return t.id.nunique()-x.id.nunique()
 print(g,y,report(u),report(u[delta<=int(g=='NBA')]))
 u=u[(delta<=int(g=='NBA'))&(u.oh>1)&(u.ov>1)]
 print("sin cuota válida",report(u))
 u=u[~u.id.duplicated(False)&~u.game_id.duplicated(False)]
 print(report(u))
