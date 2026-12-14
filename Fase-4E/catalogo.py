from check import *
import xlsxwriter as x,fitz,collections,math
read=lambda f:[s.split('|') for s in Path(f+'.txt').read_text().splitlines()]
h=read('hallazgos');r=read('recursos');f=read('formulas')
print(collections.Counter(row[0] for row in h))
rules={'A':'Demostrar con supuestos','B':'Citar muestra y fecha','C':'Rotular como escenario','D':'Reservar, sin concluir','E':'Descartar o refutar'}
items=[];cache={};src=[]
for i,(l,t,s,n,k,sh,ran) in enumerate(h,1):
 if (k,sh) not in cache:cache[k,sh]=list(ws[k][sh].values)
 b=cache[k,sh];start,end=int(ran.split('-')[0]),int(ran.split('-')[-1])
 assert end<=len(b)
 items.append([f'H{i:02}',l,t,s,n,rules[l],k,sh,ran])
 for j in range(start,end+1):
  src.append([f'H{i:02}',k,sh,j,*b[j-1]])
for i,(k,sh) in enumerate(cache):
 b=cache[k,sh];assert b[0][0] is not None
for t,s,k,file,pg,id0,n in r:
 assert int(id0)<=len(items) and int(pg.split('–')[-1])<=len(fitz.open(Path('../Fase-'+k)/file))
assert all(1<=int(a[-1])<=len(items) for a in f)
assert sum(row[4]<.05 for row in cache['4A','Inferencia'][1:])==17
assert min(row[7] for row in cache['4A','Inferencia'][1:])>.14
assert abs(sum(row[8] for row in cache['3F','España'][1:])+363.72)<.01
assert sum(row[6]>100 for row in cache['4D','Historia'][1:])==1
print('Filas de evidencia',len(src))
w=x.Workbook('Matriz-4E.xlsx')
def sheet(name,cols,rows,widths,height=60):
 s=w.add_worksheet(name);s.hide_gridlines(2);s.freeze_panes(1,2);s.set_row(0,31)
 fmt=w.add_format({'text_wrap':True,'valign':'vcenter','num_format':'General','font_size':10})
 for j,d in enumerate(widths):s.set_column(j,j,d)
 for i,row in enumerate(rows,1):
  s.set_row(i,height)
  for j,v in enumerate(row):s.write(i,j,v,fmt)
 s.add_table(0,0,len(rows),len(widths)-1,{'columns':[{'header':c} for c in cols.split('|')],'style':'Table Style Medium 4'})
 s.set_landscape();s.fit_to_pages(1,0);s.repeat_rows(0);return s
s=sheet('Dictamen','ID|Nivel|Tema|Afirmación evaluada|Alcance o corrección|Uso editorial|Fase|Hoja original|Filas',items,[9,10,19,55,52,23,10,22,12],76)
for letter,color in zip(rules,['#BAE3D8','#D2E6FF','#FFE6AE','#E9DEF6','#FFD2C9']):
 s.conditional_format('B2:B47',{'type':'cell','criteria':'==','value':'"'+letter+'"','format':w.add_format({'bg_color':color,'bold':True})})
sheet('Fórmulas','Concepto|Expresión|Condición|ID',[[*v[:-1],'H'+v[-1]] for v in f],[27,63,53,12])
sheet('Recursos','Tipo|Contenido|Fase|Archivo|Páginas|ID|Instrucción',[[*v[:5],'H'+v[5],v[6]] for v in r],[14,38,10,30,12,10,43])
sheet('Fuentes','Fase|Libro|SHA-256',[[k,v.name,hashlib.sha256(v.read_bytes()).hexdigest()] for k,v in books.items()],[13,36,82],36)
sheet('Campos','Fase|Hoja|Significado de V1, V2, etc.',[[k,sh,' · '.join(f'V{i} {s}' for i,s in enumerate(b[0],1))] for (k,sh),b in cache.items()],[12,24,113],74)
mx=max(map(len,src))
sheet('Extractos','ID|Fase|Hoja|Fila' + ''.join('|V'+str(j) for j in range(1,mx-3)),src,[10,10,20,11]+[24]*(mx-4),48)
w.close()
