import pandas as pd,numpy as np,hashlib
d=pd.read_excel('Laboratorio-3E.xlsx',sheet_name=None)
for f,url,h in d['Fuentes'].values:assert hashlib.sha256(open('datos/'+f,'rb').read()).hexdigest()==h
p=d['Pronósticos']
assert np.allclose(p[['P local','P empate','P visita']].sum(axis=1),1)
for _,(g,m,n,acc,ll,bs,*_) in d['Resultados'].iterrows():
 x=p[(p.Liga==g)&(p.Modelo==m)]
 assert len(x)==n
 a=x[['P local','P empate','P visita']].fillna(0).values
 y=np.sign(x['Puntos V']-x['Puntos L']).values+1
 assert np.isclose((a.argmax(1)==y).mean(),acc) and np.isclose(-np.log(a[np.arange(n),y]).mean(),ll)
 assert np.isclose(((a-np.eye(3)[y])**2).sum()/n,bs)
assert d['Cobertura'].Usados.sum()==4419
for g,b in d['Ensayo'].groupby('Liga'):
 x=p[(p.Liga==g)&(p.Modelo=='Logística')]
 y=np.sign(x['Puntos V']-x['Puntos L']).values+1
 assert np.allclose(((b['Índice']==y)*b.Cuota-1.01)*b.Incluida,b['Saldo fijo'])
print(len(p),'pronósticos comprobados. Métricas, saldos fijos de logística y archivos de origen verificados.')
