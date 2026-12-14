import pandas as pd,numpy as np
a=pd.read_excel('Validacion.xlsx',sheet_name=None)
b=a['Partidos'];assert (b.prev<b.date).all() and len(b)==6849
for n,d in b.groupby('Serie'):
 assert d.id.is_unique
 if n.startswith('MLB'):
  v=d.dropna(subset=['oh'])
  assert v.game_id.is_unique
  print(n,len(v),len(d),d[d.oh.isna()].groupby('h').size().nlargest(4).to_dict())
  for m in ['Elo','Bayes']:
   p=v[m+' L'];home=p*v.oh;away=(1-p)*v.ov
   side=(home>=away);sel=np.maximum(home,away)>1.15
   won=(side==(v.x>v.y))
   profit=np.where(side,v.oh,v.ov)*won-1.01
   out=a['Retorno'].query('Serie==@n and Modelo==@m').iloc[0]
   assert out.N==sum(sel) and np.isclose(profit[sel].sum(),out.Saldo)
   assert np.isclose(a['Operaciones'].query('Serie==@n and Modelo==@m').Neto.sum(),out.Saldo)
   print(m,'ROI con fechas reanudadas excluidas',profit[sel&(v.date==v.release)].mean())
   print('ROI por mitad', [profit[sel&x].mean() for x in [v.date<=v.date.sort_values().iloc[len(v)//2],v.date>v.date.sort_values().iloc[len(v)//2]]])
 for _,r in a['Precisión'].query('Serie==@n').iterrows():
  q=d.dropna(subset=['oh']);h=q[r.Modelo+' L'];e=q[r.Modelo+' E'].fillna(0)
  real=np.select([q.x>q.y,q.x==q.y],[h,e],default=1-h-e)
  assert np.isclose(-np.log(real).mean(),r['Log con cuotas'])
print('Fechas, identificadores, pérdidas logarítmicas y saldos comprobados.')
