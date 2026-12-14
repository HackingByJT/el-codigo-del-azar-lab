import pandas as pd,sqlite3,zipfile
db=sqlite3.connect('file:../Fase-4A/Maestra-4A.sqlite?mode=ro',uri=True)
for t in ['E_Pronosticos','F_Cruces']:
 pd.read_sql('select * from '+t,db).to_csv('datos/'+t+'.csv',index=False)
z=zipfile.ZipFile('../Fase-3F/raw/ma.zip')
a=pd.read_csv(z.open('games.csv'),low_memory=False);b=pd.read_csv(z.open('bookmaker_odds.csv'),low_memory=False)
a=a.query("season_type=='regular' and season>=2023").merge(b.query("market=='moneyline' and price_type=='close'"))
a=a[((a.season==2026)&(a.bookmaker=='DraftKings'))|((a.season<2026)&(a.bookmaker=='ESPN BET'))]
a[['game_id','date','home_team','away_team','home_score','away_score','home_odds','away_odds','bookmaker']].to_csv('datos/odds.csv',index=False)
