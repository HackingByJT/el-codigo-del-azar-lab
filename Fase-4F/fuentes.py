from pathlib import Path as P
import openpyxl as xl, xlsxwriter as x,csv,hashlib,fitz
rows=[]
for k in ['3A','3D','3E','3F']:
 d=P('../Fase-'+k)
 a=list(csv.reader(open(d/('fuentes.csv' if k=='3A' else 'fuentes.tsv')),delimiter=',' if k=='3A' else '\t')) if k in ['3A','3D'] else list(xl.load_workbook(d/f'Laboratorio-{k}.xlsx',read_only=True,data_only=True)['Fuentes'].values)
 for i,(f,u,h,*_) in enumerate(a[1:]):
  t=P(f).stem
  if t=='modelos':continue
  n=1 if k=='3A' else (9 if i<4 else 8) if k=='3E' else 3 if t in 'ES ES2 es10 es5 SELAE'.split() else 4 if t in 'BR4 br6 br11 co3 acuerdo-2-2025'.split() else 7 if t in 'br18 taxes mx3 resp15 resp16 dg7 irs taxco fr4 de3'.split() else 10 if t in ['NBA','MLB','Pinnacle'] else 5 if t in 'CS TS LT PB MM PBTX CashFive_ENG_SPAN LottoTexas_SPAN TexasTwoStep_SPAN FR EJ MX COj'.split() else 6
  rows.append((n,k,f,u,h))
for u in P('../Fase-3C/LEEME.txt').read_text().splitlines():
 if u.startswith('https'):
  f='WinFall.pdf' if 'archives.' in u else u.split('/')[-1]
  rows.append((2 if f=='WinFall.pdf' else 1,'3C',f,u,hashlib.sha256(P('../Fase-3C/fuentes',f).read_bytes()).hexdigest()))
a=P('../Fase-4B/fuentes.txt').read_text().splitlines()
for line in a+[a[0].replace('2022','2024')]:
 f,u=line.split();k='4C' if '2024' in f else '4B'
 h=next((l.split()[0] for l in P('../Fase-'+k+'/datos.sha256').read_text().splitlines() if l.endswith('/'+f.replace('.zip','.csv'))), "Sin huella disponible")
 rows.append((10 if f.endswith('.zip') else 9 if f.startswith(('E0','SP1')) else 8,k,f.replace('.zip','.csv'),u,h))
w=x.Workbook('Fuentes-4F.xlsx');s=w.add_worksheet('Registro');s.freeze_panes(1,3)
for j,width in enumerate([12,10,46,78,75]):s.set_column(j,j,width)
s.write_row(0,0,['Clave','Fase','Archivo de origen','Enlace registrado','SHA-256 del archivo original'],w.add_format({'bold':1,'bg_color':'#163650','font_color':'white'}))
for i,(n,*a) in enumerate(sorted(rows),1):
 s.write_row(i,0,['S'+str(n)]+a)
 if not str(a[2]).startswith('http') or len(str(a[3]))!=64:print(a[:3])
s.autofilter(0,0,i,4);w.close()
p=fitz.open('Informe-4F.pdf');print(i,len(p.get_toc()),max(b[2] for a in p for b in a.get_text('blocks')))
