import openpyxl as xl,xlsxwriter as x,fitz
from reportlab.pdfgen.canvas import Canvas
w=xl.load_workbook('../Fase-4D/Laboratorio-4D.xlsx',read_only=True,data_only=True)
a=[r for r in w['Jornadas'].values if r[0]=='NBA 25/26']
v=[100]+[r[6] for r in a]
c=Canvas('Curva.pdf',pagesize=(336,134));c.setFont('Helvetica',8)
for y in [0,25,50,75,100]:
 c.setStrokeGray(.8);c.line(24,19+y*.94,328,19+y*.94);c.drawRightString(20,16+y*.94,str(y))
for i in [0,40,80,120,161]:c.drawCentredString(24+i*1.87,7,str(i))
c.setStrokeGray(0);c.setLineWidth(1.2)
for i in range(161):c.line(24+i*1.87,19+v[i]*.94,24+(i+1)*1.87,19+v[i+1]*.94)
c.setDash(2,3);c.line(269,19,269,116);c.drawCentredString(267,122,'Fecha 131');c.save()
pdf=fitz.open('Curva.pdf');pdf[0].get_pixmap(matrix=fitz.Matrix(4,4)).save('curva.png')
b=x.Workbook('Capital-5G.xlsx');s=b.add_worksheet('NBA');h=b.add_format(dict(bg_color='#18374A',font_color='white',bold=True));n=b.add_format({'num_format':'0.00'});p=b.add_format({'num_format':'0.00%'})
s.set_column('A:I',17);s.freeze_panes(5,1);s.merge_range('A1:I1','El código del azar    /    NBA 2025–26    •    Elo    /    Monto fijo',h)
s.write('A2','Capital inicial');s.write('B2',100);s.data_validation('B2',{'validate':'decimal','criteria':'>','value':0})
s.merge_range('A3:I3','Modifica B2 para explorar otra trayectoria. Una unidad por selección y gasto de 0,01. La interrupción es definitiva.')
s.merge_range('A4:I4','B y C describen la lista original. Desde el primer día sin fondos la cuenta deja de aplicar resultados. Fuente • Laboratorio 4D, Jornadas.')
s.write_row(4,0,['Fecha','Selecciones','Neto previsto*','Requerido','Se financia (1)','Financiadas','Capital','Máximo','Caída'],h);s.write('C5','Neto histórico',h)
peak=100
for i,r in enumerate(a,6):
 s.write_row(i-1,0,[r[2],r[3],r[4]]);prev='B$2' if i==6 else f'G{i-1}';ok=int(i<=136);peak=max(peak,r[6])
 assert abs(v[i-6]+ok*r[4]-r[6])<1e-7
 for j,(f,val,fmt) in enumerate([(f'B{i}*1.01',r[3]*1.01,n),(f'--({prev}+1E-10>=D{i})'+(f'*E{i-1}' if i>6 else ''),ok,None),(f'E{i}*B{i}',ok*r[3],None),(f'{prev}+C{i}*E{i}',r[6],n),(f'MAX(B$2,G$6:G{i})',peak,n),(f'1-G{i}/H{i}',1-r[6]/peak,p)]):s.write_formula(i-1,j+3,'='+f,fmt,val)
s.write('A167','Resumen',h)
for col,f,val,fmt in [('B','SUM(B6:B166)',845,None),('F','SUM(F6:F166)',665,None),('G','G166',.18,n),('I','MAX(I6:I166)',1-.18/106.77,p)]:s.write_formula(col+'167','='+f,fmt,val)
ch=b.add_chart({'type':'line'});ch.add_series({'values':'=NBA!$G$6:$G$166','name':'Capital al cierre'});ch.set_x_axis({'name':'Jornada'});ch.set_legend({'none':True});s.insert_chart('K3',ch)
for k in ['Historia','Simulación','Estrés']:
 t=b.add_worksheet(k);t.freeze_panes(1,2);t.set_column('A:Q',23)
 for i,row in enumerate(w[k].values):
  if not i:labels=row;t.write_row(0,0,row,h);continue
  for j,y in enumerate(row):t.write(i,j,y,(p if labels[j].startswith(('P ','ROI','Caída','Exposición','Fracción')) else n) if type(y)==float else None)
 t.autofilter(0,0,i,len(row)-1)
b.close()
