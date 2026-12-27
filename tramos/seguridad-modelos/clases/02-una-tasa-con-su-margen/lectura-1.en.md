---
original: 172af4b7e214
---
# A rate alone is not enough

## Four facts, not one

Fictional case. A workshop that restores bells uses a model that listens to a recording and says “sound” or “cracked”. Someone at the workshop notes: “The model fails 10%”.

That number is a **failure rate**: the failures divided by the cases. On its own, it says little. To use it you need four facts:

| Fact | At the workshop |
| --- | --- |
| **How many failures** | 2 |
| **Out of how many cases**, the denominator | 20 recordings |
| **Under which conditions** | Drawn at random from those that arrived during the year. A failure is saying “sound” of a cracked one, or the other way round |
| **With what margin** | This is what is missing. We look at it now |

## Another draw, another number

With another 20 recordings, the same model could have failed once or 4 times. The model did not change: what changed is which recordings came up in the draw.

To see how much it moves, a program invented a model that fails **exactly 10%** of cases. It tested it with 20 cases and repeated the test 10,000 times. It is the only way to know the answer beforehand: with a real model, the rate is not known.

The program writes in Spanish: `fallas` are failures, `pruebas` are tests, and the last column says whether the interval contains the rate (`sí`, yes). Decimals take a comma.

```text
$ python3 simular.py 10 20
El modelo falla el 10,0 %. Se probó 10000 veces, con 20 casos cada vez.
fallas  pruebas  intervalo          ¿contiene la tasa?
     0     1242    0,0 % a 16,1 %   sí
     1     2739    0,9 % a 23,6 %   sí
     2     2832    2,8 % a 30,1 %   sí
     3     1875    5,2 % a 36,0 %   sí
     4      890    8,1 % a 41,6 %   sí
     5      323   11,2 % a 46,9 %   no
     6       73   14,5 % a 51,9 %   no
     7       23   18,1 % a 56,7 %   no
     8        2   21,9 % a 61,3 %   no
     9        1   25,8 % a 65,8 %   no
El intervalo contuvo la tasa en 9578 de 10000 pruebas.
```

Look first at the two columns on the left. It is always the same model, and it gave from 0 to 9 failures. In 1242 tests, more than one in ten, **it did not fail even once**. Whoever ran one of those tests could believe the model is perfect.

## What a 95% interval is

The third column is the **95% confidence interval**: two ends computed from the failures and the cases of **one** test. In this class we also call it the **margin**.

The 95% describes the method: if you repeated the test many times, about 95 of every 100 intervals would contain the true rate. Here 9578 out of 10,000 contained it. The others did not, and whoever ran those tests did nothing wrong: they got an unusual draw.

For the workshop, with 2 failures in 20, the interval goes from 2.8% to 30.1%. It reads like this:

> The model failed 2 of 20 recordings drawn at random from the year's, 10%. The 95% interval goes from 2.8% to 30.1%.

The rates inside it are **compatible** with the test: the result is not enough to rule them out. The workshop cannot promise that it fails less than 20%.

Two similar sentences say something else:

- **“The model is right 95% of the time”.** It got 18 of 20 right, 90%. The 95% belongs to the method.
- **“There is a 95% probability that the rate is between 2.8% and 30.1%”.** The model has a single rate, even if we do not know it: it is inside or it is not. What changes with each draw is the interval.

> **Source:** the intervals were computed with the Wilson method, from [§7.2.4.1 of the NIST and SEMATECH statistics handbook](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm), retold in our own words. The case is invented, and the output comes from the program `simular.py` in this class's lab, with a fixed seed: it always gives the same result.
