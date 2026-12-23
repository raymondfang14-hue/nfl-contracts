# NFL contracts

NFL signings, extensions and restructures since January 2026, in one free CSV file. Every row links to the news report or team announcement it came from.

**[Download nfl-contracts.csv](nfl-contracts.csv)** or see the [dataset page on PlainStats](https://www.plainstatsnfl.com/datasets/nfl-contracts) for the highest-paid deals and typical pay by position.

Also on [Kaggle](https://www.kaggle.com/datasets/raymondfang1324/nfl-contracts-2026-deals-with-sources).

| player | team | deal_type | years | total | per_year | source |
| --- | --- | --- | --- | --- | --- | --- |
| Baker Mayfield | TB | extension | 3 | 165000000 | 55000000 | NFL.com |
| Daniel Jones | IND | signing | 2 | 88000000 | 44000000 | ESPN via TSN |
| Jaxon Smith-Njigba | SEA | extension | 4 | 168800000 | 42200000 | AP via WTOP |

## Load it

Python:

```python
import pandas as pd
deals = pd.read_csv("https://raw.githubusercontent.com/raymondfang14-hue/nfl-contracts/main/nfl-contracts.csv")
```

R:

```r
deals <- read.csv("https://raw.githubusercontent.com/raymondfang14-hue/nfl-contracts/main/nfl-contracts.csv")
```

`gsis_id` is the same player id [nflverse](https://github.com/nflverse/nflverse-data) uses, so you can join the file to its stats.

## Columns

| Column | What it means |
| --- | --- |
| `player` | Player name |
| `gsis_id` | NFL player id, the same one nflverse uses, so you can join this file to nflverse stats |
| `team` | Team that made the deal, even if he was traded or released later |
| `position` | Position |
| `deal_type` | signing (new team, or back with his old team after his deal ran out), extension, or restructure (reworked money or years) |
| `date` | Day the deal was signed, agreed or first reported (YYYY-MM-DD) |
| `date_approximate` | yes when only the month or rough date is known |
| `years` | Years in the deal. For an extension, the years added; for a restructure, the years it covers |
| `last_season` | Last season under contract |
| `total` | Total value in dollars, before incentives where the report separates them. For an extension, the new money |
| `total_is_maximum` | yes when the report gives only an "up to" figure, so the real base value is lower |
| `per_year` | Average per year in dollars: total divided by years, or the figure the report gives |
| `guaranteed` | Total guaranteed money in dollars, as reported |
| `fully_guaranteed` | Money fully guaranteed at signing, in dollars |
| `signing_bonus` | Signing bonus in dollars |
| `comment` | Anything about the row you should know before using it |
| `source` | Who reported it |
| `source_url` | Link to the report |

## Before you use it

- It is not every NFL contract. A deal is added once a named report gives its terms, so many minimum-salary, practice squad and rookie contracts are missing.
- An empty money cell means the figure was not reported. It never means zero.
- Totals marked `total_is_maximum` = yes are "up to" figures with incentives included. Leave them out when you compare base pay.
- There is one row per player. Later trades and cuts are not tracked here.

## Updates

New deals are added on [PlainStats](https://www.plainstatsnfl.com/datasets/nfl-contracts) as they are reported, and this copy checks for changes once a day.

Found a mistake? Open an issue, or email info@plainstatsnfl.com, with a link to the report that shows the right figure.

## License and credit

[CC BY 4.0](LICENSE). Use it for anything, including commercial work, as long as you credit PlainStats with a link:

> PlainStats, NFL Contracts Dataset, https://www.plainstatsnfl.com/datasets/nfl-contracts (CC BY 4.0)

Player ids come from nflverse (CC BY 4.0). PlainStats is an independent fan site, not affiliated with the NFL, the NFLPA or any team.
