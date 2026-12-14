import openpyxl,fitz,sqlite3,numpy as np,os
c=sqlite3.connect('Maestra.sqlite')
assert c.execute('pragma integrity_check').fetchone()[0]=='ok'
for t,n in c.execute('select tabla,filas from catalogo'):
 assert c.execute('select count(*) from '+t).fetchone()[0]==n
print('Tablas y filas',c.execute('select count(*),sum(filas) from catalogo').fetchone())
a=[*c.execute('select * from F_Cruces')]
idx={(r[0],r[1]):r for r in a}
assert len(idx)==4192
for r in a:
 assert np.isclose(r[10],r[9]/(r[8]+r[9])) and r[6]!=r[7]
 if r[0]=='NBA 2021':assert r[-2]<r[-1]
results={}
for g,m,i,day,side,ev,net0,net in c.execute('select * from F_Selecciones'):
 r=idx[g,i];p=r[{'Elo':11,'Base':12,'Logística':13,'Bayes':14}[m]]
 v=[p*r[8]-1,(1-p)*r[9]-1]
 j=int(side=='Visita')
 assert np.isclose(max(v),ev) and ev>.05 and j==np.argmax(v)
 assert np.isclose((r[8+j] if r[6+j]>r[7-j] else 0)-1.01,net)
 results.setdefault((g,m),[]).append(net)
for r in c.execute('select * from F_Deportes'):
 if r[9]:assert np.isclose(np.mean(results[r[:2]]),r[11])
print('Comprobados 4192 cruces y 9649 decisiones por modelo.')
b=list(c.execute('select * from F_Espana'))
assert len(b)==156 and all(abs(r[2]-r[3]-r[6]-r[7]-r[8])<.001 for r in b)
assert round(sum(r[8] for r in b),2)==-363.72
s=openpyxl.load_workbook('Escenarios.xlsx').active
assert sum(cell.data_type=='f' for row in s for cell in row)==39
pdf=fitz.open('Informe-3F.pdf')
assert len(pdf)==6 and all(max(b[2] for b in p.get_text('blocks'))<583 for p in pdf)
print('156 fechas conciliadas con residuo documentado. 39 fórmulas Excel y 6 páginas comprobadas.')
