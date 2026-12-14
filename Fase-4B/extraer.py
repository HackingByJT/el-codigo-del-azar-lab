import pandas as pd,zipfile
for code in ['ma','na']:
 z=zipfile.ZipFile('../Fase-3F/raw/'+code+'.zip')
 a=pd.read_csv(z.open('games.csv'),low_memory=False)
 if code=='ma':
  b=pd.read_csv(z.open('bookmaker_odds.csv'),low_memory=False)
  a=a.query("season_type=='regular'").merge(b.query("market=='moneyline' and price_type=='close'"))
  a=a[((a.season==2026)&(a.bookmaker=='DraftKings'))|((a.season==2023)&(a.bookmaker=='ESPN BET'))]
 else:
  a=a.query("competition=='NBA' and season=='2023-24'").rename(columns={'avg_home_odds':'home_odds','avg_away_odds':'away_odds'})
  a['bookmaker']='Media NBA'
 a[['game_id','date','home_team','away_team','home_score','away_score','home_odds','away_odds','bookmaker']].to_csv('datos/'+code+'.csv',index=False)
 print(a.groupby('bookmaker').size(),a.home_odds.count())
