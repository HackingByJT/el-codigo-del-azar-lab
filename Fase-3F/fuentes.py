import hashlib,pandas as pd,shutil
from pathlib import Path
u=dict(l.split() for l in open('urls'))
o=pd.read_csv('../Fase-3D/fuentes.tsv',sep='\t').set_index('Archivo').Enlace.to_dict()
with open('fuentes.tsv','w') as file:
 print('Archivo','Origen','SHA256',sep='\t',file=file)
 def add(f,s):print(f,s,hashlib.sha256(Path(f).read_bytes()).hexdigest(),sep='\t',file=file)
 for n in 'br6 br11 br18 co3 rd13 rd15 rd19 rd20 rd21 resp15 resp16 dg7 taxes irs taxco mx3 fr4 de3 es5'.split():
  f='evidencia/'+n+'.html';shutil.copy('raw/'+n,f);add(f,u[n])
 add('evidencia/SELAE.pdf',u['es9'])
 add('evidencia/acuerdo-2-2025.pdf','https://static.baloto.com/static/docs/acuerdo-2-2025.pdf')
 for f in Path('base').iterdir():
  add(f,o.get(f.name,dict(zip(['NBA.csv','MLB.csv','Pinnacle.csv','es10'],[u[n] for n in ['na.zip','ma.zip','ns.zip','es10']])).get(f.name,'Libro 3E, hoja Pronósticos')))
 for f in ['LD','RDP','RDT','RDQ','PP','PT','PQ']:
  n=f+'.html';shutil.copy('../Fase-3D/fuentes/'+n,'evidencia/'+n);add('evidencia/'+n,o[n])
