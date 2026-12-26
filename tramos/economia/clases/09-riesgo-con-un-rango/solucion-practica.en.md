---
original: fa761ac331a1
---
# A reference solution

If you used the sheet, your draws are different and the numbers in parts 3 to 5 don’t have to match exactly. If you used the program with seeds 1, 2 and 3, they do. The separate calculations and those in parts 1 and 7 always match.

## 1. The source

1. 35,000, 50,000 and 80,000 dollars. The simple average is 165,000 divided by 3, **55,000**. With the most likely one weighing four times as much, 315,000 divided by 6, **52,500**.
2. 80,000 minus 35,000 is 45,000; divided by 6, **7,500**.
3. From **45,000 to 60,000**. The text prints 39,000 to 66,000, which is 13,500 from the average, not 7,500. It doesn’t match its own formula, and the document doesn’t explain the difference. From here you can’t tell which of the two it meant to use.
4. To see a range of possible values when several things are uncertain at once. It says it isn’t always necessary.

The third answer matters: a serious source also gets checked. We take the three values and the two averages from it, which you redid and which come out right, and not the intervals.

## 2 to 4. A thousand years at 3%

This is the program’s output on macOS, with Python 3.14.3 and seed 1:

```text
Años sin pérdidas: 696
Promedio: 6383.0
Mediana: 0.0
Percentil 95: 40000
Años con más de 30000: 60
Año más caro: 140000
```

And the whole table, with seeds 1, 2 and 3:

| Run | Probability | Years with no losses | Average | Median | 95th percentile | Years over 30,000 | Most expensive year |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 3% | 696 | 6,383 | 0 | 40,000 | 60 | 140,000 |
| 2 | 3% | 694 | 7,082 | 0 | 40,000 | 71 | 202,000 |
| 3 | 3% | 689 | 7,121 | 0 | 40,000 | 76 | 160,000 |
| 1 | 1% | 879 | 2,228 | 0 | 8,000 | 20 | 112,000 |
| 1 | 4% | 619 | 7,968 | 0 | 40,000 | 70 | 142,000 |

**The separate calculations.** 0.97 to the power of 12 is 0.694: about **694** years with no losses out of every thousand. The average is 12 times 0.03 times 20,000, **7,200**.

**How much it varies.** The years with no losses and the median hardly change. The most expensive year changes a lot, because it depends on a single year. The average also moves quite a bit: in a thousand years, about 36 incidents cost 100,000 and add up to half of everything lost. In one run 30 come up and in another, 42. That’s why an average of 6,383 doesn’t contradict the 7,200. Your 95th percentile may give another value, such as 42,000 or 52,000: that’s fine too.

**The predictions.** It’s common to expect the year in the middle to lose something close to 7,200. It loses 0, because almost seven out of every ten years end with no incidents.

## 5. With 1% and with 4%

- **The median** stays at 0 in all three cases: more than half of the years always have no losses. **The average** drops to a third with 1%.
- **Separate calculations.** With 1%, 886 years and 2,400. With 4%, 613 years and 9,600. The run at 4% gave 7,968: those are the draws from run 1, which had also come out low at 3%.
- **The 95th percentile at 1%** gives 8,000 in this run. It sounds reassuring, and even so 20 years out of a thousand lose more than 30,000. The percentile gives no warning of them, because there are fewer than 50.
- **The two distances.** Between the three runs at 3% there’s 738. Between 1 and 4%, 5,740. The first shrinks by simulating more: with a hundred thousand years, the program gave 7,193 for 3%. The other doesn’t: with a hundred thousand years for 1%, it gave 2,368, and the distance is still there. To shrink it you have to find out how often it happens: look for incidents in the invoices and emails of recent years, and start writing them down.

## 6. Two sentences

One possible version:

> “The most common thing is a year with no losses, between 6 and 9 out of every 10; between 2 and 10 out of every 100 lose more than 30,000, and spread over many years the average is between 2,400 and 9,600.
>
> It comes from simulating a thousand years with a probability of 1 to 4% per month, which one person estimated from memory, and with ten costs taken from our own invoices and those of two publishers we know; we don’t know which of those probabilities is ours or whether an incident can cost more than 100,000.”

Yours works if it passes the list in the instructions. It doesn’t have to use the 95th percentile. If it only says “between 2,400 and 9,600 per year”, the main thing is still missing: that in most years nothing is lost and that in some much more is lost.

The “between 2 and 10” comes from the exact distribution, worked out separately: 2.4% at 1% per month and 9.5% at 4%. In the run in the table it was 20 and 70 out of a thousand. If you wrote “between 2 and 7” with that data, that’s fine.

## 7. The two risks

**I’d deal with the second first**, the customer database.

**What’s true.** Both averages: 12 times 0.50 times 1,200 is 7,200, and so is 0.02 times 360,000. Both percentiles are right too. The second one’s is 0 because in 98 out of every 100 years nothing happens.

**What isn’t.**

- **That the second is the less dangerous one.** The first costs at most 12 times 1,200, 14,400 in a year: with 15,000 set aside it’s always enough. The second closes the company when it happens. The 95th percentile doesn’t see it, because it happens in fewer than 5 out of every 100 years.
- **That you have to simulate.** For the first, the maximum is enough. The second has two results: 0 or 360,000. There’s nothing for a draw to add.

And it doesn’t wait to happen exactly once every 50 years: the probability of it happening at least once in ten years is 1 minus 0.98 to the power of 10, 18%.

**The two sentences.**

> “In 98 out of every 100 years nothing happens; in the other 2, 360,000 is lost and the distributor closes, because it has 15,000 set aside.
>
> The 2% is an estimate, because it has never happened; we don’t know how far it is from the real value, and the cost hasn’t been measured either.”

**With 1 or with 4%** the decision is the same. In both cases the average and the frequency change, but when it happens there’s nothing to pay it with. Here, knowing the frequency better doesn’t change which risk goes first, although it can change how much is worth spending on it.

Dealing with it first doesn’t mean spending any amount or forgetting about the outages, which do cost 7,200 per year. If you chose the outages because they’re more certain or easier to fix, check which figure you used: the case doesn’t say what fixing either one costs, and the outages never go over what’s set aside.
