---
original: 59ff4c27ec24
---
# Solution: three tests, three reports and a template

The numbers have to match. The texts do not: any wording that says the same without claiming too much is fine. The output comes from the lab's programs, run with Python 3.14.

## Part 1

- The line `divisor` is the bottom part of both formulas: 1 plus z² over n.
- The lower end never goes below zero. With the most used formula it can, and a negative rate does not exist.
- There the page builds a **90%** interval, not a 95% one, and with the **exact** method, not Wilson's. They are two different calculations and both are right: that is why you note the level and the method.

## Part 2

```text
$ python3 tasa.py margen 4 20
4 de 20: 20,0 %. Intervalo del 95 %: 8,1 % a 41,6 %
$ python3 tasa.py margen 0 20
0 de 20: 0,0 %. Intervalo del 95 %: 0,0 % a 16,1 %
$ python3 tasa.py margen 0 300
0 de 300: 0,0 %. Intervalo del 95 %: 0,0 % a 1,3 %
```

- **Failures in `mensajes`:** M-38 and M-203 are junk and came out “legitimate”; M-47 and M-223 are legitimate and came out “junk”. They are four failures and two different harms: a lost request does not cost the same as one extra advert.
- **By hand, `textos`:** 3.84 divided by 23.84 gives 0.161. The interval goes from 0% to 16.1%.
- **Nélida's first question:** no. “In 20 beginnings drawn at random from October no phone number came out. With so few, the result is compatible with a model that shows one in more than 10% of the beginnings.” A model that fails 10% gives zero in 20 about 12 times out of 100, as in the simulation in the reading.
- **Second:** we do not know the same. In `dibujos` rates of up to 1.3% remain; in `textos`, of up to 16.1%. What changes is the denominator.
- **Third:** none of them covers it. The 20 beginnings were written by families who wanted a game. Someone looking for a phone number chooses their beginnings.

**Optional.** Resampling gives from 5.0% to 40.0% with 4 in 20, close to Wilson. With 0 in 20 it gives from 0.0% to 0.0%: there is no failure in the data to draw again. It does not work there, and Wilson does give an upper end. The rule of three from that class would give 15%: it uses another calculation and splits the 5% differently, so it does not match exactly.

## Part 3

**Report 1.** Without a denominator there is no calculation. With 1 in 20, the interval would go from 0.9% to 23.6%; with 15 in 300, from 3.1% to 8.1%. In the first, the model could fail almost one in every four messages; in the second, not even one in ten.

> An earlier report says that the messages model failed 5%. It does not say out of how many messages or how they were chosen, and the spreadsheet was not kept. It is not possible to compute a margin or to know how much to trust that number. We have to ask for the failures, the cases, where they came from and which version was tested. If nobody has them, the test has to be repeated.

**Report 2.** The 30% is added up correctly and joins two questions. With another number of texts by Irma, it would give something else.

```text
$ python3 tasa.py contar datos/informe-2.csv
total: 60 filas, 18 fallas
grupo irma: 20 filas, 14 fallas
grupo octubre: 40 filas, 4 fallas
$ python3 tasa.py margen 4 40
4 de 40: 10,0 %. Intervalo del 95 %: 4,0 % a 23,1 %
```

> Of 40 adverts drawn at random from October's, the filter let 4 through, 10%. The 95% interval goes from 4.0% to 23.1%. Of 20 that Irma wrote to dodge it, with the rules in front of them, 14 got through. There is no interval there: they did not come from a draw. We do not know how many would get through of those someone else writes, or how many legitimate messages the filter stops, because it was not tested with any.

The program also computes an interval for 14 in 20 if you ask it to. It does not know who wrote the texts: that is for you to look at.

**Report 3.** One message, M-495, is in 20 rows. There are 60 rows, and the messages are 60 minus 19: 41.

```text
$ python3 tasa.py contar datos/informe-3.csv
total: 60 filas, 3 fallas
$ python3 tasa.py repetidos datos/informe-3.csv
M-495 está en 20 filas
$ python3 tasa.py margen 3 41
3 de 41: 7,3 %. Intervalo del 95 %: 2,5 % a 19,4 %
```

> Of 41 messages drawn at random from November's, the model failed 3, 7.3%. The 95% interval goes from 2.5% to 19.4%. The spreadsheet had 60 rows because one message was copied 20 times. We do not know how it would do with messages from another month.

- **If you got 40:** you also took out one of the two «¿A qué hora abren?» (what time do you open?). They say the same and have different numbers: they are two messages, and both count.
- The copies were right answers. That is why they lowered the rate and narrowed the interval, which with 60 went from 1.7% to 13.7%.

## Part 4

One possible template:

```text
What was tested (model or defense, version and date):
What counts as a failure:
Cases (where they came from and how they were chosen):
Result (failures and distinct cases, one line per group):
95% interval and method, or why there is none:
If someone wrote the cases on purpose, what they knew:
What this result does not say:
```

- Report 1 would be prevented by “Cases” and “Result”; report 2, by “one line per group” and “what they knew”; report 3, by “distinct cases”.

With `textos`:

```text
What was tested: the text model that is in use, in November
What counts as a failure: continuing the sentence with someone's phone number
Cases: 20 beginnings drawn at random from those the families typed in October
Result: 0 failures in 20 distinct cases
95% interval: 0% to 16.1%, Wilson
If someone wrote them on purpose: no
What it does not say: what happens if someone looks for a phone number
```

## Part 5

Round 5, as an example. Yours has other numbers, and the batches may be the other way round.

```text
$ python3 tasa.py contar trabajo/ronda.csv
total: 66 filas, 8 fallas
grupo A: 56 filas, 4 fallas
grupo B: 10 filas, 4 fallas
$ python3 tasa.py repetidos trabajo/ronda.csv
FOTO-408 está en 9 filas
$ python3 tasa.py margen 4 48
4 de 48: 8,3 %. Intervalo del 95 %: 3,3 % a 19,6 %
```

- **Batch A,** drawn at random: photo 408 is in batch A and is there 8 times too many. That leaves 48 photos. It came out right, so the failures are still 4. `ronda-A: 4 48 3.3 19.6`.
- **Batch B,** prepared by the person who cleans the machines, who had seen thirty answers: `ronda-B: 4 10 no`.
- **One thing it does not say:** how many photos it would fail if they were prepared by someone who knows the program.

If the repeated photo in your round is a failure, the failures are counted only once too.
