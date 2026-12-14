"""Salidas agregadas de las 30 franjas del Atlas C. Ejecutar en Figuras."""
import csv,numpy as np
with open('Atlas-C.csv','w',newline='',encoding='utf8') as out:
 w=csv.writer(out)
 w.writerow(['Liga','Desenlace','Grupo','N','Pronóstico','Frecuencia','Wilson inferior','Wilson superior'])
 for code,liga in [('E0','Premier'),('SP1','LaLiga')]:
  rows=list(csv.DictReader(open('../Fase-4B/datos/'+code+'2526.csv',encoding='utf-8-sig')))
  assert len(rows)==380
  p=1/np.array([[float(r['B365'+j]) for j in 'HDA'] for r in rows])
  p/=p.sum(axis=1,keepdims=True)
  for j,k in enumerate('HDA'):
   for g,ix in enumerate(np.split(np.argsort(p[:,j],kind='stable'),5),1):
    x=np.mean([rows[i]['FTR']==k for i in ix])
    z=1.96;den=1+z*z/76;mid=(x+z*z/152)/den;half=z*np.sqrt(x*(1-x)/76+z*z/(4*76**2))/den
    w.writerow([liga,k,g,76,p[ix,j].mean(),x,mid-half,mid+half])
