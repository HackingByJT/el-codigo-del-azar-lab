from calculo import *
import xlsxwriter
headers={
'Resumen':'Juego|Sorteos|Dígitos|Códigos distintos|Pares vecinos|Código igual|Posiciones iguales|Posiciones cotejadas|Media dígito|Var. dígito|DE dígito|Media suma|Var. suma|DE suma',
'Cobertura':'Juego|Horario|Inicio|Fin|Sorteos|Dígitos|Códigos distintos|Apariciones tras la primera',
'Frecuencias':'Juego|Horario|Periodo|Posición|Dígito|Frecuencia|Total|Proporción',
'Anual':'Juego|Horario|Año|Sorteos|'+'|'.join('N '+str(i) for i in range(10))+'|'+'|'.join('% '+str(i) for i in range(10)),
'Momentos':'Juego|Horario|Variable|N|Media|Varianza|Desv. típica|Mediana|P90|Máximo',
'Sumas':'Juego|Horario|Suma|Frecuencia|Total|Proporción',
'Brechas':'Juego|Pasos|Frecuencia|Total|Proporción',
'Intervalos':'Juego|Horario|Posición|Dígito|Apariciones|Intervalos|Media|Varianza|Desv. típica|Mediana|P90|Máximo|Media días|Racha máx.',
'Patrones':'Juego|Horario|Multiplicidad|Frecuencia|Total|Proporción',
'Escaleras':'Juego|Horario|Tipo|Frecuencia|Total|Proporción',
'Coincidencias':'Juego|Horario|Posiciones iguales|Pares|Total|Proporción',
'Consecutivos':'Juego|Horario|Primera fecha|Segunda fecha|Código',
'Transiciones':'Juego|Horario|Posición|Antes|Después|Frecuencia|Salidas|Proporción',
'Códigos globales':'Juego|Código|Frecuencia|Total|Proporción',
'Códigos':'Juego|Horario|Código|Apariciones|Proporción|Intervalos|Media pasos|Mediana|Mínimo|Máximo',
'Distancias':'Juego|Horario|Posición|Dígito|Desde|Hasta|Pasos',
'Datos':'Juego|Horario|Fecha|Código|Archivo|Fila',
'Fuentes':'Archivo|URL Texas Lottery|SHA-256'}
assert set(headers)==set(sheets)
wb=xlsxwriter.Workbook('Laboratorio-3A.xlsx',{'constant_memory':True,'strings_to_urls':False})
wb.set_properties({'author':'Autor','title':'El código del azar • Laboratorio 3A'})
def fmt(**kw):return wb.add_format({'font_name':'Calibri','font_size':11,'valign':'vcenter',**kw})
night='#102F40';teal='#006F70';paper='#EDF5F4'
title=fmt(bg_color=night,font_color='white',font_size=16,bold=True,indent=1)
head=fmt(bg_color=teal,font_color='white',bold=True,indent=1,text_wrap=True)
link=fmt(font_color=teal,underline=True,bold=True)
styles=[[fmt(bg_color=bg,num_format=n,font_color=night) for n in ['General','0.00%','0.0000']] for bg in ['#FFFFFF',paper]]
ws=wb.add_worksheet('Inicio');ws.hide_gridlines(2);ws.set_column(0,0,26);ws.set_column(1,1,13);ws.set_column(2,2,108);ws.set_row(0,46)
ws.merge_range('A1:C1','El código del azar     /     Texas     •     Estadística descriptiva',title)
ws.merge_range('A2:C2','Autor    /    Corte 12 dic 2026    /    Enlaces a las hojas de detalle. La coma decimal depende de la configuración de Excel.',styles[1][0])
ws.set_row(1,28);ws.write_row(2,0,['Hoja','Filas','Cómo leerla'],head);ws.set_row(2,26)
desc=['Estadísticos poblacionales. DE significa desviación estándar. No se mezclan turnos al formar pares.',
'Fechas y códigos distintos por franja. Day se traduce como Mediodía.',
'Histórico = toda la serie. Común = desde 09/09/2013. P1 es la posición izquierda. Todas agrupa posiciones.',
'N por dígito y porcentaje sobre todas las posiciones de cada fila. Primer y último año pueden ser parciales.',
'P1 a P4, todos los dígitos y suma. Varianza con divisor N. P90 por interpolación lineal.',
'Suma de los dígitos de un sorteo, con denominador de sorteos.',
'Pasos hasta repetir dígito en la misma posición y franja. Un paso significa sorteos consecutivos.',
'Intervalos cerrados en pasos. Media días usa días naturales. La racha incluye el primer sorteo.',
'2 + 1 describe un par y un dígito diferente. Cada fila registra una clase observada.',
'La secuencia abarca todo el código, sin circular de 9 a 0. Iguales también aparece en Patrones.',
'Posiciones con igual valor en dos sorteos consecutivos del mismo horario.',
'Registro de cada repetición inmediata del código completo, incluidos ceros iniciales.',
'Proporción por fila de origen, posición y turno. Salidas excluye el último sorteo de la serie.',
'Todos los códigos posibles con los cuatro horarios reunidos. Incluye ceros observados.',
'Todos los códigos por franja. Vacío en estadísticos de distancia cuando hay menos de dos apariciones.',
'Fechas consecutivas de presencia del dígito en una posición. Pasos son sorteos del mismo horario.',
'Resultado original sin complementos. Consultar el CSV y su fila para rastrear cada sorteo.',
'Archivos con huella verificada. La página de descarga puede cambiar después de este corte.']
for idx,(name,flds) in enumerate(headers.items(),3):
 tab=wb.add_worksheet(name);tab.hide_gridlines(2);tab.freeze_panes(2,2);tab.set_zoom(85);tab.set_tab_color(teal if idx<11 else '#B76830')
 fields=flds.split('|');rows=sheets[name]
 ws.write_url(idx,0,"internal:'"+name+"'!A1",link,name);ws.write(idx,1,len(rows),styles[idx%2][0]);ws.write(idx,2,desc[idx-3],styles[idx%2][0]);ws.set_row(idx,25)
 tab.merge_range(0,0,0,len(fields)-1,name+'    /    Texas',title);tab.set_row(0,34);tab.set_row(1,35);tab.write_row(1,0,fields,head)
 for j,s in enumerate(fields):tab.set_column(j,j,116 if 'URL' in s else 75 if s=='SHA-256' else 27 if s in ['Tipo','Archivo'] else max(13,min(24,len(s)+4)))
 for i,r in enumerate(rows,2):
  assert len(r)==len(fields)
  for j,v in enumerate(r):
   st=1 if fields[j].startswith('%') or fields[j]=='Proporción' else 2 if isinstance(v,float) else 0
   tab.write(i,j,v,styles[i%2][st])
 tab.autofilter(1,0,len(rows)+1,len(fields)-1)
 def paint(start,stop,delta):
  tab.conditional_format(2,start,len(rows)+1,stop,{'type':'3_color_scale','min_type':'num','min_value':.1-delta,'mid_type':'num','mid_value':.1,'max_type':'num','max_value':.1+delta,'min_color':'#75BDBD','mid_color':'#FAF7EB','max_color':'#EDA065'})
 if name=='Anual':paint(14,23,.025)
 if name=='Frecuencias':paint(7,7,.012)
 if name=='Transiciones':paint(7,7,.04)
wb.close()
