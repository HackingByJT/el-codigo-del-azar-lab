import pandas as pd,numpy as np,sqlite3,hashlib,zipfile,io,math,os,sys
from pathlib import Path
from scipy.stats import chi2,binomtest,hypergeom
from scipy.special import comb
z=zipfile.ZipFile(sys.argv[1] if len(sys.argv)>1 else '../Fase-3-cerrada.zip')
b=z.read('Fase-3-integrada.zip')
assert hashlib.sha256(b).hexdigest()=='1b90f1107847db2ce85a47d8723cb16b569357ff4feec4ada232ec8053040675'
q=zipfile.ZipFile(io.BytesIO(b))
f=Path('Maestra-4A.sqlite');f.write_bytes(q.read('Fase-3F/Maestra.sqlite'))
c=sqlite3.connect(f)
def rows(t):return c.execute('select * from '+t).fetchall()
T={}
def store(name,h,data):T[name]=pd.DataFrame(data,columns=h.split('|'))
audit=[]
for fase,title,t,n,book in rows('catalogo'):
 if fase=='A':
  r=c.execute('select * from '+t+' where rowid=1').fetchone()
  assert r[0] in ['Juego','Archivo']
  c.execute('delete from '+t+' where rowid=1')
  for i,(_,col,*_) in enumerate(c.execute('pragma table_info('+t+')').fetchall()):
   c.execute(f'alter table {t} rename column "{col}" to "{r[i]}_{i+1}"')
  c.execute('update catalogo set filas=filas-1 where tabla=?',(t,))
 m=c.execute('select count(*) from '+t).fetchone()[0];assert m==n-(fase=='A')
 audit.append([t,n,m,n-m])
c.commit();assert c.execute('pragma integrity_check').fetchone()[0]=='ok'
store('Catálogo','Tabla|Antes|Después|Encabezados',audit)
a=pd.DataFrame(rows('A_Datos'));assert len(a)==46716 and not a.duplicated([0,1,2]).any()
tx={};summary=[]
for g,h in a.groupby(0):
 k=int(g[-1]);rep=pairs=dup=0;allv=[]
 for t,d in h.groupby(1):
  v=d.sort_values(2)[3].tolist()
  x=np.array([list(map(int,s)) for s in v])
  assert x.shape==(len(d),k)
  tx[g,t]=x;allv.extend(x.ravel())
  rep+=sum(i==j for i,j in zip(v,v[1:]));pairs+=len(v)-1;dup+=sum(len(set(s))<k for s in v)
 old=next(i for i in rows('A_Resumen') if i[0]==g)
 assert old[1]==len(h) and old[5]==rep and np.allclose(old[8:11],[np.mean(allv),np.var(allv),np.std(allv)])
 summary.append([g,len(h),pairs,rep,dup,np.mean(allv),np.var(allv)])
store('Texas','Juego|Sorteos|Pares|Repetidos|Con duplicados|Media|Varianza',summary)
def chis(v,e,df):return chi2.sf(np.sum((v-e)**2/e),df)
def indep(x,y):
 v=np.histogram2d(x,y,bins=np.arange(11))[0];return chis(v,np.outer(v.sum(1),v.sum(0))/len(x),81)
tests=[]
for g,t,pos,kind,n,s,p,adj,_ in rows('B_Pruebas'):
 if t=='Todos':
  r=next(i for i in summary if i[0]==g);k=int(g[-1])
  if kind=='Código consecutivo':v=binomtest(r[3],r[2],10.**-k).pvalue
  else:v=binomtest(r[4],r[1],1-math.prod((10-j)/10 for j in range(k))).pvalue
 else:
  X=tx[g,t];x=X[:,int(pos[0])-1];N=len(x)
  if kind=='Entre posiciones':v=indep(x,X[:,int(pos[-1])-1])
  elif kind=='Entre sorteos':v=indep(x[:2*(N//2):2],x[1::2])
  elif kind=='Uniformidad':v=chis(np.bincount(x),N/10,9)
  elif kind=='Cambios de grupo':v=binomtest(np.count_nonzero(np.diff(x//5)),N-1,.5).pvalue
  elif kind=='Espera':
   u=x[:N//11*11].reshape(-1,11);w=[next((j for j,a in enumerate(row[1:]) if a==row[0]),10) for row in u]
   v=chis(np.bincount(w,minlength=11),len(w)*np.r_[.1*.9**np.arange(10),.9**10],10)
  else:
   assert kind=='Ljung-Box'
   l=x-x.mean();z0=l@l
   v=chi2.sf(N*(N+2)*sum((l[j:]@l[:-j]/z0)**2/(N-j) for j in range(1,6)),5)
 tests.append([g,t,pos,kind,p,v,adj])
tests.sort(key=lambda r:r[5]);m=0
for i,r in enumerate(tests):
 m=min(1,max(m,r[5]*(len(tests)-i)));r.extend([m,abs(r[4]-r[5])]);assert abs(m-r[6])<1e-9 and r[-1]<1e-9
store('Inferencia','Juego|Horario|Posición|Prueba|p original|p réplica|Holm original|Holm réplica|Error absoluto',tests)
print(len(tests),max(r[-1] for r in tests),tests[0])
mat=[(69,5,26),(70,5,24),(35,4,35),(54,6,1),(35,5,1),(50,5,66),(50,5,66),(49,6,10),(60,6,1),(56,6,1),(43,5,16),(38,6,1),(31,5,1)]
rr=[]
for r,(n,k,b) in zip(rows('D_Fichas'),mat,strict=True):
 den=round(1/hypergeom.pmf(k,n,k,k)*b)
 assert den==r[2];rr.append([r[0],r[2],den])
store('Combinatoria','Juego|Denominador anterior|Denominador réplica',rr)
assert abs(sum(r[4] for r in rows('F_Baloto'))-sum(hypergeom.pmf(i,43,5,5) for i in range(3,6))*15/16-1/16)<1e-10
assert abs(sum(r[5] for r in rows('F_Baloto'))-.5)<1e-10
esp=rows('F_Espana')
assert all(abs(r[5]-s[4])<.001 for r,s in zip(esp,esp[1:]))
assert round(sum(r[2]-r[3]-r[7] for r in esp)-esp[-1][5]+esp[0][4],2)==-363.72
rng=np.random.default_rng(40401)
prob=hypergeom.pmf(np.arange(7),46,6,6);sim=[]
for r in rows('C_Fondo'):
 N=r[0];v=rng.multinomial(N,prob,50000)
 # Repartir el total por categoría mediante muestreo sin reposición
 left=np.full(len(v),200000);pool=np.full(len(v),N);x=np.zeros_like(v)
 for i in [6,5,4,3]:
  x[:,i]=rng.hypergeometric(v[:,i],pool-v[:,i],left);left-=x[:,i];pool-=v[:,i]
 share=x/np.maximum(v,1)
 pay=x[:,3]*5+x[:,4]*150+x[:,5]*4000+np.where(v[:,6]>0,2443383*share[:,6],652000*share[:,3]+1158000*share[:,4]+633383*share[:,5])
 u=pay/200000;se=u.std()/np.sqrt(len(u))
 sim.append([N,r[3],u.mean(),se,(u.mean()-r[3])/se,r[8],(u<2).mean()])
store('Cash WinFall','Boletos|Media teórica|Media nueva|Error estándar|Desvío en errores|Riesgo previo|Riesgo nuevo',sim)
print(T['Cash WinFall'].round(5).to_string(index=False))
# Precios de fútbol tomados del CSV original
zf=zipfile.ZipFile(io.BytesIO(q.read('Fase-3E.zip')))
fin=[];scores=[]
def check(g,m,dates,p,o,y,orig):
 idx=np.arange(len(y));loss=-np.log(p[idx,y]);assert np.allclose(p.sum(1),1)
 scores.append([g,m,len(y),loss.mean(),((p.argmax(1) if p.shape[1]==3 else (p[:,0]<=.5).astype(int))==y).mean()])
 if orig is None:return
 ev=p*o-1;j=ev.argmax(1);edge=ev[idx,j];gain=(j==y)*o[idx,j]-1
 for cutoff in [0,.05,.1,.15]:
  mask=edge>cutoff;ret=gain[mask]-.01
  if cutoff==.05:assert mask.sum()==orig[0] and abs(ret.mean()-orig[1])<1e-9
  mid=sorted(set(dates))[len(set(dates))//2];early=dates<mid
  days,ix=np.unique(dates,return_inverse=True);counts=np.bincount(ix,weights=mask);profits=np.bincount(ix,weights=(gain-.01)*mask)
  w=rng.multinomial(len(days),np.ones(len(days))/len(days),size=5000)
  ci=np.percentile((w@profits)/(w@counts),[2.5,97.5])
  fin.append([g,m,cutoff,len(ret),ret.mean()+.01,ret.mean(),ret.mean()-.02,gain[mask&early].mean()-.01,gain[mask&~early].mean()-.01,*ci])
e=pd.DataFrame(rows('E_Pronosticos'))
for g,file in [('Premier','E0'),('LaLiga','SP1')]:
 raw=pd.read_csv(zf.open('datos/2425'+file+'.csv')).set_index(['HomeTeam','AwayTeam'])
 for m,b in e[e[0]==g].groupby(1):
  a0=raw.loc[list(zip(b[3],b[4]))];assert (a0.FTHG.values==b[5]).all() and (a0.FTAG.values==b[6]).all()
  y=np.array(['HDA'.index(s) for s in a0.FTR])
  check(g,m,b[2].values,b[[7,8,9]].values,a0[['B365H','B365D','B365A']].values,y,next(((r[2],r[4]) for r in rows('E_Finanzas') if r[:2]==(g,m)),None))
a=pd.DataFrame(rows('F_Cruces'))
for g,b in a.groupby(0):
 for m,i in [('Elo',11),('Base',12),('Logística',13),('Bayes',14),('Mercado',10)]:
  if b[i].isna().all():continue
  p=b[i].values
  check(g,m,b[2].values,np.c_[p,1-p],b[[8,9]].values,(b[6]<b[7]).astype(int).values,next(((r[9],r[11]) for r in rows('F_Deportes') if r[:2]==(g,m) and r[9]),None))
for g,m,n,ll,acc in scores:
 old=next(r for r in rows('E_Resultados' if g in ['Premier','LaLiga'] else 'F_Deportes') if r[:2]==(g,m))
 assert np.isclose(ll,old[4]) and np.isclose(acc,old[3]),(g,m,acc,old[3])
store('Pronósticos','Serie|Modelo|Partidos|Pérdida logarítmica|Acierto',scores)
store('Sensibilidad','Serie|Modelo|Umbral|Jugadas|ROI bruto|ROI costo 1%|ROI costo 3%|Primera mitad 1%|Segunda mitad 1%|IC inferior|IC superior',fin)
print(T['Sensibilidad'].query('Umbral==.05').round(4).to_string(index=False))
with pd.ExcelWriter('Controles.xlsx',engine='xlsxwriter') as w:
 for name,t in T.items():
  t.to_excel(w,sheet_name=name,index=False);s=w.sheets[name];s.freeze_panes(1,2)
  s.add_table(0,0,len(t),len(t.columns)-1,{'columns':[{'header':v} for v in t],'style':'Table Style Medium 4'})
  for i,v in enumerate(t):
   fmt='0.00%' if name=='Sensibilidad' and i not in [0,1,3] else '0.000E+00' if v=='Error absoluto' else '0.00000000' if t[v].dtype.kind=='f' else 'General'
   s.set_column(i,i,27,w.book.add_format({'num_format':fmt}))
