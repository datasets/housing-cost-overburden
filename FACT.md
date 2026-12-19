# Fact sheet (for the fact check; excluded from DataHub sync)

```sh
python3 - <<'PY'
import csv
r=list(csv.DictReader(open('data/housing-cost-overburden.csv')))
y=sorted((float(x['overburden_rate']), x['country']) for x in r if x['year']=='2025' and x['geo']!='EU27_2020'); print(y[:3], y[-4:])
el=[x for x in r if x['geo']=='EL']; print(max((float(x['overburden_rate']), x['year']) for x in el))
eu=[x for x in r if x['geo']=='EU27_2020']; print(max((float(x['overburden_rate']), x['year']) for x in eu), [x for x in eu if x['year']=='2025'])
print(len(r), len({x['geo'] for x in r}))
PY
```

Expected: 2025 Cyprus 2.4, Albania 2.6, Croatia 3.2; Germany 11.2, Norway 13.5, Denmark 14.7, Greece 26.4. Greece peak 45.5 (2015). EU peak 11.6 (2013), 2025 7.6; below poverty line 29.0, above 3.4. 720 rows, 38 areas (37 countries + EU).
