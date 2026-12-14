import zipfile,pandas as p
d=p.read_excel('../Fase-3E/Laboratorio-3E.xlsx',sheet_name='Pronósticos')
d=d[d.Liga.isin(['NBA','MLB'])].pivot(index=['Liga','Fecha','Local','Visita','Puntos L','Puntos V'],columns='Modelo',values='P local').reset_index()
d.columns=['liga','fecha','home_team','away_team','x','y']+list(d.columns[6:])
d=d.replace('LA Clippers','Los Angeles Clippers')
d.to_csv('base/modelos.csv',index=False)
for code,league in [('ma','MLB'),('na','NBA')]:
 a=p.read_csv(code+'g')
 if code=='ma':
  b=p.read_csv('mab').query("market=='moneyline' and price_type=='close'")
  a=a[a.season_type=='regular'].merge(b,on='game_id')
 else:a=a.rename(columns={'avg_home_odds':'home_odds','avg_away_odds':'away_odds'})
 a[['game_id','date','home_team','away_team','home_score','away_score','home_odds','away_odds']].to_csv('base/'+league+'.csv',index=False)
z=zipfile.ZipFile('raw/ns.zip')
a=p.read_csv(z.open('matches.csv'));b=p.read_csv(z.open('odds_moneyline.csv')).query("bookmaker=='Pinnacle Sports' and phase=='prematch'")
b=b.merge(a[['match_id','tipoff_utc']]);b=b[b.quote_time_utc<b.tipoff_utc].sort_values('quote_time_utc').drop_duplicates('match_id',keep='last')
a.merge(b,how='left',on=['tipoff_utc','match_id']).to_csv('base/Pinnacle.csv',index=False)
