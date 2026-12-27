---
original: 0f3a5462fb55
---
# The calculation, and what happens with zero failures

## A five-line function

The Wilson method looks for the rates that are compatible with what you saw. It starts from a question: if this were the true rate, would the result of the test be very unusual? The ends of the interval are the last rates that would not yet make it unusual.

You do not need to solve it by hand. This Python function does the calculation. The names are in Spanish, as in the lab: `fallas` are failures, `casos` cases, `tasa` rate, `centro` centre, `radio` radius and `divisor` divisor.

```python
from math import sqrt

Z = 1.96  # el valor que corresponde al 95 %

def wilson(fallas, casos):
    tasa = fallas / casos
    centro = tasa + Z**2 / (2 * casos)
    radio = Z * sqrt(tasa * (1 - tasa) / casos + Z**2 / (4 * casos**2))
    divisor = 1 + Z**2 / casos
    return (centro - radio) / divisor, (centro + radio) / divisor
```

- `sqrt` is the square root and `Z**2` is Z times Z, almost 3.84.
- `Z` sets the level. With 1.96, the method is right about 95 times out of 100. With a smaller number, the interval is narrower and is right less often.
- `centro` and `radio` build the interval: one says where it sits and the other, how far it opens on each side.
- `return` gives back the two ends, between 0 and 1. Times 100, they are percentages.

With the workshop's 2 failures in 20:

```text
$ python3 tasa.py margen 2 20
2 de 20: 10,0 %. Intervalo del 95 %: 2,8 % a 30,1 %
```

The 10% is not right in the middle, and that is fine: there is nothing below zero, so there is more room upwards. Write it with both ends, not as “10% plus or minus something”.

## More cases, less margin

| Failures | Cases | Rate | 95% interval |
| --- | --- | --- | --- |
| 2 | 20 | 10% | 2.8% to 30.1% |
| 8 | 80 | 10% | 5.2% to 18.5% |
| 20 | 200 | 10% | 6.6% to 14.9% |

The rate is the same. With four times as many cases, the interval is about half as wide.

## Zero failures is not zero risk

If there were no failures, the rate is 0 and the calculation gets shorter. The lower end is 0. The upper one becomes:

```text
3.84 / (cases + 3.84)
```

With 0 failures in 15 cases: 3.84 divided by 18.84 gives 0.204. The interval goes from 0% to 20.4%. “It did not fail even once” is compatible with a model that fails one in every five cases.

**One to complete.** The workshop changes the model and tests 50 recordings drawn at random. It fails none. Do the calculation on paper and complete:

> It did not fail on 50 recordings. The 95% interval goes from 0% to …?%. Can the workshop say that it fails less than 5%? …?, because …?

Keep your answer: you will compare it in the first explanation of the check.

## It is not the only calculation

There are other methods, and they give similar numbers, not the same ones. The same handbook shows one, which it calls exact, for when there are very few failures or very few cases and the application calls for more care. With 0 failures in 20, Wilson goes up to 16.1% and the exact one, up to 16.8%. That is why you note which method was used, and do not make a decision over a tenth.

> **Source:** the formula comes from [§7.2.4.1 of the NIST and SEMATECH statistics handbook](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm). The exact method is there too. Changes: rewritten in Python, with our own names and explanation. The 16.8% is our own calculation with the equation of the exact method. The case and the tables are our own.
