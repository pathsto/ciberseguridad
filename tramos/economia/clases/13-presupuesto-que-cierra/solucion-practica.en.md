---
original: 5d475c816ed9
---
# A reference solution

Your sentences can be different. The numbers in parts 2, 4, 5, 6 and 8 have to match. In part 3, your combination can be a different one.

## 1. What the sources say

1. What an option must have to achieve its objectives. *Affordability*: that it can be paid for.
2. What the law requires, ethics, what society accepts and timing. A is mandatory because of a contract, which is similar to a legal requirement. The starting month that doesn’t move is timing.
3. Both.
4. In the balance column.

## 2. The reserve and the sum for the year

1. For example: “It’s for replacing something that breaks and can’t wait. It isn’t for adding requests from the list or for expenses we already know about”.
2. a) Yes: it wasn’t foreseen and the backups are mandatory. b) No: it’s known since January, so it goes in the budget. c) No: it’s a way of raising the cap without saying so.

| Request | Pays this year | Minimum hours | Maximum hours | Would pay next year |
| --- | --- | --- | --- | --- |
| A | 3,300 | 84 | 228 | 2,400 |
| B | 2,300 | 99 | 231 | 1,200 |
| C | 3,600 | 130 | 210 | 3,600 |
| D | 3,200 | 264 | 296 | 4,200 |
| E | 1,300 | 117 | 207 | 1,200 |
| F | 2,700 | 160 | 272 | 0 |
| G | 4,900 | 150 | 220 | 6,000 |
| H | 2,400 | 108 | 148 | 0 |

## 3. Choosing by hand

They’re not right. With the reserve set aside there’s 22,000, not 24,000. And even if the reserve were spent, September would end at −1,050.

This is the sheet for the best combination, A, C, D, E, F and G:

| Month | In | Out | Balance |
| --- | --- | --- | --- |
| January | 4,000 | 1,100 | 2,900 |
| February | | 200 | 2,700 |
| March | | 1,100 | 1,600 |
| April | 6,000 | 1,000 | 6,600 |
| May | | 4,050 | 2,550 |
| June | | 950 | 1,600 |
| July | 6,000 | 950 | 6,650 |
| August | | 3,850 | 2,800 |
| September | | 1,450 | 1,350 |
| October | 6,000 | 1,450 | 5,900 |
| November | | 1,450 | 4,450 |
| December | | 1,450 | 3,000 |

Another combination that meets the conditions and has no negative month is also well done. What you still don’t know is whether there was a better one.

## 4. The 256 combinations

Output of the program on macOS, with Python 3.14.3:

```text
256 combinaciones; 87 sirven
ACDEFG 905 a 1433 horas; saldos: [2900, 2700, 1600, 6600, 2550, 1600, 6650, 2800, 1350, 5900, 4450, 3000]
ABCDFG 887 a 1457 horas; saldos: [2900, 1400, 200, 5600, 1550, 600, 5650, 1800, 350, 4900, 3450, 2000]
ACDEFH 863 a 1361 horas; saldos: [2900, 2700, 1600, 6600, 2550, 1600, 6650, 5700, 2350, 7400, 6450, 5500]
ACDEGH 853 a 1309 horas; saldos: [2900, 2700, 1600, 6600, 5250, 4300, 9350, 5500, 1650, 6200, 4750, 3300]
```

1. 87 work. The best is **A, C, D, E, F and G**, with 905 hours. Next comes A, B, C, D, F and G, with 887. In the spreadsheet, O1 gives 87, O2 gives 905 and O3 gives 887.
2. It depends on your choice.
3. Because **September ends at −1,050**. G comes in in August and H in September: 4,800 in initial payments, and the next part arrives in October. In December there’d be 600 left over.
4. The second reaches 1,457 and the first, 1,433. With the maximums criterion the second would win, and among the 256 no other one beats it either. One possible sentence: “We chose by the minimum and the one with filter E won, by 18 hours. If everything went well, manager B would be the better pick in its place, by 24. They’re almost tied”.

## 5. What is committed

1. 200 + 300 + 350 + 100 + 0 + 500 is 1,450 per month: **17,400** for the following year.
2. 22,000 minus 17,400: **4,600** is left.
3. 17,200 minus 17,400: it’s **200** short, before adding a single new request.

## 6. June

June’s balance is 1,600. Until September there’s 5,200, and until December, 8,800.

| Request | Left, July to September | Left, July to December | Minimum hours, July to December |
| --- | --- | --- | --- |
| A | 600 | 1,200 | 42 |
| C | 900 | 1,800 | 78 |
| D | 1,050 | 2,100 | 198 |
| E | 300 | 600 | 78 |
| F | 0 | 0 | 120 |
| G | 3,400 | 4,900 | 150 |
| H | 2,400 | 2,400 | 108 |

Taking out just one isn’t enough if you’re looking for the best. The choice is **A, C, D, F and H**: 546 minimum hours. E, which was already running, is cut, G doesn’t start and **H comes in**, having been left out in January.

| Month | In | Out | Balance |
| --- | --- | --- | --- |
| July | 3,600 | 850 | 4,350 |
| August | | 850 | 3,500 |
| September | | 3,250 | 250 |
| October | 3,600 | 850 | 3,000 |
| November | | 850 | 2,150 |
| December | | 850 | 1,300 |

```text
128 combinaciones; 30 sirven
ACDFH 546 a 814 horas; saldos: [4350, 3500, 250, 3000, 2150, 1300]
ACDEF 516 a 804 horas; saldos: [4250, 3300, 2350, 5000, 4050, 3100]
ACEFG 468 a 802 horas; saldos: [4600, 1100, 0, 2500, 1400, 300]
ACDF 438 a 666 horas; saldos: [4350, 3500, 2650, 5400, 4550, 3700]
```

The answers to the proposals:

- **a)** Taking out F frees up **0**: the 2,700 has already gone out and it has no monthly payment. 120 hours would be lost.
- **b)** It can be done: A, C, D, E and F balance every month. They give **516** hours, 30 fewer than the chosen one.
- **c)** In December there’s 700 left over, that’s true. But **September ends at −50**.
- **d)** It’s 50, and with that you’d reach 624 hours. But the reserve was set aside for something else, and it would be down to 1,950. If you want to change that rule, you write it down and apply it to every combination, not to the one you like best. Before that there’s something better to try: part 7.

What is committed for the following year drops to 850 per month, 10,200.

## 7. Five lines, and a question

1. An example:

   > From July on we no longer pay for the phishing filter, and the agent that sorts the help requests doesn’t start in August.
   > The help requests are still sorted by hand.
   > More phishing emails are going to reach the mailboxes; we’d find out from whoever reports it or from the person who checks the log, if the email left a trace there.
   > The shared passwords carry on as they have until now: that request didn’t get in in January.
   > The sum compares hours and doesn’t say how much harm an email that someone opens would do.

   Yours works if it names what was cut with its date, states a specific risk and admits something the hours don’t measure.

2. **It changes the choice.** With H in October, A, C, D, E, F and H fit: 597 hours, 51 more than before. H gives 27 hours fewer, because it runs one month less, and E is no longer cut: it adds 78. The balances are 4,250, 3,300, 2,350, 2,600, 1,650 and 700. Moving a payment by a month yielded more than any cut.
3. For example: whether they can start in another month, whether they accept the initial payment in two parts or whether there’s a smaller version. Also how much notice they ask for to cut.

## 8. The skating rink

For July to December there’s 3,000 plus 300: **3,300**. The 500 in the reserve stays out. No more money comes in, so it’s enough to look at December.

| Request | Left to pay | Hours, July to December |
| --- | --- | --- |
| S | 1,500 | 72 to 108 |
| T | 600 | 18 to 36 |
| U | 0 | 48 to 60 |
| V | 800 | 80 to 120 |
| W | 840 | 30 to 54 |
| X | 1,400 | 28 to 44 |

T is always in and U costs nothing: 2,700 is left for the rest.

| With T and U | Left to pay in total | Minimum hours |
| --- | --- | --- |
| **V and W** | **2,240** | **176** |
| S and W | 2,940 | 168 |
| S | 2,100 | 138 |
| W and X | 2,840 | 124 |
| S and V | 2,900 | Doesn’t meet the conditions: W is missing |
| S and X | 3,500 | There isn’t enough |
| S, V and W | 3,740 | There isn’t enough |
| V, W and X | 3,640 | There isn’t enough |

S is cut, T and U stay, and V and W start. In December there’s **1,060** left over. 100 + 120 + 90, 310 per month, is committed: **3,720**.

- **“We’ve already put 1,600 into S”.** It doesn’t come back, whether S is cut or not. What decides is the 1,500 left to pay and the 72 hours it would give.
- **“Let’s take out U, which cost 1,200”.** It frees up 0 and loses at least 48 hours.
- **“And the backups, which are what saves the least”.** They’re mandatory by contract: they’re in every combination.
- **“With that we can add V”.** V is useless without W. Together they ask for 1,640, and it’s true that V gives the most hours per month.

**Two possible lines.** “From July on, access with a card stops working. If someone comes in when they shouldn’t, the card will no longer leave a record, and we may not find out”.

**A fact that would change it.** One is enough. It would be better to keep S and W if S gave more than 13.3 hours per month, that is, more than 80 in six months. That number is **inside** S’s range, from 12 to 18. So how firm is it? The choice wins on the minimums, 176 against 168, and also on the maximums, 270 against 258: it doesn’t depend on which of those two criteria you use. But it can stop being the best if S does well and V does badly. Both things are true; your answer works if it says what it rests on. It would also change if V worked without W: S and V would give 218 hours. Or if 440 more came in: there’d be enough for S, V and W.
