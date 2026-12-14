for y in 2022 2023 2025 2026;do echo "MLB$y.json https://statsapi.mlb.com/api/v1/schedule?sportId=1&season=$y&gameType=R";done
for y in 2022 2023;do echo "NBA$y.csv https://fixturedownload.com/download/nba-$y-UTC.csv";done
for l in E0 SP1;do for y in 2425 2526;do echo "$l$y.csv https://www.football-data.co.uk/mmz4281/$y/$l.csv";done;done
