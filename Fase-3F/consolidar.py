import sqlite3,openpyxl as xl,glob,re,unicodedata,os
from pathlib import Path
p=Path('Maestra.sqlite')
import sys
if p.exists() and '--agregar' not in sys.argv:p.unlink()
db=sqlite3.connect(p)
db.execute('create table if not exists catalogo(fase,hoja,tabla,filas,libro)')
def clean(s):return re.sub('[^a-zA-Z0-9]+','_',unicodedata.normalize('NFKD',str(s)).encode('ascii','ignore').decode()).strip('_')
for l in ('F' if '--agregar' in sys.argv else 'ABCDEF'):
 f=glob.glob(('../Fase-3'+l+'/' if l!='F' else '')+'Laboratorio-3'+l+'.xlsx')[0]
 for i,s in enumerate(xl.load_workbook(f,read_only=True,data_only=True)):
  if l=='A' and i==0:continue
  r=iter(s.values);heads=next(r);t=l+'_'+clean(s.title)
  cols=','.join('"'+clean(n)+'_'+str(j+1)+'"' for j,n in enumerate(heads))
  db.execute('create table '+t+'('+cols+')')
  db.executemany('insert into '+t+' values ('+','.join('?' for n in heads)+')',r)
  db.execute('insert into catalogo values (?,?,?,?,?)',(l,s.title,t,db.execute('select count(*) from '+t).fetchone()[0],os.path.basename(f)))
 db.commit();print(l,db.execute('select count(*),sum(filas) from catalogo').fetchone(),flush=True)
assert db.execute('pragma integrity_check').fetchone()==('ok',)
