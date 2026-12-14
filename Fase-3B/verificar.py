from base import *
import pandas as pd
from scipy.stats import binom
d=pd.read_excel('Laboratorio-3B.xlsx',sheet_name=None)
a=d['Pruebas']
assert len(a)==180 and (a['p sin ajustar']<.05).sum()==17
u=0
for i,(p,q) in enumerate(zip(a['p sin ajustar'],a['p Holm'])):
 u=min(1,max(u,p*(180-i)));assert abs(q-u)<1e-12 and q>.05
for g,r in zip(games,[36,1]):
 assert sum(sum(z==y for (_,z),(_,y) in zip(data[g,t],data[g,t][1:])) for t in turns)==r
x=[int(z[-1])>=5 for _,z in data['Daily 4','Evening']]
assert sum(i!=j for i,j in zip(x,x[1:]))==1967
assert abs(2*binom.cdf(1967,4151,.5)-a.iloc[0]['p sin ajustar'])<1e-10
for _,row in d['Simulación'].iterrows():assert abs(row.iloc[6]-row.iloc[7])<4*row.iloc[8]
print('Verificados los ocho archivos, los 180 ajustes, las repeticiones, las rachas más extremas y las dos colas simuladas.')
