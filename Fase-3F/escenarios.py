import xlsxwriter as x, pandas as pd
w=x.Workbook('Escenarios.xlsx')
s=w.add_worksheet('Cálculo')
s.freeze_panes(5,1);s.hide_gridlines(2)
h=w.add_format(dict(bg_color='#113850',font_color='white',bold=True,valign='vcenter'))
m=w.add_format(dict(bg_color='#D6EEEB',font_color='#114644',text_wrap=True,valign='vcenter'))
v=w.add_format(dict(bg_color='#FFF1D4',num_format='#,##0.000000'))
n=w.add_format(dict(num_format='#,##0.000000'))
pct=w.add_format(dict(num_format='0.00%'))
s.merge_range('A1:J1','EL CÓDIGO DEL AZAR     /     3F     •     Valor esperado en moneda local',h)
s.merge_range('A2:J2','Amarillo = entrada. C es el costo del boleto. D contiene el cobro bruto medio documentado o modelado en la nota. E añade el importe bruto esperado por todos los componentes ausentes, ponderado por probabilidad y reparto. F contiene el impuesto medio por boleto. G recoge otros gastos unitarios.',m)
s.merge_range('A3:J3','Las celdas vacías impiden calcular el retorno completo. Use cero únicamente si corresponde. H es el cobro adicional que faltaría para cubrir los costos antes de completar E. I y J son escenarios del usuario. No introduzca el bote anunciado como cobro medio.',m)
for i in [1,2]:s.set_row(i,37)
s.set_row(0,26);s.set_row(4,30)
for j,t in enumerate(['Juego','Moneda','Costo','Cobro parcial','Otros cobros','Impuesto','Gastos','Falta para cubrir','VE neto','RTP tras gastos','Qué incluye D']):
 s.set_column(j,j,28 if j==0 else 76 if j==10 else 19);s.write(4,j,t,h)
a=pd.read_excel('../Fase-3D/Laboratorio-3D.xlsx')
for i,(name,_,den,unit,cost,rtp,src,note) in enumerate(a.values,6):
 if name=='Baloto':cost=6000;rtp=(1+0)*sum(__import__('math').comb(5,k)*__import__('math').comb(38,5-k) for k in [0,1])/15401568;note='Solo devolución de la octava categoría, acuerdo de 2025.'
 if name=='LEIDSA Loto Pool':rtp=1812500/(169911*20);note='Escenario secundario de tres categorías. Verificar antes de usar.'
 if name=='Mega-Sena':note='Matriz oficial 6/60. Faltan precio y reparto del sorteo.'
 if name=='La Primitiva':note='Ingresar importes del sorteo. Evitar duplicar reintegros.'
 if name=='Cash Five':rtp=142750/(324632-40600);note='Con canjes sucesivos y máximo íntegro. No añadir el boleto gratis de nuevo.'
 if name=='Lotto Loteka':note='Solo componente fijo. Revisar división del primer premio.'
 if pd.isna(rtp):rtp=0;note='Sin importe cargado. '+note
 d=0 if pd.isna(cost) else rtp*cost
 s.write_row(i-1,0,[name,unit]);s.write('C%d'%i,None if pd.isna(cost) else cost,v);s.write('D%d'%i,d,v)
 for j in range(4,7):s.write_blank(i-1,j,None,v)
 s.write_formula(f'H{i}',f'=IF(COUNT(C{i}:D{i})<2,"",C{i}+F{i}+G{i}-D{i})',n,'' if pd.isna(cost) else cost-d)
 s.write_formula(f'I{i}',f'=IF(COUNT(C{i}:G{i})<5,"",D{i}+E{i}-C{i}-F{i}-G{i})',n,'')
 s.write_formula(f'J{i}',f'=IF(OR(COUNT(C{i}:G{i})<5,C{i}<=0),"",(D{i}+E{i}-F{i}-G{i})/C{i})',pct,'')
 s.write(i-1,10,note,m);s.set_row(i-1,34)
s.data_validation('C6:G18',{'validate':'decimal','criteria':'>=','value':0})
s.set_landscape();s.fit_to_pages(1,1);w.close()
