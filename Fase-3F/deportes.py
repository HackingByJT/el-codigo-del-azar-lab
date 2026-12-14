import numpy as np,pandas as pd
from collections import defaultdict
rng=np.random.default_rng(313)
d=pd.read_csv('base/modelos.csv')
summary=[];ex=[];full=[];trades=[]
def analizar(g,a,models):
 a=a.copy()
 assert a.game_id.is_unique and ((a.home_odds>1)&(a.away_odds>1)).all()
 a['liga']=g
 y=(a.x>a.y).astype(int).values;h=a.home_odds.values;v=a.away_odds.values
 a['Mercado']=v/(v+h);full.append(a)
 def loss(p):return -y*np.log(p)-(1-y)*np.log(1-p)
 for model in ['Mercado']+models:
  p=a[model].values;mh=p*h-1;mv=(1-p)*v-1;loc=mh>=mv;edge=np.maximum(mh,mv);ok=edge>.05
  gain=(np.where(loc,h*y,v*(1-y))-1)*ok;net=gain-.01*ok
  diff=loss(p)-loss(a.Mercado.values)
  t=pd.DataFrame(dict(date=a.fecha,net=net,s=ok.astype(int),delta=diff,n=1)).groupby('date').sum()
  w=rng.multinomial(len(t),np.ones(len(t))/len(t),size=5000)
  lo,hi=np.percentile(w@t.delta/(w@t.n),[2.5,97.5])
  record=[g,model,len(y),np.mean((p>.5)==y),loss(p).mean(),diff.mean(),lo,hi,np.mean(1/h+1/v-1),sum(ok)]
  if sum(ok):
   ci=np.percentile((w@t.net)/(w@t.s),[2.5,97.5])
   record.extend([gain.sum()/sum(ok),net.sum()/sum(ok),*ci,net.sum()])
   for i in np.where(ok)[0]:trades.append([g,model,a.game_id.iloc[i],a.fecha.iloc[i],'Local' if loc[i] else 'Visita',edge[i],gain[i],net[i]])
  summary.append(record)
for g in ['MLB','NBA']:
 a=pd.read_csv('base/'+g+'.csv')
 b=d[d.liga==g].copy()
 r=b.merge(a,on=['home_team','away_team'])
 dt=(pd.to_datetime(r.date)-pd.to_datetime(r.fecha)).dt.days
 r=r[(dt.abs()<=1)&(r.x==r.home_score)&(r.y==r.away_score)&(r.home_odds>1)&(r.away_odds>1)]
 keys=['fecha','home_team','away_team','x','y']
 r=r[~r.duplicated(keys,False)&~r.duplicated('game_id',False)]
 ex.append(b.merge(r[keys],how='left',indicator=True).query("_merge=='left_only'"))
 print(g,len(b),len(r),dt.loc[r.index].value_counts().to_dict())
 analizar(g,r,['Base','Elo','Logística','Bayes'])
z=pd.read_csv('base/Pinnacle.csv').sort_values('tipoff_utc').rename(columns={'home_score':'x','away_score':'y','match_id':'game_id'})
z['fecha']=z.tipoff_utc.str[:10];z['date']=z.fecha
elo=defaultdict(float)
for day,b in z.groupby('fecha'):
 for i,r in b.iterrows():
  z.loc[i,'Elo']=1/(1+10**(-(elo[r.home_team]-elo[r.away_team]+35)/400))
 for i,r in b.iterrows():
  v=20*((r.x>r.y)-z.loc[i,'Elo']);elo[r.home_team]+=v;elo[r.away_team]-=v
z=z[(z.fecha>='2021-03-01')&(z.fecha<='2021-05-16')&(z.home_odds>1)&(z.away_odds>1)]
assert (z.quote_time_utc<z.tipoff_utc).all()
analizar('NBA 2021',z,['Elo'])
res=pd.DataFrame(summary,columns='Liga|Modelo|Partidos|Acierto|Log loss|Delta|IC delta inf|IC delta sup|Margen|Selecciones|ROI bruto|ROI neto|IC ROI inf|IC ROI sup|Saldo'.split('|'))
print(res[['Liga','Modelo','Partidos','Log loss','Selecciones','ROI neto','IC ROI inf','IC ROI sup']].round(5).to_string(index=False))
T={'Deportes':res,'Cruces':pd.concat(full)[['liga','game_id','fecha','date','home_team','away_team','x','y','home_odds','away_odds','Mercado','Elo','Base','Logística','Bayes','quote_time_utc','tipoff_utc']],'Selecciones':pd.DataFrame(trades,columns=['Liga','Modelo','ID','Fecha','Lado','VE','Bruto','Neto']),'Sin cruce':pd.concat(ex)}
