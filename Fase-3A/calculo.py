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
results={};heat={};years={};sums={};trans={};distribution={}
for g in games:
 k=int(g[-1]);full=[];cnt=co.Counter();patterns=co.Counter();seq=co.Counter();nn=0;exact=0;matched=0;tr=np.zeros((10,10),dtype=int)
 for t in turns:
  a=data[g,t];turn=ts[t];n=len(a);nn+=n-1
  z=[s for d,s in a];x=np.array([list(map(int,s)) for s in z]);full.append(x)
  add('Cobertura',g,turn,a[0][0],a[-1][0],n,n*k,len(set(z)),n-len(set(z)))
  m=np.sum(x[:-1]==x[1:],axis=1);matched+=int(m.sum());exact+=sum(m==k)
  for j in range(k+1):add('Coincidencias',g,turn,j,int(sum(m==j)),n-1,float(np.mean(m==j)))
  for j in np.flatnonzero(m==k):add('Consecutivos',g,turn,a[j][0],a[j+1][0],z[j])
  counter=co.Counter(z);cnt.update(z)
  by=co.defaultdict(list)
  for i,s in enumerate(z):by[s].append(i)
  for j in range(10**k):
   s=str(j).zfill(k);ii=by[s];add('Códigos',g,turn,s,len(ii),len(ii)/n,*gaps(ii))
  for name,items in [('Histórico',a),('Común',[r for r in a if r[0]>=common])]:
   y=np.array([list(map(int,s)) for _,s in items])
   if name=='Común':assert len(y)==4152
   for j in range(k+1):
    v=y[:,j-1] if j else y.flatten();label='P'+str(j) if j else 'Todas'
    for digit,c in enumerate(freq(v)):add('Frecuencias',g,turn,name,label,digit,int(c),len(v),int(c)/len(v))
    if name=='Histórico':add('Momentos',g,turn,label,len(v),*stat(v))
    elif j:heat[g,t,j]=freq(v)/len(v)
  add('Momentos',g,turn,'Suma',n,*stat(x.sum(axis=1)))
  for j in range(k):
   v=x[:,j];mat=np.bincount(v[:-1]*10+v[1:],minlength=100).reshape(10,10);tr+=mat
   for digit in range(10):
    ii=np.flatnonzero(v==digit);di=np.diff(ii);days=np.diff([dt.date.fromisoformat(a[i][0]).toordinal() for i in ii])
    runs=[len(list(group)) for b,group in itertools.groupby(v==digit) if b]
    add('Intervalos',g,turn,'P'+str(j+1),digit,len(ii),len(di),*stat(di),float(np.mean(days)),max(runs))
    for q1,q2 in zip(ii,ii[1:]):add('Distancias',g,turn,j+1,digit,a[q1][0],a[q2][0],int(q2-q1))
    for b,c in enumerate(mat[digit]):add('Transiciones',g,turn,'P'+str(j+1),digit,b,int(c),int(mat[digit].sum()),float(c/mat[digit].sum()))
  reps=co.Counter(' + '.join(map(str,sorted(co.Counter(s).values(),reverse=True))) for s in z)
  patterns.update(reps)
  for pat,v in reps.items():add('Patrones',g,turn,pat,v,n,v/n)
  dif=np.diff(x,axis=1)
  for label,b in [('Ascendente +1',np.all(dif==1,axis=1)),('Descendente −1',np.all(dif==-1,axis=1)),('Iguales',np.all(dif==0,axis=1))]:
   seq[label]+=int(b.sum());add('Escaleras',g,turn,label,int(b.sum()),n,float(b.mean()))
  for year,r in itertools.groupby(a,key=lambda r:r[0][:4]):
   r=list(r);v=np.array([int(c) for _,s in r for c in s]);c=freq(v)
   years.setdefault((g,year),np.zeros(10,dtype=int));years[g,year]+=c
   add('Anual',g,turn,year,len(r),*map(int,c),*(c/len(v)))
  for j,c in enumerate(np.bincount(x.sum(axis=1),minlength=9*k+1)):add('Sumas',g,turn,j,int(c),n,int(c)/n)
 X=np.vstack(full);N=len(X);v=X.flatten()
 assert len(v)==(79164 if k==3 else 81312)
 for j in range(10**k):
  s=str(j).zfill(k);add('Códigos globales',g,s,cnt[s],N,cnt[s]/N)
 for j in range(k+1):
  u=X[:,j-1] if j else v;lab='P'+str(j) if j else 'Todas'
  for digit,c in enumerate(freq(u)):add('Frecuencias',g,'Global','Histórico',lab,digit,int(c),len(u),int(c)/len(u))
  add('Momentos',g,'Global',lab,len(u),*stat(u))
 for (game,yy),c in years.items():
  if game==g:add('Anual',g,'Global',yy,int(sum(c)//k),*map(int,c),*(c/sum(c)))
 add('Momentos',g,'Global','Suma',N,*stat(X.sum(axis=1)))
 sums[g]=np.bincount(X.sum(axis=1),minlength=9*k+1)
 for j,c in enumerate(sums[g]):add('Sumas',g,'Global',j,int(c),N,int(c)/N)
 for pat,num in patterns.items():add('Patrones',g,'Global',pat,num,N,num/N)
 for lab,num in seq.items():add('Escaleras',g,'Global',lab,num,N,num/N)
 assert tr.sum()==nn*k and sum(sums[g])==N
 trans[g]=tr/tr.sum(axis=1)[:,None]
 results[g]=[N,len(v),len(cnt),nn,int(exact),matched,nn*k,*stat(v)[:3],*stat(X.sum(axis=1))[:3]]
 distribution[g]=patterns
 add('Resumen',g,*results[g])
 print(g,results[g],freq(v),patterns,seq, 'incidencias',len(v)-10*k*4)
 print('Tasas',min(freq(v))/len(v),max(freq(v))/len(v),'mapas',np.min(trans[g]),np.max(trans[g]))
print('heat',np.min(list(heat.values())),np.max(list(heat.values())))
print({s:len(t) for s,t in sheets.items()})
for g in games:
 gap=np.array([r[-1] for r in sheets['Distancias'] if r[0]==g])
 print(g,stat(gap), [(i,int(sum(gap==i))) for i in range(1,4)],max(r[-1] for r in sheets['Intervalos'] if r[0]==g))
 for lo,hi in [(1,1),(2,5),(6,10),(11,20),(21,30),(31,50),(51,100),(101,100000)]:
  a=int(((gap>=lo)&(gap<=hi)).sum());add('Brechas',g,str(lo) if hi==lo else f'{lo}–{hi}' if hi<100000 else '101+',a,len(gap),a/len(gap))
 assert len(gap)==results[g][1]-40*int(g[-1])
 assert sum(gap==1)==results[g][5]
print('anual', min(min(c/sum(c)) for c in years.values()),max(max(c/sum(c)) for c in years.values()))
