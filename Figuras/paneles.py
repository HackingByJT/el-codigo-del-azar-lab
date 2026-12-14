import openpyxl,csv,fitz
from docx.shared import Inches,Pt
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from reportlab.pdfgen.canvas import Canvas
from reportlab.pdfbase import pdfmetrics as m
def book(k):return openpyxl.load_workbook('../Fase-'+k+'/Laboratorio-'+k+'.xlsx',read_only=True,data_only=True)
w=book('4D')
nba=[v for v in w['Jornadas'].values if v[0]=='NBA 25/26']
sim=[v for v in w['Simulación'].values if v[:2]==('MLB 2026','Elo') and v[3]=='Fija']
rows=list(csv.reader(open('../Fase-3A/datos/daily4evening.csv')))
def fmt(n):return ('%.2f'%n).replace('.',',')
def panel(c,d,y,key):
 if key in ['saldo','roi']:
  f=Canvas('/tmp/'+key+'.pdf',pagesize=(336,174));f.setFont('s',8)
  if key=='saldo':
   for i in range(0,101,25):
    f.setStrokeGray(.78);f.line(28,24+i*1.2,328,24+i*1.2);f.drawRightString(23,21+i*1.2,str(i))
   for i in [0,40,80,120,161]:f.drawCentredString(28+i*1.85,10,str(i))
   for k in [6,7]:
    f.setStrokeGray(0);f.setLineWidth(1.1);f.setDash([] if k==6 else [4,2]);p=f.beginPath();p.moveTo(28,144)
    for i,v in enumerate(nba,1):p.lineTo(28+i*1.85,24+1.2*v[k])
    f.drawPath(p);x=27 if k==6 else 160;f.line(x,166,x+25,166);f.drawString(x+31,163,'Monto fijo' if k==6 else 'Kelly fraccionado')
  else:
   f.setStrokeGray(.5);f.line(83,12,83,160)
   for i,(lab,val) in enumerate([('Elo inicial',6.08),('Corregido',5.27),('Bayes inicial',1.25),('Corregido',-.05)]):
    yy=144-36*i;f.drawRightString(71,yy,lab);f.setFillGray(.6 if i%2==0 else .15);f.rect(83,yy-5,val*32,16,stroke=0,fill=1);f.setFillGray(0);f.drawString(90+max(val,0)*32,yy,fmt(val)+' %')
   f.drawString(80,2,'0');f.drawString(210,2,'Rendimiento neto')
  f.save();pdf=fitz.open('/tmp/'+key+'.pdf');pic='/tmp/'+key+'.png';pdf[0].get_pixmap(matrix=fitz.Matrix(4,4)).save(pic)
  c.drawImage(pic,48,y-163,336,174);d.add_picture(pic,width=Inches(4.5));return y-184
 if key=='annual':
  data=[['Año']+list(map(str,range(10)))]
  for year in range(2020,2026):
   ar=[r[7] for r in rows if r[3]==str(year)];data.append([str(year)]+[str(ar.count(str(j))) for j in range(10)])
 elif key=='tail':data=[['Días por bloque','Interrupción','VaR 95','CVaR 95']]+[[str(r[2]),fmt(r[9]*100)+' %',fmt(r[12]),fmt(r[13])] for r in sim]
 else:data=[r.split('|') for r in key.split('/')]
 sizes=[max(m.stringWidth(r[j],'s',8.4) for r in data)+8 for j in range(len(data[0]))]
 widths=[v+(336-sum(sizes))/len(sizes) for v in sizes];assert sum(sizes)<336,(data[0],sum(sizes))
 t=d.add_table(rows=len(data),cols=len(sizes));t.autofit=False
 for j,z in enumerate(widths):t.columns[j].width=Pt(z*.96)
 for i,row in enumerate(data):
  x=48
  for j,v in enumerate(row):
   g=40 if i==0 else (max(42,min(249,245-(int(v)-18)*7)) if key=='annual' and j else (227 if i%2 else 245))
   ink=255 if g<135 else 0
   c.setFillGray(g/255);c.rect(x,y-13,widths[j]-.6,21,stroke=0,fill=1);c.setFillGray(ink/255);c.setFont('s',8.4);c.drawCentredString(x+widths[j]/2,y-5,v)
   cell=t.cell(i,j);cell.width=Pt(widths[j]*.96);sh=OxmlElement('w:shd');sh.set(qn('w:fill'),('%02X'%g)*3);cell._tc.get_or_add_tcPr().append(sh)
   q=cell.paragraphs[0];q.alignment=1;q.paragraph_format.space_after=Pt(3);run=q.add_run(v);run.font.size=Pt(7 if key=='annual' else 8);run.font.color.rgb=RGBColor(ink,ink,ink);x+=widths[j]
  y-=22
 c.setFillGray(0);return y-15
