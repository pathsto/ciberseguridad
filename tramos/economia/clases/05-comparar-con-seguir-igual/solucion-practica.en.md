---
original: d83287147746
---
# A reference solution

Your sentences can be different. The numbers in parts 2 to 7 have to match, except for the last decimal.

## 1. The source

1. Because people and the organisation will go on acting to achieve what they’re after with what they have. That costs something, gives something and has risks.
2. Costs are usually higher, benefits lower and times longer than expected. All three make the proposal look better than it’s going to be.
3. From the errors the organisation itself made when estimating similar jobs. If there’s no data, from the general values in another guide by the same government.
4. Which value would make the option that’s ahead worse than another, and which value would make its balance negative.

## 2. Carry on as now or automate

- **Carrying on as now:** 300 times 12 is 3,600 minutes, 60 hours per month.
- **Automating:** reviewing, 20 hours; correcting 18 requests at 45 minutes, 13.5; maintaining, 10. That’s 43.5.
- **Net saving:** 16.5 hours per month.
- **Recovering:** 160 divided by 16.5, 9.7 months.
- **Balance at 12 months:** 198 minus 160, 38 hours.

The automation takes away 16.5 of 60 hours, just over a quarter. If you predicted far more, that’s common: reviewing, correcting and maintaining can’t be seen when someone says “we’ll automate it”.

## 3. Building takes longer

The three jobs took 30% more. 160 becomes 208. It’s recovered in 12.6 months and the balance is 10 hours against. Corrected like that, it doesn’t meet rule 3.

## 4. One figure at a time

**Going wrong, for 12 months.** You have to save 160 divided by 12, 13.33 hours per month. Of the 60, 20 go into reviewing, 10 into maintaining and 13.33 into the saving. That leaves 16.67 hours, 1,000 minutes, for correcting. At 45 each that’s 22.22 requests: **7.4%**. In B6 goes `=1000/45/300*100`.

**Going wrong, never recovered.** With a saving of zero there are 30 hours left for correcting: 1,800 minutes, 40 requests, **13.3%**. In B6 goes `=1800/45/300*100`. It isn’t that it takes a long time: each month as much is spent as before, and the 160 hours don’t come back.

There’s no such thing as 22.22 requests in one month, but there is as an average over many months.

| Figure | Fact sheet | 12-month threshold | Calculation |
| --- | --- | --- | --- |
| Hours to build | 160 | 198 | 16.5 times 12 |
| Maintenance per month | 10 | 13.17 | 60 − 20 − 13.5 − 13.33 |
| Minutes to review | 4 | 4.63 | 60 − 13.5 − 10 − 13.33 is 23.17 hours; in minutes, divided by 300 |
| Minutes per request, today | 12 | 11.37 | 43.5 + 13.33 is 56.83 hours; in minutes, divided by 300 |

Look at the last row: if today each request took some 40 seconds less than they think, it would no longer be recovered within the year.

**5.** No. As long as something is saved each month, any number of hours is recovered at some point. The hours to build move the date; requests going wrong can take the saving to zero.

**6.** With 208 hours you have to save 17.33 per month. That leaves 12.67 for correcting, 760 minutes: 16.89 requests, **5.6%**. The estimate, 6%, is already over. Each threshold holds with the other figures still. If one changes, the other thresholds move.

## 5. Asking for fewer approvals

There are 225 requests left, 45 hours, plus 3 for checking the lists: 48 per month.

| | Carry on as now | Automate | Ask for fewer approvals |
| --- | --- | --- | --- |
| Hours invested | 0 | 160 | 30 |
| Hours per month | 60 | 43.5 | 48 |
| Net monthly saving | — | 16.5 | 12 |
| Months to recover | — | 9.7 | 2.5 |
| Total over 12 months | 720 | 682 | 606 |
| Balance | — | 38 | **114** |

It saves less per month and leaves a better balance, because it asks for much less at the start.

**4.** 30 plus 30% is 39 hours. It’s recovered in 3.25 months and leaves 105. Automating, corrected, ends up 10 behind. The order doesn’t change.

**5.** Now the comparison is another: what’s left to do is 45 hours, not 60. Automating 225 requests uses 15 for reviewing, 10.125 for corrections and 10 for maintenance: 35.125. It saves 9.875 per month and is recovered in 16.2 months. It doesn’t make it: it takes 41.5 off the balance. The two things together leave 72.5, less than the 114 from asking for fewer approvals alone.

**6.** Of the other 225, 31 were turned down in six months, and there are requests to see salaries and customer data. Those approvals stop something. The calculation measures the time spent approving and not the harm of giving an access that shouldn’t have been given.

That none of the 75 was turned down in six months doesn’t prove that nobody sees them unnecessarily either. It helps that they’re three things all the staff use, that they’re removed when the person leaves and that someone checks the lists.

## 6. What’s worth finding out

**1.** Asking for fewer leaves 114. To match it, automating has to save (114 + 160) divided by 12, 22.83 per month. That leaves 7.17 hours for correcting, 430 minutes: 9.56 requests, **3.2%**. In B6 goes `=430/45/300*100` and B13 has to give 114.

**3.**

| Figure | Range | 12-month threshold | Tie | Crosses |
| --- | --- | --- | --- | --- |
| Hours to build | 160 to 208 | 198 | 84 | The 12-month one |
| Maintenance | 9 to 12 | 13.2 | 3.7 | Neither |
| Minutes to review | 3.5 to 4.5 | 4.63 | 2.7 | Neither |
| Minutes to correct | 40 to 50 | 55.6 | 23.9 | Neither |
| Minutes per request, today | 11.5 to 12.5 | 11.37 | 13.7 | Neither |
| Requests that go wrong | 2 to 15% | 7.4% | 3.2% | Both |

**4.** The percentage of requests that go wrong. It’s the only one that can change which option is ahead. It can also mean that automating is never recovered. The hours to build cross one threshold, but at no point in their range does automating beat asking for fewer.

The minutes per request, today, have the threshold closest to the estimate. That isn’t the figure to choose because it’s well measured: its range doesn’t get there.

**5.** They’re few requests, and they were chosen because they were clear. The difficult ones were left out, so the real percentage may be higher. A better test: draw old requests at random from all those of the last few months, apply the same rules on paper without looking at what was decided, and then compare. No access is given. Write down first: below 3.95%, remove the 75 requests and automate the 225 that are left, if building doesn’t take longer; between 3.95 and 7.4%, only ask for fewer, even though automating still beats carrying on as now; above 7.4%, also only ask for fewer: automating isn’t recovered within the year.

The 3.95% comes from going back to the calculation for the two things together. With 6% it wasn’t worth it. For automating the 225 to be recovered in 12 months you have to save 13.33 per month: 45 minus 15 for reviewing, 10 for maintenance and 13.33 leaves 6.67 hours for correcting, 400 minutes, 8.89 requests out of 225. If your rule uses 3.2%, it’s right for comparing automating alone with asking for fewer alone. Between 2 and 3.95%, doing both leaves more than either of them separately.

**6.** With 2%, automating saves 25.5 per month and leaves 146: 32 more than asking for fewer. Doing both leaves 153.5: 39.5 more. Finding it out can’t cost more than that, and it should cost a good deal less, because 2% is the best case. Besides, if the preparation hours are corrected by 30%, with 2% automating leaves 98 and the two things together, 96.5: less than the 105 from asking for fewer.

That’s why there are two valid endings: ask for fewer approvals now, without finding out anything, or first run a short test with a written rule. What isn’t valid is choosing to automate because it saves more per month, or finding out another figure before the requests that go wrong.

## 7. The updates

**It isn’t worth it:** it ends up 15 hours behind.

| | Months 1 to 5 | Months 6 to 12 | Getting it working | Total |
| --- | --- | --- | --- | --- |
| Carry on as now | 5 × 10 = 50 | 7 × 2.5 = 17.5 | 0 | 67.5 |
| Tool | 5 × 4 = 20 | 7 × 2.5 = 17.5 | 45 | 82.5 |

With 10 computers, by hand it’s 2.5 hours. With the tool it’s 2 of maintenance plus half an hour of failures: 2.5. From month 6 on it saves nothing.

**What’s true in the note.** Today it’s 10 hours per month and with the tool it would be 4. **What isn’t.** That saving of 6 lasts 5 months, so the 45 hours are never recovered. Doing nothing costs 67.5 and not 120. Instead of gaining 27, 15 are lost.

**What would flip the decision.** These will do, with the others still. There may be others: they work if, with your value, the balance is zero.

- the new computers arriving after 7.5 months: 7.5 times 6 is 45;
- getting it working taking less than 30 hours: 5 times 6 is 30;
- each computer taking more than 18.33 minutes per month today.

What decides here isn’t a figure about the tool: it’s the date on which the work disappears by itself.

## Checking it with a program

This is optional. This Python program does the sheet’s calculation with the fact sheet and with each threshold. The names are in Spanish: `ahorro` is the saving, `saldo` the balance, `fallas` the percentage that goes wrong, `ficha` the fact sheet, `construir` building, `mantener` maintaining, `revisar` reviewing, `hoy` today, `nunca` never and `empate con pedir menos` the tie with asking for fewer.

```python
def automatizar(pedidos=300, hoy=12, construir=160, mantener=10,
                revisar=4, fallas=6, corregir=45, meses=12):
    igual = pedidos * hoy / 60
    nuevo = (pedidos * revisar + pedidos * fallas / 100 * corregir) / 60 + mantener
    ahorro = igual - nuevo
    return ahorro, ahorro * meses - construir

casos = {
    "ficha": {},
    "construir 208": {"construir": 208},
    "fallas 12 meses": {"fallas": 1000 / 45 / 300 * 100},
    "fallas nunca": {"fallas": 1800 / 45 / 300 * 100},
    "construir 198": {"construir": 198},
    "mantener 13,17": {"mantener": 26.5 - 160 / 12},
    "revisar 4,63": {"revisar": 4 + 190 / 300},
    "hoy 11,37": {"hoy": 12 - 190 / 300},
    "empate con pedir menos": {"fallas": 430 / 45 / 300 * 100},
}
for nombre, cambio in casos.items():
    ahorro, saldo = automatizar(**cambio)
    print(f"{nombre}: ahorro {ahorro:.2f}, saldo {saldo:.2f}")
```

Save it as `cuenta.py` and run `python3 cuenta.py`. This is the output it gave on macOS, with Python 3.14.3:

```text
ficha: ahorro 16.50, saldo 38.00
construir 208: ahorro 16.50, saldo -10.00
fallas 12 meses: ahorro 13.33, saldo 0.00
fallas nunca: ahorro 0.00, saldo -160.00
construir 198: ahorro 16.50, saldo 0.00
mantener 13,17: ahorro 13.33, saldo 0.00
revisar 4,63: ahorro 13.33, saldo 0.00
hoy 11,37: ahorro 13.33, saldo 0.00
empate con pedir menos: ahorro 22.83, saldo 114.00
```
