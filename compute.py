"""Rebuild easter_dates_1900_2100.csv/.json. Requires python-dateutil.
Western = Gregorian computus; Orthodox = Julian computus, converted to the Gregorian calendar."""
import csv, json, datetime as D
from dateutil.easter import easter, EASTER_WESTERN, EASTER_ORTHODOX
td = D.timedelta
rows = []
for y in range(1900, 2101):
    w, o = easter(y, EASTER_WESTERN), easter(y, EASTER_ORTHODOX)
    rows.append(dict(year=y, western_easter=w.isoformat(), orthodox_easter=o.isoformat(),
        same_day='yes' if w == o else 'no', days_apart=(o - w).days, weeks_apart=(o - w).days // 7,
        western_ash_wednesday=(w - td(46)).isoformat(), western_palm_sunday=(w - td(7)).isoformat(),
        western_good_friday=(w - td(2)).isoformat(), western_pentecost=(w + td(49)).isoformat(),
        orthodox_clean_monday=(o - td(48)).isoformat(), orthodox_palm_sunday=(o - td(7)).isoformat(),
        orthodox_holy_thursday=(o - td(3)).isoformat(), orthodox_good_friday=(o - td(2)).isoformat(),
        orthodox_pentecost=(o + td(49)).isoformat()))
with open('easter_dates_1900_2100.csv', 'w', newline='') as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0])); wr.writeheader(); wr.writerows(rows)
json.dump(rows, open('easter_dates_1900_2100.json', 'w'), indent=1)
