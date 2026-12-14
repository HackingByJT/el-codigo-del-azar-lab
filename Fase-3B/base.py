import csv,datetime as dt,hashlib,os,collections as co,itertools,math,json
from pathlib import Path
import numpy as np
os.chdir(Path(__file__).resolve().parent)
games=['Pick 3','Daily 4'];turns=['Morning','Day','Evening','Night'];ts=dict(zip(turns,['Mañana','Mediodía','Tarde','Noche']))
common='2013-09-09';end='2026-12-12'
data={};sheets=co.defaultdict(list)
def add(k,*v):sheets[k].append(v)
def stat(x):
 if not len(x):return [None]*6
 return [float(v) for v in (np.mean(x),np.var(x),np.std(x),np.median(x),np.percentile(x,90),np.max(x))]
def gaps(ii):
 if len(ii)<2:return [0,None,None,None,None]
 ds=np.diff(ii);return [len(ds),float(ds.mean()),float(np.median(ds)),int(ds.min()),int(ds.max())]
def freq(x):return np.bincount(x.flatten(),minlength=10)
for f,url,sha in list(csv.reader(open('fuentes.csv')))[1:]:
 p=Path('datos')/f;assert hashlib.sha256(p.read_bytes()).hexdigest()==sha
 g=games[int(f.startswith('daily'))];k=int(g[-1]);t=f.split('.')[0][len('pick3') if k==3 else len('daily4'):].title()
 a=[]
 for i,r in enumerate(csv.reader(p.open()),1):
  d=dt.date(int(r[3]),int(r[1]),int(r[2])).isoformat();z=''.join(r[4:4+k]);assert z.isdigit() and len(z)==k
  a.append((d,z));add('Datos',g,ts[t],d,z,f,i)
 assert sorted(a)==a and len(set(d for d,z in a))==len(a) and a[-1][0]==end
 data[g,t]=a;add('Fuentes',f,url,sha)
assert len(sheets['Datos'])==46716 and sum(z.startswith('0') for _,_,_,z,_,_ in sheets['Datos'])==4653
