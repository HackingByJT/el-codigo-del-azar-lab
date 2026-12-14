import numpy as np,pandas as pd
from math import comb
rng=np.random.default_rng(31213)
D=comb(46,6)
p=np.array([comb(6,k)*comb(40,6-k)/D for k in range(7)])
assert D==9366819 and abs(sum(p)-1)<1e-12
b=np.array([0,0,0,5,150,4000,0])
a=np.array([0,0,0,26.85,807.52,22096,0])
F=np.array([652000,1158000,633383])
J=F.sum()
def df(headers,rows):return pd.DataFrame(rows,columns=headers.split('|'))
t={}
t['Texas']=df('Juego|Costo USD|Probabilidad|Premio USD|VE neto USD|RTP|Margen|Costo total USD|Saldo cobertura USD|Ruina 100 jugadas',[[g,1,1/d,d/2,-.5,.5,.5,d,-d/2,(1-1/d)**100] for g,d in [('Pick 3',1000),('Daily 4',10000)]])
t['Cash WinFall']=df('Aciertos|Probabilidad|Base 3 a 5 USD|Febrero 3 a 5 USD|Aporte base USD|Aporte febrero USD|Casos por 200 mil',zip(range(7),p,b,a,p*b,p*a,p*200000))
t['Auditoría']=df('Método|Desembolso USD|Cobro USD|Resultado USD|ROI',[[s,400000,v,v-400000,v/400000-1] for s,v in [('Cuadro oficial',425640),('Pagos fijos teóricos',p@a*200000),('Pagos fijos sin seis',p@a*200000/(1-p[6]))]])
rows=[];stress=[]
for m in [1000000,1200000,1400000,1600000,2000000]:
 n=200000;N=n+m
 x=rng.multinomial(n,p,100000);y=rng.multinomial(m,p,100000);z=x+y
 pay=x@b+np.where(z[:,6]>0,J*x[:,6]/np.maximum(1,z[:,6]),(x[:,3:6]/np.maximum(1,z[:,3:6]))@F)
 exact=p@b+(J-sum(F*(1-p[6]-p[3:6])**N))/N
 se=pay.std()/n/np.sqrt(len(pay))
 assert abs(pay.mean()/n-exact)<5*se
 rows.append([N,m,1-(1-p[6])**N,exact,exact/2,exact-2,pay.mean()/n,se,np.mean(pay<400000),*np.percentile(pay-400000,[5,50,95])])
 for cost,tax in [(0,0),(.05,0),(.05,.25),(.15,.35)]:
  net=pay-n*(2+cost);net-=tax*np.maximum(net,0)
  stress.append([N,cost,tax,net.mean(),net.mean()/n,np.mean(net<0),np.mean(net<=-200000),net.std()/len(net)**.5])
t['Fondo']=df('Boletos totales|Otros boletos|Prob. de seis global|Cobro teórico USD|RTP efectivo|VE neto USD|Media MC USD|Error MC USD|Prob. pérdida|P5 saldo USD|Mediana saldo USD|P95 saldo USD',rows)
t['Costos']=df('Boletos totales|Extra por boleto USD|Tasa simulada|Saldo medio USD|Neto unitario USD|Prob. pérdida|Prob. perder ≥ 200 mil|Error saldo USD',stress)
t['Reparto']=df('Aciertos|Fondo aprox. USD|Ganadores reales|Pago publicado USD|Con 10% más USD|Con doble USD',[[k,f,w,a[k],b[k]+f/(1.1*w),b[k]+f/(2*w)] for k,f,w in zip([3,4,5],F,[29832,1761,35])])
print(p@b,J,J/(2-p@b),t['Fondo'].round(5).to_string(index=False),t['Costos'].iloc[4:8].round(4).to_string(index=False),sep='\n')
with pd.ExcelWriter('Laboratorio-3C.xlsx',engine='xlsxwriter') as w:
 for name,d in t.items():
  d.to_excel(w,sheet_name=name,index=False);s=w.sheets[name];s.freeze_panes(1,1)
  s.add_table(0,0,len(d),len(d.columns)-1,{'columns':[{'header':c} for c in d],'style':'Table Style Medium 4'})
  for i,c in enumerate(d):
   fmt='0.0000%' if c.startswith(('Prob','ROI','RTP','Margen','Ruina','Tasa')) else '#,##0.000000' if d[c].dtype.kind=='f' else '#,##0'
   s.set_column(i,i,25,w.book.add_format({'num_format':fmt}))
