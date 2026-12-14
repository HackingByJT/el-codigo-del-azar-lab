import fitz,pandas as pd,numpy as np
a=pd.read_excel('Laboratorio-3D.xlsx',sheet_name=None)
assert len(a)==7 and len(a['Fuentes'])==27
assert np.allclose(a['Categorías'].groupby('Juego').Probabilidad.sum(),1)
assert np.allclose(a['Dominicana']['RTP suma'],[.72,.42,.30,.72,.24,.30])
assert len(a['España 2025'])==156 and abs(a['España 2025']['Adjudicado EUR'].sum()-761410860.24)<.01
for p in fitz.open('Informe-3D.pdf'):
 print(p.number+1,max(b[2] for b in p.get_text('blocks')))
 assert max(b[2] for b in p.get_text('blocks'))<590
print('Controles correctos')
