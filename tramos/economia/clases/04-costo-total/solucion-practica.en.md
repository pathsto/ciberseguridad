---
original: 16df43768a82
---
# A reference solution

Your sentences may be different. The numbers in parts 3 to 8 have to match, apart from rounding. In part 8, your switching value may be for a different figure.

## 1. The list and the definitions

1. For example: data migration, information technology personnel, audits, insurance and decommissioning. Any other five from the list are fine.
2. Of those, the fact sheet has decommissioning (retiring it) and, in part, personnel, inside the maintenance. It doesn’t mention audits or insurance. Migration isn’t listed separately: it may be inside the hours to get it running, which is why it’s worth asking. Line 6 says there are no other costs, so for this exercise they’re worth zero. In a real case, about migration I’d ask whoever looks after the spreadsheet today; about insurance, whoever took it out.
3. Capital: what’s spent at the start. Operating: what it costs to have it running. Maintenance: what’s needed so that it keeps working and other costs don’t appear.
4. The 60 hours, capital. The 40 for the server, operating. The 14 hours, maintenance.
5. Leaving. The Green Book asks for it somewhere else: when it talks about the time horizon, it says that winding down has to be covered as well.

Installing and learning fall under the costs at the start. If you wrote “renewing”, look at the second definition: the fee is paid while the tool is in use, so it’s an operating cost.

## 3. The sheet

| Free software | Calculation | 36 months | 12 months |
| --- | --- | --- | --- |
| Getting it running | 60 × 18 | 1,080 | 1,080 |
| Learning | 20 × 18 | 360 | 360 |
| Server | 40 × months | 1,440 | 480 |
| Maintenance | 14 × 18 × months | 9,072 | 3,024 |
| Retiring it | 10 × 18 | 180 | 180 |
| **Total** | | **12,132** | **5,124** |

| Service | Calculation | 36 months | 12 months |
| --- | --- | --- | --- |
| Setting it up | 8 × 18 | 144 | 144 |
| Learning | 12 × 18 | 216 | 216 |
| First-year fee | 180 × 12 | 2,160 | 2,160 |
| Fee from month 13 | 260 × 24 | 6,240 | 0 |
| Maintenance | 3 × 18 × months | 1,944 | 648 |
| Leaving | 40 × 18 | 720 | 720 |
| **Total** | | **11,424** | **3,888** |

All the prices are marked “pesos” and “January”. The missing formulas, with the cells from the instructions:

```text
Learning (free software):  =20*B3
Server:                    =40*(B1+B2)
Retiring it:               =10*B3
Setting it up:             =8*B3
Learning (service):        =12*B3
First-year fee:            =180*B1
Fee from month 13:         =260*B2
Maintenance (service):     =3*B3*(B1+B2)
Leaving:                   =40*B3
```

**By the other route.** Free software: once, 90 hours, 1,620; per month, 40 + 252 = 292; 1,620 + 292 × 36 = 12,132. Service: once, 60 hours, 1,080; per month, 234 and then 314; 1,080 + 234 × 12 + 314 × 24 = 11,424.

The explanation for the 25 people adds 450 to both. Taking it out doesn’t change the difference.

## 4. What shows and what doesn’t

1. The service, by 708.
2. Free software: 1,440 in invoices and 10,692 in hours. Only 12% of the total arrives on an invoice. Service: 8,400 in invoices, 74%, and 3,024 in hours.
3. They’d choose the free software and think they’re saving 6,960.
4. The 25 hours of explanation, 450 pesos. The service needs 11,874 in total: 8,400 in invoices and 193 hours of work.

## 5. Twelve months

1. The repeated ones change: server, fee and maintenance. Installing, learning and leaving stay the same.
2. 5,124 and 3,888. The service is better, by 1,236.
3. It would give 4,044 and 3,808. Installing and leaving are paid in full, and the service has a different fee in the first year.
4. Free software, 292; service, 314. With each extra month, the free software cuts the difference by 22: it goes from 1,236 at 12 months to 708 at 36.
5. 1,236 ÷ 22 = 56.2 months after month 12. At 68 months the service still costs less, by 4 pesos. At 69 the free software costs less, by 18. That’s almost six years with the same prices and the same hours: it’s a hint, not a forecast.

## 6. The switching value

1. Without maintenance, the free software costs 12,132 − 9,072 = 3,060. There are 8,364 left to reach 11,424. Each monthly hour adds 18 × 36 = 648. The switching value is 8,364 ÷ 648 = **12.9 hours** (12.907…).
2. With `=8364/648` in B4, both totals give 11,424. With 12.9 the free software gives 11,419.20: there’s no mistake, it’s the rounding.
3. Over 12 months: 5,124 − 3,024 = 2,100; 3,888 − 2,100 = 1,788; 1,788 ÷ 216 = **8.3 hours** (8.277…). With `=1788/216`, both give 3,888.
4. Without the fee from month 13, the service costs 11,424 − 6,240 = 5,184. There are 6,948 left to reach 12,132, and 6,948 ÷ 24 = **289.50** per month.
5. “Over 36 months the service is better, as long as the free software needs more than about 12.9 hours of maintenance per month. We estimate 14.”

The margin is one hour per month. Before signing it’s worth measuring those 14 hours: for example, installing a test copy, with no real passwords, and noting for a few weeks how long it takes to update it and test the backups. It also helps to ask in writing how much the fee can go up after the first year. Other ways are fine if they measure one of the figures that flips the decision.

A similar result doesn’t mean it makes no difference. If the team is short of people, 14 hours per month may not be available even though the total is almost the same. That reason is written separately from the calculation.

## 7. Two prices, two dates

1. 1,000 × 125 ÷ 100 = 1,250 August pesos.
2. It subtracts March pesos from August pesos. Moved to August, X costs 1,250 and Y, 1,100.
3. It isn’t enough. The index says how much prices rose in general, and X’s may have gone up more, less or not at all. Ask X for an August price. If it’s still 1,000, X is better. If it has gone above 1,100, Y is better.
4. Less. If the fee isn’t adjusted and prices rise, the last payments are worth fewer January pesos than the first ones. The fact sheet avoids that problem because it gives everything in January pesos.

## 8. The photo archive

| | A | B |
| --- | --- | --- |
| Installing | 200 | 500 |
| Fee | 2,160 | 3,120 |
| Maintaining | 960 | 480 |
| Leaving | 1,200 + 400 = 1,600 | 100 |
| **Total over 24 months** | **4,920** | **4,200** |

**B is better, by 720.** Whoever wrote the note looks at the fee and the installation, and A wins on both. What decides is leaving, which in this case has a date: after 24 months the photos go, no matter what. Besides, once the maintenance hours are added, A costs 130 per month and B, 150: A’s monthly advantage is 20, not 40.

If you added the monthly hour for opening the copies, you get 5,400 and 4,680. That’s fine too: it’s the same in both and the difference doesn’t change. To ask for the hours, it has to be added.

**With “as long as”.** The switching value of any figure works, if putting it into the calculation makes the two totals equal. For example:

- **Period.** What’s paid once is 1,800 in A and 600 in B: a difference of 1,200. A recovers 20 per month and ties at 60 months, with 9,600 in both. “B is better as long as it’s used for less than 60 months.” Here it’s 24.
- **Charge for taking the photos away.** Without that charge A costs 3,720, and there are 480 left to reach 4,200. “B is better as long as A charges more than 480 for leaving.” Today it charges 1,200.
- **B’s fee.** There are 720 left to reach 4,920, which over 24 months is 30 per month. “B is better as long as its fee stays below 160.”
- **Maintenance.** The same 720 are 1.5 hours per month: 720 ÷ (20 × 24). “B is better as long as maintaining it takes less than 2.5 hours per month”, and at that point both cost 4,920. Today we estimate 1. The other side works too: “as long as maintaining A takes more than half an hour per month”.

Some figures have no switching value. B is better whatever an hour is worth, because A needs more hours and also more money in invoices.

**What I’d ask:** A, whether the charge for leaving depends on how many photos there are two years from now; B, whether the fee stays fixed for the 24 months and in what format it gives the images back.

Choosing A because “leaving is two years away” doesn’t work: it’s paid all the same, and after 24 months it can no longer be avoided. Saying that the charge for leaving has to be confirmed before signing does work, because it’s the figure that weighs the most.
