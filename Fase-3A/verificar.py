from calculo import *
import openpyxl,sqlite3,sys
w=openpyxl.load_workbook('Laboratorio-3A.xlsx',read_only=True)
assert len(w.sheetnames)==19
for s,li in sheets.items():
 tab=w[s];assert tab.max_row==len(li)+2
 for r,t in zip(tab.iter_rows(min_row=3,values_only=True),li,strict=True):
  assert len(r)==len(t)
  for a,b in zip(r,t):
   if isinstance(b,float):assert math.isclose(a,b,rel_tol=1e-12)
   else:assert a==b,(s,r,t)
print('Excel: las 18 hojas de detalle coinciden celda a celda.')
for k in ['Patrones','Coincidencias','Sumas','Brechas','Transiciones','Frecuencias']:
 vals=co.defaultdict(float)
 for r in sheets[k]:vals[r[:-4]]+=r[-1]
 assert all(abs(x-1)<1e-9 for x in vals.values()), k
for r in sheets['Anual']:
 assert sum(r[4:14])==r[3]*int(r[0][-1]) and abs(sum(r[14:])-1)<1e-9
print('Frecuencias normalizadas y totales anuales correctos.')
if len(sys.argv)>1:
 db=sqlite3.connect(Path(sys.argv[1]).resolve().as_uri()+'?mode=ro',uri=True)
 rows=[(g,ts[t],d,z,f[2:],int(i)) for g,t,d,z,f,i in db.execute("select juego,turno,fecha,principales,fuente,localizador from base where juego in ('Pick 3','Daily 4')")]
 assert sorted(rows)==sorted(sheets['Datos'])
 print('Fase 2: las 46.716 filas de origen coinciden con azar.sqlite.')
