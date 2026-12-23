---
original: 96c1470823f2
---
# The tools report

**Fictional case.** A club lends tools. A program flags the requests that look fake and holds them for a day, until someone reviews them. If a fake request isn’t held, the tool doesn’t come back. Requests arrive by phone or on the web, and the program doesn’t receive which way each one came. Afterwards all 300 requests were checked, one by one, and that result is certain:

| By phone | Held | Not held | Total |
| --- | --- | --- | --- |
| Fake | 30 | 10 | 40 |
| Real | 6 | 54 | 60 |
| Total | 36 | 64 | 100 |

| On the web | Held | Not held | Total |
| --- | --- | --- | --- |
| Fake | 15 | 5 | 20 |
| Real | 18 | 162 | 180 |
| Total | 33 | 167 | 200 |

Someone wrote this report. The tables are right. **Three of the nine statements are wrong:** the numbers contradict them.

> **How the program treated each group**
>
> 1. Of the fake requests, the program held the same share by phone and on the web.
> 2. A real request ran the same risk of being held in both groups: 10%.
> 3. By phone, 5 out of every 6 held requests were fake.
> 4. On the web, 3 out of every 4 held requests were fake.
> 5. Even though the risk is the same, more real requests were held on the web: 18 against 6.
> 6. On the web 5 fakes got through and by phone, 10: the program is better at finding them on the web.
> 7. The program doesn’t know which way each request came: having more or fewer fakes doesn’t change what a flag is worth.
> 8. The tables show how many errors fell on each group, and they aren’t enough to tell whether someone wanted to harm one of them.
> 9. In total, 24 real requests waited a day because of a mistake by the program: 6 by phone and 18 on the web.

For each statement, decide whether it holds. For each wrong one, write **the evidence that refutes it** (the cells you used) and **the shortest calculation** that shows it, with the result you expect before doing it. For the others, note which cells support them.
