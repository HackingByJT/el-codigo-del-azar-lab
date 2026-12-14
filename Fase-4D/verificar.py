import pandas as pd,numpy as np
t=pd.read_excel('Laboratorio-4D.xlsx',sheet_name=None)
s=t['Simulación'];assert len(s)==66 and len(t['Estrés'])==77 and len(t['WinFall'])==20
for v in [s,t['WinFall']]:
 for q in ['95','99']:assert (v['CVaR '+q]>=v['VaR '+q]-1e-8).all()
 assert (v['CVaR 99']>=v['CVaR 95']-1e-8).all()
for _,r in t['Historia'].iterrows():
 b=t['Selecciones'];b=b[(b.Serie==r.Serie)&(b.Modelo==r.Modelo)]
 x=y=100;stopped=False;cnt=0
 for _,d in b.groupby('Cobro'):
  if x<len(d)*1.01:stopped=True
  if not stopped:x+=sum(d.Neto);cnt+=len(d)
  y*=1+sum(z.Neto*max(0,min(.01,(z.P*z.Cuota-1.01)/(4*(z.Cuota-1.01)))) for z in d.itertuples())
 assert np.allclose([x,y,cnt],[r['Final fijo'],r['Final Kelly'],r['Jugadas financiadas']])
print('11 saldos por método reproducidos, 66 escenarios deportivos simulados y 20 escenarios de lotería comprobados en sus medidas de cola.')
