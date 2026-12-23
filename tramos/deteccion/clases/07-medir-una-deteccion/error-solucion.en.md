---
original: 70bc77cfdf60
---
# Solution: the distributor’s report

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. A smaller share of useful alerts doesn’t say the rule detects worse.** **Evidence:** in the test half of the files were wrong; in the month, far fewer. With the same rule as in the test, which raises an alert by mistake on 4 out of 80, 5%, the month’s 12,000 files give about 600 alerts by mistake even if nothing has got worse. The table has about 540: 630 minus 14%. **Smallest test:** work out the expected alerts with 95% and 5%. With about 90 wrongly shared files that gives 86 true ones and 596 by mistake: a precision of 13%. That’s what was seen. **What was needed:** not comparing two precisions measured with different base rates. Besides, “detecting” is a matter of sensitivity, and the sample of alerts doesn’t measure it.

**6. Twice the work doesn’t shrink the range to half.** **Evidence:** with 50, the range goes from 6.2% to 26.2%: 20 points. With 100 and the same proportion:

```text
$ python3 rango.py 14 100 630
14 en 100, sorteadas de 630: 14,0 % de la muestra
rango del 95 %: de 53 a 136 en las 630
en porcentaje:  de 8,4 % a 21,6 %
```

That’s 13 points. **Smallest test:** run `rango.py` with 28 useful in 200: it gives from 10.3% to 18.6%, 8 points. It takes about four times as many; here a little less, because 200 is already a good part of the 630. **What was needed:** remembering the table in reading 2, where the width drops to a little less than half on going from 20 to 80.

**8. Fifty drawn and no problem leave room for hundreds.** **Evidence:** the ceiling is about 3 ÷ 50, 6%, and 6% of 11,370 is more than 600 files. That’s more than all the month’s useful alerts. **Smallest test:**

```text
$ python3 rango.py 0 50 11370
0 en 50, sorteadas de 11370: 0,0 % de la muestra
rango del 95 %: de 0 a 659 en las 11370
en porcentaje:  de 0,0 % a 5,8 %
```

**What was needed:** turning the percentage into a number of files. 6% sounds like little until you multiply it. Careful: it isn’t proven that there are hundreds either. It isn’t known.

## The ones that hold and look like them

- **1** and **2** give the same 95% by coincidence. 1 divides by 80 wrongly shared files. 2 divides by 76 + 4 = 80 alerts. They’re two different eighties.
- **4** is correct: the newest ones weren’t drawn from all of them. They could be from an odd week.
- **5** looks like 8, because both start from zero failures. 5 gives a ceiling, 3 ÷ 35 = 8.6%, and says which cases it holds for.
- **7** is correct. The test gave a sensitivity, but with chosen files. For the month the alerts are known, not the problems.
- **9** is correct: 1 in 12 is 8.3%, about 52 out of 630. It’s inside the range, which starts at 39. Not ruling it out isn’t saying it’s the most likely.
