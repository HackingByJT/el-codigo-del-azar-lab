import pandas as pd,sqlite3
a=pd.read_excel('../Fase-4C/Auditoria.xlsx',sheet_name='Partidos')
print(a[a.date!=a.release][['date','release','Elo saldo','Bayes saldo']])
b=[]
for m in ['Elo','Bayes']:
 for _,r in a[a[m+' saldo'].notna()].iterrows():
  h=r.Elo if m=='Elo' else r.Bayes
  loc=h*r.oh>=(1-h)*r.ov
  b.append(['MLB '+r.date[:4],m,r.date,r.release,r.pk,h if loc else 1-h,r.oh if loc else r.ov,r[m+' saldo']])
c=sqlite3.connect('file:../Fase-4A/Maestra-4A.sqlite?mode=ro',uri=True)
for g,d,h,v,j,o,e,i,z,*_ in c.execute('select * from E_Ensayo'):
 if i:b.append([g+' 24/25','Logística',d,d,h+' / '+v,(e+1)/o,o,z])
for g,i,d,_,h,v,x,y,oh,ov,market,p,*_ in c.execute('select * from F_Cruces'):
 if g!='NBA':continue
 l=p*oh>=(1-p)*ov
 if max(p*oh,(1-p)*ov)>1.05:b.append(['NBA 25/26','Elo',d,d,i,p if l else 1-p,oh if l else ov,(oh if l else ov)*((x>y)==l)-1.01])
pd.DataFrame(b,columns='Serie Modelo Fecha Cobro ID P Cuota Neto'.split()).to_csv('datos/selecciones.csv',index=False)
