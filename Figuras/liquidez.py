import numpy as np
def Q(x,k=2):return f'{x:,.{k}f}'.replace(',','_').replace('.',',').replace('_','.')
def P(x):return Q(100*x)+' %'
rng=np.random.default_rng(5109)
def liquidity(n):
 x=np.zeros(10000)+n;blocked=np.zeros(10000,bool)
 for i in range(30):
  gain=np.where(rng.random(10000)<.5,2,-2)
  blocked|=x<2;x=np.where(blocked,x,x+gain)
 return [str(n),P(blocked.mean()),P((x==0).mean()),Q(x.mean())]
states=[liquidity(i) for i in (4,8,12,16,20)]
print(states)
