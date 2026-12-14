import fitz
m=fitz.open('Informe-3A.pdf')
m.select([2,3,4,5,8])
m.save('Mapas-3A.pdf',garbage=4,deflate=True)
