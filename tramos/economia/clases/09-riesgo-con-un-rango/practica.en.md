---
original: 6adb100c238a
---
**Help allowed:** no help for predicting, calculating and writing. Use paper, a calculator, this class’s readings and a spreadsheet or Python. To find out how a function or a menu works, you can use the program’s help. In part 1 you open a document and you can use a dictionary. Write each prediction before checking it.

# A publisher’s thousand years (138 min)

**Fictional case.** A map publisher wants to know how much its IT incidents cost. Someone has already written it in one line: “We lose 7,200 per year”. You have to check where that number comes from and rewrite it so that it’s useful for deciding.

You can stop at the end of part 4 and carry on another day. Save the sheet or the program, your table and your predictions.

## The fact sheet

1. **How often.** The person who runs the systems gave three values for the probability of an incident in a month: 1% if optimistic, 3% as the most likely and 4% if pessimistic. They said it from memory: there’s no record.
2. **How much it costs.** Administration put together a list of ten costs from its own invoices and those of two publishers it knows. They’re taken as equally likely: 2,000, 3,000, 4,000, 5,000, 6,000, 8,000, 12,000, 20,000, 40,000 and 100,000.
3. There’s at most one incident per month. Having one doesn’t change the probability in the following month or the cost of the next one.
4. The amounts are in January pesos and are made up.

## 1. What the source says (20 min)

Open [NIST IR 8286A r1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf). Read two sections: “2.3.2.2. Three-Point Estimation” (pages 52 to 54 of the document, 63 to 65 of the file) and “2.3.2.4. Monte Carlo Simulation” (56 and 57; 67 and 68 of the file). Words that help: *likelihood*, the probability that it happens; *impact*, the damage if it does; *SME*, a person who knows the subject; *phishing*, a deceptive message meant to make someone hand over data or access; *expected value* (EV), the average; *sigma* (σ), a measure of how spread out the values are.

Answer in your own words:

1. In the phishing example, what are the three values and which two averages does it work out? Redo both calculations.
2. It gives a formula for sigma: pessimistic minus optimistic, divided by 6. How much is it in that example?
3. A 68% interval goes from one sigma below the average to one sigma above it. With your sigma and the average of 52,500, what interval do you get? Compare it with the one printed in the text.
4. What does it say simulating is for? Does it say it’s always needed?

**If the document doesn’t open,** write that down and use this summary. A person who knows the subject is asked for three values of what a successful phishing attack would cost: 35,000 as the optimistic one, 50,000 as the most likely and 80,000 as the pessimistic one, in dollars. The simple average is 55,000; with the most likely one weighing four times as much, 52,500. Sigma is pessimistic minus optimistic, divided by 6. The text says there’s 68.27% confidence that the loss is between 39,000 and 66,000. Simulating helps to see a range of possible values by drawing the probabilities and the costs many times; it isn’t always necessary.

## 2. Predict (8 min)

You’re going to simulate a thousand years of twelve months at 3% per month. Before that, write down:

1. How many of the thousand will end with no losses at all?
2. If you sort them from smallest to largest loss, how much does the year in the middle lose?
3. How many will lose more than 30,000?
4. If you repeat the draw, how much do you think the average will change?

## 3. A thousand years (35 min)

Choose **one** of the two ways. Both do the same thing. If you can’t use either, go to “No sheet and no program”, at the end.

### With a spreadsheet

The formulas are written for LibreOffice Calc in English, which is free. If your sheet rejects them, try a semicolon instead of a comma. The names in Spanish are in the table.

1. In A1 write `Probability per month` and in B1, `0.03`. In A4 to A13 write the ten costs from the fact sheet, one per cell.
2. **The draws.** In D2 write `=RAND()`: it gives a number between 0 and 1. Copy D2. In the Name Box, to the left of the formula bar, write `D2:AA1001` and press Enter: the block gets selected. Paste. If the sheet doesn’t reach column AN or row 1001, add them first. Columns D to O say whether there was an incident in each month; P to AA, how much it cost.
3. **Fix them.** The sheet draws again every time it recalculates. With the block selected, copy it and paste it on top of itself with Edit ▸ Paste Special, numbers only. Click on D2: it has to show a number, not a formula.
4. **The losses.** In AB2 write `=IF(D2<$B$1,INDEX($A$4:$A$13,INT(P2*10)+1),0)`. If the month’s draw is smaller than the probability, it picks one of the ten costs; if not, it puts 0. Copy it and paste it into `AB2:AM1001`.
5. **The year.** In AN2 write `=SUM(AB2:AM2)`. Copy it and paste it into `AN2:AN1001`.
6. In B15 to B20 write these formulas, with their name next to them, in column A:

| Cell | What it is | Formula | In Spanish |
| --- | --- | --- | --- |
| B15 | Years with no losses | `=COUNTIF(AN2:AN1001,0)` | `=CONTAR.SI(AN2:AN1001;0)` |
| B16 | Average | `=AVERAGE(AN2:AN1001)` | `=PROMEDIO(AN2:AN1001)` |
| B17 | Median | `=MEDIAN(AN2:AN1001)` | `=MEDIANA(AN2:AN1001)` |
| B18 | 95th percentile: place 950 | `=SMALL(AN2:AN1001,950)` | `=K.ESIMO.MENOR(AN2:AN1001;950)` |
| B19 | Years over 30,000 | `=COUNTIF(AN2:AN1001,">30000")` | `=CONTAR.SI(AN2:AN1001;">30000")` |
| B20 | Most expensive year: place 1,000 | `=SMALL(AN2:AN1001,1000)` | `=K.ESIMO.MENOR(AN2:AN1001;1000)` |

The other functions, in Spanish, are `ALEATORIO`, `SI`, `INDICE` (no accent), `ENTERO` and `SUMA`.

### With Python

Save this as `riesgo.py` and run `python3 riesgo.py`. On Windows it may be `py riesgo.py`. It prints, in this order, the years with no losses, the average, the median, the 95th percentile, the years over 30,000 and the most expensive year. Its names and its output are in Spanish.

```python
import random

PROBABILIDAD = 0.03   # de un incidente en un mes
SEMILLA = 1           # otro número entero da otros sorteos
COSTOS = [2000, 3000, 4000, 5000, 6000, 8000, 12000, 20000, 40000, 100000]

random.seed(SEMILLA)
totales = []
for anio in range(1000):
    total = 0
    for mes in range(12):
        hay_incidente = random.random()
        cual = random.random()
        if hay_incidente < PROBABILIDAD:
            total = total + COSTOS[int(cual * 10)]
    totales.append(total)

totales.sort()
print("Años sin pérdidas:", totales.count(0))
print("Promedio:", sum(totales) / 1000)
print("Mediana:", (totales[499] + totales[500]) / 2)
print("Percentil 95:", totales[949])
print("Años con más de 30000:", sum(t > 30000 for t in totales))
print("Año más caro:", totales[999])
```

`random.random()` gives a number between 0 and 1. `random.seed` fixes the starting point: with the same seed (`SEMILLA`) you always get the same draws, and with another one, different draws. `PROBABILIDAD` is the probability and `COSTOS`, the costs. Positions are counted from 0, which is why place 950 is `totales[949]`.

### Test it before believing it

Set the probability to **0**: all thousand years have to end with no losses. Set it to **1**: there can’t be any year with no losses, and the average has to be around 240,000, which is twelve incidents of 20,000. If it doesn’t give that, check the formula in AB2 or the program. Then go back to 3%.

Write the six numbers in the first row of your table:

| Run | Probability | Years with no losses | Average | Median | 95th percentile | Years over 30,000 | Most expensive year |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3% | | | | | | |
| 2 | 3% | | | | | | |
| 3 | 3% | | | | | | |
| 1 | 1% | | | | | | |
| 1 | 4% | | | | | | |

## 4. Does it give what it should? (20 min)

1. Work out **without drawing** how many years out of a thousand end with no losses: 0.97 multiplied by itself twelve times, times a thousand. In the sheet, `=0.97^12*1000`.
2. Work out the average without drawing: 12 times 0.03 times the average of the ten costs.
3. Compare with your run. This model was run 12,000 times when the class was put together: the years with no losses were always between 634 and 745, and the average, between 4,730 and 9,942. If yours falls outside, the most likely reason is a mistake. Check, in this order, the probability in B1, the list of costs and that AN adds up the twelve columns.
4. **Save run 1 first:** in the sheet, make a copy of the file; in Python, write down the seed. You use it in part 5. Then repeat the draw twice and write down runs 2 and 3. In the sheet, write `=RAND()` in D2 again, copy it into `D2:AA1001` and fix it. In Python, change the seed.
5. Which of the six numbers changed most from one run to another? Which changed least? Why does the average move so much, if there are a thousand years?
6. Go back to your predictions from part 2 and explain the one that was furthest off.

**To pick up again:** save the table, the draws from run 1 and the two separate calculations.

## 5. With 1% and with 4% (20 min)

Use the draws from run 1. That way, the only thing that changes is the probability.

1. Predict: if the probability goes from 3 to 1%, what happens to the median? And to the average?
2. Put in 1% and then 4%, and complete the table. Check the years with no losses and the average with the calculations from part 4.
3. With 1%, look at the 95th percentile and the years over 30,000. If a report showed only the percentile, what would be left out?
4. Compare two distances: the one between the averages of your three runs at 3% and the one between the averages at 1% and 4%. Which would shrink if you simulated a hundred thousand years? What would you do to shrink the other?

## 6. Two sentences (15 min)

Rewrite “We lose 7,200 per year” in **two sentences**, for someone who works in administration and isn’t technical. Before opening the solution, check that:

- they say how often nothing is lost or what an ordinary year is like;
- they say how often a high amount is passed, and which amount;
- every number that depends on the probability comes with two values: the one you get with 1% and the one you get with 4%;
- if the average appears, it doesn’t sound like what’s lost every year;
- they say where the probability and the costs come from;
- they say something that isn’t known and that more draws won’t answer;
- they don’t have more precision than there is: “6 to 9 out of every 10”, not “61.27%”.

## 7. Two equal risks, no guide (20 min)

**Fictional case.** A book distributor sets aside 15,000 per year to pay for incidents. What isn’t used in the year goes to something else. If one year it needs more than that, it can’t pay the wages and it closes. It has two risks:

- **The ordering system goes down.** Each month there’s a 50% probability that it happens, once at most. Each outage costs 1,200. It’s measured: they have five years of records.
- **The customer database is lost.** The estimate is a 2% probability per year, once at most. It would cost 360,000. It has never happened.

Someone wrote:

> “Both risks are worth the same, 7,200 per year. The 95th percentile of the first is 10,800 and of the second is 0. So the second is the less dangerous one, and we should deal with the first. In any case, before deciding we have to simulate both.”

Decide which risk you’d deal with first. Answer with your calculations which part of the note is true and which isn’t. Write the two sentences you’d put in the report for the second risk. Then suppose the 2% is wrong and could be 1 or 4%: does your decision change?

Before opening the solution, write down which part of your answer you’re least sure about.

## No sheet and no program

If you couldn’t use either way, write your predictions first. Then use these results, which came from the program in part 3. “Place” is the loss of the year in that position when the thousand are sorted. You work out the average, the median and the percentile.

| Run | Probability | Sum of the thousand years | Years at 0 | Place 500 | Place 501 | Place 950 | Over 30,000 | Most expensive year |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3% | 6,383,000 | 696 | 0 | 0 | 40,000 | 60 | 140,000 |
| 2 | 3% | 7,082,000 | 694 | 0 | 0 | 40,000 | 71 | 202,000 |
| 3 | 3% | 7,121,000 | 689 | 0 | 0 | 40,000 | 76 | 160,000 |
| 1 | 1% | 2,228,000 | 879 | 0 | 0 | 8,000 | 20 | 112,000 |
| 1 | 4% | 7,968,000 | 619 | 0 | 0 | 40,000 | 70 | 142,000 |
