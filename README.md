# Western and Orthodox Easter Dates, 1900–2100

Made by DIVELUX (paskamolds.com) — paper baking molds for Easter paska, kulich and panettone in 8, 12 and 15 oz.

A small open dataset: the date of Western (Catholic/Protestant) Easter and Orthodox Easter (Pascha) for every year
from 1900 to 2100, plus the movable days around them that bakers and families plan for: Ash Wednesday,
Palm Sunday, Holy Thursday, Good Friday, Clean Monday and Pentecost. All dates are in the Gregorian (civil) calendar.

| File | What |
|---|---|
| `easter_dates_1900_2100.csv` | 201 rows, one per year |
| `easter_dates_1900_2100.json` | the same data as JSON |
| `compute.py` | script that rebuilds both files |

## Columns

| Column | Meaning |
|---|---|
| `year` | 1900–2100 |
| `western_easter` | Western Easter Sunday (Gregorian computus) |
| `orthodox_easter` | Orthodox Easter Sunday (Julian computus, shown as a Gregorian date) |
| `same_day` | `yes` when both churches celebrate on the same Sunday |
| `days_apart`, `weeks_apart` | how far Orthodox Easter falls after Western Easter (0, 1, 4 or 5 weeks) |
| `western_ash_wednesday` | Easter − 46 days |
| `western_palm_sunday`, `orthodox_palm_sunday` | Easter − 7 days |
| `orthodox_holy_thursday` | Pascha − 3 days (the day many families bake paska and kulich) |
| `western_good_friday`, `orthodox_good_friday` | Easter − 2 days |
| `orthodox_clean_monday` | start of Orthodox Great Lent, Pascha − 48 days |
| `western_pentecost`, `orthodox_pentecost` | Easter + 49 days |

## Quick facts from the data

- Both Easters fall on the same Sunday in 57 of the 201 years (for example 2025, 2028, 2031, 2034).
- When they differ, Orthodox Easter is 1, 4 or 5 weeks later, never earlier.
- In this range Western Easter falls between March 23 and April 25; Orthodox Easter between April 4 and May 8.
- 2027: Western Easter March 28, Orthodox Easter May 2 (5 weeks apart).

## Method

Dates are computed, not copied: `dateutil.easter` with `EASTER_WESTERN` (Gregorian tables) and `EASTER_ORTHODOX`
(Julian tables converted to the Gregorian calendar; the Julian–Gregorian gap is 13 days through February 2100 and
14 days after). Run `python3 compute.py` to reproduce.

## Why a baking company made this

Paska, kulich and panettone are planned backwards from Easter: the dough is started on Holy Thursday or Saturday,
and the loaves go to church in the blessing basket. Knowing the date years ahead helps with ordering, baking schedules
and church or community calendars. More on the dates: https://paskamolds.com/guides/orthodox-easter-dates/

## License

CC0 1.0 — public domain. A link back is appreciated, not required.
