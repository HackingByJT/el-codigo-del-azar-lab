import glob,openpyxl as xl,hashlib
from pathlib import Path
books={p:next(Path('../Fase-'+p).glob('Laboratorio*.xlsx' if p.startswith('3') or p=='4D' else '*.xlsx')) for p in '3A 3B 3C 3D 3E 3F 4A 4B 4C 4D'.split()}
ws={k:xl.load_workbook(v,read_only=True,data_only=True) for k,v in books.items()}
