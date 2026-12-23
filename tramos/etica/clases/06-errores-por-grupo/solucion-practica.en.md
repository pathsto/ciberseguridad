---
original: e0c8181e8926
---
# Solution: two rules for the same 200 accounts

Compare the tables first. If one doesn’t match, look for the batch that ended up in the wrong place before going on.

## Parts 1 and 2. Rule 1

The fact sheet gives a clue in lines 4 and 5: a new network address is a signal, and in the highlands it changes almost every time. It’s a reasonable suspicion that still has to be counted.

| Highlands | Flagged | Not flagged | Total |
| --- | --- | --- | --- |
| Stolen | 40 (batches 5 and 15) | 10 (8 and 12) | 50 |
| It was fine | 10 (3 and 10) | 40 (1 and 14) | 50 |
| Total | 50 | 50 | 100 |

| Port | Flagged | Not flagged | Total |
| --- | --- | --- | --- |
| Stolen | 16 (2 and 9) | 4 (6 and 13) | 20 |
| It was fine | 4 (4 and 16) | 76 (7 and 11) | 80 |
| Total | 20 | 80 | 100 |

The two groups are alike in the first two proportions. In the third they aren’t: a good account from the highlands was flagged 1 time in 5, and one from the port, 1 time in 20.

## Part 3. Rule 2

In the highlands: 40 stolen ones flagged (5 and 8) and 10 not flagged (12 and 15); 5 good ones flagged (3 and 14) and 45 not flagged (1 and 10). In the port: 16 stolen ones flagged (2 and 13) and 4 not flagged (6 and 9); 8 good ones flagged (7 and 16) and 72 not flagged (4 and 11).

| Rule and group | Of the flagged, stolen | Of the stolen, flagged | Of the ones that were fine, flagged |
| --- | --- | --- | --- |
| 1, highlands | 40 out of 50: 80% | 40 out of 50: 80% | 10 out of 50: 20% |
| 1, port | 16 out of 20: 80% | 16 out of 20: 80% | 4 out of 80: 5% |
| 2, highlands | 40 out of 45: 89% | 40 out of 50: 80% | 5 out of 50: 10% |
| 2, port | 16 out of 24: 67% | 16 out of 20: 80% | 8 out of 80: 10% |

Rule 1 evens out the first and the second. Rule 2, the second and the third. Both find the same number of stolen accounts, so that column doesn’t help you choose. They aren’t the same accounts: rule 2 found the ones in batch 8 and missed the ones in 15.

## Part 4. The number that doesn’t exist

1. With 16 right flags, reaching 80% takes **4** mistakes: 16 out of 20.
2. 20% of 80 is **16** mistakes. But then only half of the flagged ones are stolen: 16 out of 32.

It would have to be 4 and 16 at the same time. The difference comes from the mix. The highlands have 50 stolen and 50 that are fine; the port, 20 and 80. With the same precision, fewer right flags bring fewer mistakes, and in the port those are shared among more good accounts.

## Part 5. One stolen account in every 100

| Rule and group | Stolen ones flagged | Good ones flagged | Of the flagged, stolen |
| --- | --- | --- | --- |
| 1, highlands | 80 | 1980 | 80 out of 2060: 3.9% |
| 1, port | 80 | 495 | 80 out of 575: 13.9% |
| 2, highlands | 80 | 990 | 80 out of 1070: 7.5% |
| 2, port | 80 | 990 | 80 out of 1070: 7.5% |

The reviewers would mostly see accounts that are fine, with both rules. The most common mistake is to expect something close to 80%: that number came from a sample with many stolen accounts.

In rule 2 the difference disappeared, because now both groups have the same share of stolen accounts. In rule 1 the opposite happened: now the first proportion doesn’t match either. Which rule is even, and in what, also depends on the mix.

## Part 6. COMPAS

| | Of the flagged, with a new arrest | Of those with a new arrest, flagged | Of those without, flagged |
| --- | --- | --- | --- |
| Black people | 1369 out of 2174: 63% | 1369 out of 1901: 72% | 805 out of 1795: 45% |
| White people | 505 out of 854: 59% | 505 out of 966: 52% | 349 out of 1488: 23% |

ProPublica publishes 27.99 and 47.72 as “FN rate”: they’re what’s missing to reach 100 in the second column.

1. **ProPublica** looks at the second and the third: among those with no new arrest, Black people were flagged almost twice as often. **The other analyses** the paper cites look at something close to the first: the same score means a similar probability in both groups.
2. They divide by different totals. And the two groups have different base rates in these data: 1901 out of 3696 (51%) and 966 out of 2454 (39%). The paper proves that, unless you predict without error or the base rates are the same, its three conditions can’t all be met at once.
3. Any of these works, among others: they don’t show an intention; they don’t show what each judge decided with the score; they count arrests, not everything that happened, and an arrest can also depend on who is watched more.

That both calculations can be correct doesn’t mean they come to the same thing for whoever ends up detained, or that the discussion is only about which proportion to look at: there was also criticism of each side’s method.

## Part 7. Two choices that can be defended

**Rule 2.** “It evens out the third: a good account runs the same risk in both groups, 10%: 5 out of 50 and 8 out of 80. It leaves the port worse off: 8 good accounts suspended out of 80, instead of 4. The sellers pay for it, with two days without sales (line 1). I prefer it because in the highlands the fair is the main income (line 6), and there the ones suspended by mistake drop from 10 to 5, out of 50 good ones. Against it: an account from the port sells twice as much (line 7). If we count 1 for each account from the highlands and 2 for each one from the port, rule 1 costs 10 + 2 × 4 = 18 and rule 2 costs 5 + 2 × 8 = 21. A possible cause is the network address (lines 4 and 5). I’d look at how many of the 10 accounts from the highlands flagged by mistake had only that signal. I’d change if the review took an hour.”

**Rule 1.** “It evens out the first: ‘possible theft’ is worth the same in both groups, 80% of the flagged ones (40 out of 50 and 16 out of 20). The reviewer doesn’t see the group (line 3), and with rule 2 an alert is wrong for 8 of the 24 flagged in the port and 5 of the 45 in the highlands. It leaves the highlands worse off: 10 good accounts suspended out of 50, instead of 5. The sellers pay for it, with two days without sales (line 1), where the fair is the main income (line 6). The best reason against it is that a good account there runs four times the risk it does in the port: 10 out of 50 against 4 out of 80. A possible cause is the network address (lines 4 and 5). I’d look at how many of those 10 had only that signal. I’d change if in an ordinary month both groups had the same share of stolen accounts (line 9): rule 2 would even out all three proportions.”

Both pass the list. “I choose rule 2 because it’s fair” doesn’t pass, and neither does “rule 1 doesn’t discriminate because it doesn’t see the group”: one doesn’t say in what, and the other confuses the lack of the information with the lack of a difference.

You can also ask for something more, such as reviewing within an hour or giving notice before suspending. It’s a plus, as long as you still chose one of the two.

## Part 8. The elevators

| | Of the flagged, urgent | Of the urgent, flagged | Of the non-urgent, flagged |
| --- | --- | --- | --- |
| Text | 18 out of 20: 90% | 18 out of 20: 90% | 2 out of 40: 5% |
| Voice | 9 out of 10: 90% | 9 out of 20: 45% | 1 out of 40: 2.5% |

The company’s calculations are correct and the conclusion isn’t. Here, flagging too much costs a visit ahead of time. Not flagging an urgent request leaves a dangerous elevator for ten days. Among the urgent ones, 2 out of 20 by text and **11 out of 20 by voice** were left unflagged. The people who use those elevators pay for it, including those who didn’t ask for anything.

Tomorrow: have a person listen to every unflagged voice message, starting with the ones already waiting, until the program finds the urgent ones as well as it does with texts. Another measure is fine if it spares those requests the wait from now on.

“You can’t even everything out” doesn’t work here. That clash appears when the groups have different base rates, and both have 20 urgent out of 60. That doesn’t guarantee that fixing it is easy. It shows that this reason doesn’t prevent it.
