"""Controles públicos. Solo biblioteca estándar."""
import csv,math
from pathlib import Path
def rows(path):
 with open(Path(__file__).parent/path,encoding='utf8') as f:return list(csv.reader(f))[1:]
a=rows('Fase-4B/exclusiones.csv')
for r in a:assert int(r[1])==sum(map(int,r[2:7]))
assert sum(int(r[1]) for r in a)==6849 and sum(int(r[6]) for r in a)==5728
for r in rows('Fase-4C/cambios.csv'):assert int(r[3])-int(r[4])+int(r[5])==int(r[7])
assert len(rows('Fase-4E/Dictamen.csv'))==46
assert len(rows('Figuras/Atlas-C.csv'))==30
r=next(r for r in rows('Fase-4D/Estrés.csv') if r[:3]==['MLB 2025','Elo','Combinado'])
assert [round(float(x),2) for x in r[4:6]]==[102.43,95.28]
D=math.comb(46,6)
p=[math.comb(6,k)*math.comb(40,6-k)/D for k in range(7)]
base=sum(u*v for u,v in zip(p,[0,0,0,5,150,4000,0]))
for r in rows('Fase-3C/Fondo.csv'):
 n=int(r[0])
 ev=base+sum(v*(1-(1-p[6]-p[k])**n) for k,v in enumerate([652000,1158000,633383],3))/n
 assert math.isclose(ev,float(r[3]),abs_tol=1e-10)
 print(n,round(ev,6))
print('Controles correctos')
