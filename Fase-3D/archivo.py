import sqlite3,shutil,hashlib
from pathlib import Path
c=sqlite3.connect('../Fase-2/azar.sqlite')
links=dict(l.split() for f in ['enlaces','mas','otros'] for l in open(f))
with open('fuentes.tsv','w') as w:
 print('Archivo','Enlace','SHA256',sep='\t',file=w)
 def save(f,url):
  d=Path('fuentes')/f.name;shutil.copy(f,d);print(f.name,url,hashlib.sha256(d.read_bytes()).hexdigest(),sep='\t',file=w)
 for n in 'concesionarios-de-loterias-electronicas.html MM.html PBTX.pdf RDL.html RDP.html RDQ.html RDT.html COj.html ES.json ES2.json BR4.json DRportal.html'.split():
  u,h=c.execute('select url,sha256 from fuentes where archivo=?',('raw/'+n,)).fetchone()
  f=next(Path('..').glob('Fase-1*/raw/'+n));assert hashlib.sha256(f.read_bytes()).hexdigest()==h;save(f,u)
 for key in 'CS LT TS EJ MX LD PQ PP PT US FR PB'.split():save(Path('raw/'+key+'.html'),links[key])
 for f in Path('raw').glob('*.pdf'):save(f,'https://www.texaslottery.com/export/sites/lottery/Documents/HTP_'+f.name)
