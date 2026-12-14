import pandas as pd,zipfile
for l,name in [('ma','bookmaker_odds'),('na','closing_odds')]:
 z=zipfile.ZipFile('raw/'+l+'.zip')
 a=pd.read_csv(z.open('games.csv'),low_memory=False)
 print(a.date.max(),a.season.unique()[-4:])
 a=a[(a.date>='2025-01-01')&(a.date<='2026-04-15')]
 if l=='na':a=a[(a.competition=='NBA')&(a.date>='2025-10-20')]
 else:a=a[a.date<'2025-10-01']
 b=pd.read_csv(z.open(name+'.csv'),low_memory=False);b=b[b.game_id.isin(a.game_id)]
 print(len(a),a.home_team.unique()[:40],b.columns.tolist(),b.bookmaker.value_counts().head(6))
 a.to_csv(l+'g',index=False);b.to_csv(l+'b',index=False)
