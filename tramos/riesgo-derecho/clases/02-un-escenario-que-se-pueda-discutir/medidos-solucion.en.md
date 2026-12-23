---
original: 269761b05a75
---
# The three events, with their sums

## 1. The same measure

| Problem | Times a year | Hours each time | Hours a year |
|---|---|---|---|
| Double upload | 4 ÷ 2 = **2** | 48 ÷ 4 = **12** | **24** |
| Platform down | 18 ÷ 2 = **9** | 1,620 ÷ 18 = **90** | **810** |
| Lost database | 18 ÷ (10 × 2) = **0.9** | 14,400 ÷ 18 = **800** | **720** |

If the lost database gave you 9 a year, you counted ten schools’ cases as if they belonged to one.

## 2. The colour and the two orders

| Problem | Cell | Colour |
|---|---|---|
| Double upload | Medium and medium | Yellow |
| Platform down | Medium and medium | Yellow |
| Lost database | Low and high | Yellow |

- **By hours a year:** platform (810), database (720), double upload (24).
- **By worst case:** database (800), platform (90), double upload (12).

The first order says where most work goes in the long run. The second, which blow is the biggest. It changes because the database is lost only rarely and each time costs almost nine times as much as an outage. It also goes over the limit: 800 is more than 300, so **a single occurrence can close the school**. The 720 does not show it: it is an average between years of 0 hours and years of 800 or more.

The colour put all three together. It hid that the double upload and the platform, in the same cell, stand at 24 and 810 hours a year. It also hid that one of the three goes over the limit. The numbers say everything the colour said; what the colour gives you is a quick view when there are many risks.

## 3. With a range

| Problem | Times a year | Hours each time | Hours a year |
|---|---|---|---|
| Double upload | 1 to 3 | 12 | 12 to 36 |
| Platform down | 7 to 11 | 90 | 630 to 990 |
| Lost database | 6 ÷ 10 = 0.6 to 12 ÷ 10 = 1.2 | 800 | 480 to 960 |

- **Platform and database overlap** between 630 and 960: with this data we cannot tell which goes first by hours a year. The order flipped from one year to the next: in year 1 the platform cost more (990 against 480) and in year 2 the database did (960 against 630). What would decide it is having more years of both records, or knowing whether this school loses its database more or less often than the others: for example, whether it has a copy that has already been tested.
- **The double upload goes last.** Its maximum, 36, is lower than the other minimums.
- **The order by worst case still holds:** 800, 90 and 12. It does not depend on how many times it happens.
- **With year 2** the database moves to “medium” (1.2 times) and ends up in red. The platform, at 7 times, stays yellow. The risk of the database did not leap: the number crossed a cut-off point in the matrix.

## 4. One possible note

> First, the loss of the database: a single occurrence costs about 800 hours and we can withstand 300. Then, the platform outages: between 630 and 990 hours a year. We do not know which of the two costs more a year, because the ranges overlap. I would ask whether we have a copy of the database and whether anyone has tested it.

Putting the platform first is also valid if the note says by what criterion, for example that it has already happened 18 times here, and warns that the other one can close the school. Saying it goes first because it costs more a year is not valid: that is not known. Saying that it added up to more on average over these two years, 810 against 720, is valid if the note makes clear that the order changed from one year to the next.
