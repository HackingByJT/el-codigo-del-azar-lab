from base import *
from scipy.stats import chi2_contingency,chisquare,chi2,binomtest,binom
import pandas as pd
rng=np.random.default_rng(20261213)
rows=[];ci=[];ac=[];mc=[];wait=[]
def test(name,pos,n,s,p):
 rows.append([g,h,pos,name,n,float(s),float(p)])
def exact(name,pos,n,x,q):
 b=binomtest(int(x),n,q);lo,hi=b.proportion_ci()
 test(name,pos,n,x,b.pvalue)
 ci.append([g,h,pos,name,n,x,q,n*q,x/n,lo,hi])
def ind(name,pos,x,y):
 a=np.bincount(x*10+y,minlength=100).reshape(10,10)
 s,p,df,e=chi2_contingency(a)
 assert df==81 and e.min()>5
 test(name,pos,len(x),s,p)
for g in games:
 k=int(g[-1]);N=R=D=M=0
 for t in turns:
  h=ts[t];a=data[g,t];X=np.array([list(map(int,z)) for d,z in a]);n=len(X)
  N+=n;R+=np.all(X[1:]==X[:-1],axis=1).sum()
  D+=np.any(np.diff(np.sort(X))==0,axis=1).sum()
  for j,x in enumerate(X.T):
   pos=str(j+1)
   test('Uniformidad',pos,n,*chisquare(freq(x)))
   ind('Entre sorteos',pos,x[:n//2*2:2],x[1::2])
   for l in range(j+1,k):ind('Entre posiciones',pos+' y '+str(l+1),x,X[:,l])
   z=x-x.mean();r=np.array([np.sum(z[i:]*z[:-i])/np.sum(z*z) for i in range(1,6)])
   ac.append([g,h,pos,*r]);Q=n*(n+2)*sum(r*r/(n-np.arange(1,6)))
   test('Ljung-Box',pos,n,Q,chi2.sf(Q,5))
   v=x>=5;exact('Cambios de grupo',pos,n-1,np.count_nonzero(v[1:]!=v[:-1]),.5)
   b=x[:n//11*11].reshape(-1,11)
   w=np.argmax(np.column_stack([b[:,1:]==b[:,:1],np.ones(len(b),bool)]),axis=1)+1
   obs=np.bincount(w,minlength=12)[1:]
   probs=np.r_[.1*.9**np.arange(10),.9**10]
   test('Espera',pos,len(w),*chisquare(obs,len(w)*probs))
   for i in range(11):wait.append([g,h,pos,str(i+1) if i<10 else '>10',obs[i],len(w)*probs[i]])
 h='Todos';q=10.**-k;M=N-4
 exact('Código consecutivo','Todas',M,R,q)
 exact('Repetición interna','Todas',N,D,1-math.perm(10,k)/10**k)
 sim=rng.binomial(M,q,1000000);tail=(sim>=R).mean()
 mc.append([g,M,R,M*q,*binom.interval(.95,M,q),tail,binom.sf(R-1,M,q),np.std(sim>=R)/1000])
p=np.array([r[-1] for r in rows]);ix=p.argsort();adj=p.copy()
adj[ix]=np.minimum(1,np.maximum.accumulate(p[ix]*np.arange(len(p),0,-1)))
for a,u in zip(rows,adj):a.extend([u,'Sí' if u<=.05 else 'No'])
def df(a,n):return pd.DataFrame(a,columns=n.split('|'))
T=df(rows,'Juego|Horario|Posición|Prueba|N|Estadístico|p sin ajustar|p Holm|Señal').sort_values('p sin ajustar')
S=T.groupby('Prueba').agg(**{'Total':('Juego','size'),'p ≤ 0,05':('p sin ajustar',lambda x:sum(x<=.05)),'Menor p':('p sin ajustar','min'),'Menor p Holm':('p Holm','min'),'Señales':('Señal',lambda x:sum(x=='Sí'))}).reset_index()
tables={'Resumen':S,'Pruebas':T,'Binomial':df(ci,'Juego|Horario|Posición|Prueba|Ensayos|Casos|Prob. teórica|Esperados|Proporción|IC 95% inf.|IC 95% sup.'),'Simulación':df(mc,'Juego|Pares|Casos|Media teórica|P2,5 teórico|P97,5 teórico|Cola MC ≥|Cola exacta ≥|Error estándar MC'),'Correlación':df(ac,'Juego|Horario|Posición|Retardo 1|Retardo 2|Retardo 3|Retardo 4|Retardo 5'),'Esperas':df(wait,'Juego|Horario|Posición|Pasos|Observados|Esperados')}
with pd.ExcelWriter('Laboratorio-3B.xlsx',engine='xlsxwriter') as f:
 fmt=f.book.add_format({'num_format':'0.00000000'})
 for name,d in tables.items():
  d.to_excel(f,sheet_name=name,index=False);s=f.sheets[name];s.freeze_panes(1,1)
  s.add_table(0,0,len(d),len(d.columns)-1,{'columns':[{'header':c} for c in d],'style':'Table Style Medium 4'})
  for j,c in enumerate(d):s.set_column(j,j,26 if c=='Prueba' else 21,fmt if d[c].dtype.kind=='f' else None)
print(S.to_string(index=False),T.head().to_string(index=False),mc,sep='\n')
print(tables['Binomial'].query("Horario=='Todos'").to_string(index=False))
