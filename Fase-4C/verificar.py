import pandas as pd,numpy as np,fitz
s=pd.read_excel('Auditoria.xlsx',sheet_name=None)
d=s['Partidos'];a=d[d.date.str.startswith('2025')]
old=pd.read_csv('datos/F_Cruces.csv').query('liga_1=="MLB"')
u=a.merge(a,on=['h','v','x','y'])
near=u[(pd.to_datetime(u.date_x)-pd.to_datetime(u.date_y)).dt.days.abs()==1]
assert len(near)==38 and set(near.id_x)==set(a.id)-set(old.game_id_2)
assert d.pk.is_unique and d.id.dropna().is_unique
for y,b in d.groupby(d.date.str[:4].astype(int)):
 for m,k in [('Elo',20),('Bayes',1)]:
  q=s['Ventanas'].query('Año==@y and Modelo==@m and Parámetro==@k').iloc[0]
  assert b[m+' saldo'].count()==q.N and np.isclose(b[m+' saldo'].mean(),q.ROI)
assert len(s['Familia'])==68 and s['Familia']['p máximo 1'].min()>.05
assert len(s['Temporal'])==12 and s['Temporal']['Cambio previo'].max()==0
assert len(fitz.open('Informe-4C.pdf'))==3
print('Verificados 38 cruces recuperados, ocho saldos anuales, 68 variantes y 12 controles temporales.')
