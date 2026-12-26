---
original: b92470e4c87c
---
# A reference solution

Your sentences may be different. The numbers in parts 2 to 7 have to match.

## 1. The studies

1. The capacity of the whole chain.
2. They gained a little speed and lost a little quality.
3. Some chose not to take part and others didn’t submit certain tasks, because they didn’t want to do them without AI. The missing cases are precisely the ones where AI would help most, so the study probably shows less speedup than there is.
4. It believes it’s likely that in early 2026 AI speeds things up more than in early 2025. It says its data is very weak evidence of how much.

| Study | Who and when | What it measured | Allows | Doesn’t allow |
| --- | --- | --- | --- | --- |
| Generative AI at Work | 5,172 people who support customers, as they were given the assistant; the abstract doesn’t say when | Cases resolved per hour | “In that job, with the assistant, 15% more cases were resolved per hour on average” | “Any team will spend 15% less” |
| METR, first study | 16 experienced people, in their own projects, in early 2025 | Time per task, with a random draw | “In those tasks and with those tools, they took 19% longer and believed they took less” | “AI makes people who program slower” |
| METR, February 2026 | 57 people, from August 2025 | Time per task, with a random draw, but with people and tasks that dropped out | “It’s likely that today it speeds things up more than in early 2025, and this data isn’t enough to say how much” | “It’s now proven that it speeds things up by 18%” |

The 2026 report doesn’t say the first study was done badly. It says something happened afterwards: the tools changed and the same method stopped working, because people no longer wanted to work without them.

## 2. Before the agent

| Step | Arrive | Can do | Come out | Queue left |
| --- | --- | --- | --- | --- |
| Sort | 90 | 120 | 90 | 0 |
| Draft | 90 | 60 | 60 | 30 |
| Review | 60 | 75 | 60 | 0 |
| Send | 60 | 200 | 60 | 0 |

**60 come out per day** and the queue builds up at drafting:

| Day | Yesterday’s queue | Arrive | Come out | Left |
| --- | --- | --- | --- | --- |
| 1 | 0 | 90 | 60 | 30 |
| 2 | 30 | 90 | 60 | 60 |
| 3 | 60 | 90 | 60 | 90 |
| 10 | 270 | 90 | 60 | 300 |

In ten days 600 came out and 300 are waiting: those are the 900 that came in.

## 3. The agent drafts

**2.** 90 come out of sorting, 90 out of drafting, **75** out of reviewing and 75 out of sending. The queue moved to reviewing and grows by 15 per day:

| Day | Yesterday’s queue | Arrive | Come out | Left |
| --- | --- | --- | --- | --- |
| 1 | 0 | 90 | 75 | 15 |
| 2 | 15 | 90 | 75 | 30 |
| 3 | 30 | 90 | 75 | 45 |
| 10 | 135 | 90 | 75 | **150** |

**3.** What drafting can do was multiplied by 6.7 (400 divided by 60). What comes out, by 1.25 (75 divided by 60): 25% more.

**4.** 60 would still come out. Sending gets 60 and could already handle 200.

**5.** **450 are waiting, all at reviewing**. On the first day there are 300 in the queue plus 90 new ones: the agent drafts all 390, 75 are reviewed and 315 are left. After that it grows by 15 per day: 315 plus 9 times 15 is 450. It also comes out of the overall count: 300 that were waiting plus 900 that came in minus 750 that came out. The agent emptied a queue in one day and left it whole in front of the next person.

## 4. Reviewing takes longer

**2.** 375 divided by 7 is 53.57: **53 whole ones per day**. 53 come out, fewer than the 60 before. The queue grows by 37 per day and after ten days **370** are waiting. If you worked with decimals, 53.6 and about 364: the result is the same.

**3.** **More than 6.25 minutes:** 375 divided by 60. With exactly 6.25, 60 are reviewed, the same as before. With 6.35, 59 are reviewed.

**4.** With 375 divided by 90, about 4.16 minutes or less. Not even the 5 from before were enough.

## 5. Three changes

| Change | Reviewed | Come out | Queue after ten days | What’s gained | What’s risked |
| --- | --- | --- | --- | --- | --- |
| None | 53 | 53 | 370 | Everything that comes out was reviewed | Requests wait longer every day |
| A | 90 | 90 | 0 | Everything comes out and everything is reviewed | It isn’t known whether the helper finds the same errors, and they do nothing else in that time |
| B | 45 | 90 | 0 | Everything comes out without adding anyone | Excess permissions are granted that nobody looked at |
| C | 53 | 53 | 0 | Nobody waits inside the process | The other requests wait outside, where they aren’t counted |

In A, 53 plus 42 can be reviewed, 95, and 90 come in. In B, 45 times 7 is 315 minutes: they fit in 375.

**3.** What’s missing is 90 minus 53, 37 replies: **259 minutes**. They have 300.

**4.** 20 out of 200 is 10%. Of the 45 not reviewed each day, some 4 or 5 would have one permission too many: **about 45 in ten days**. It’s an average, not a certain amount, and it depends on the new requests being like the ones in the trial.

**5.** 37 per day, **370**. It didn’t finish more: 53 per day, the same as with no change. The queue didn’t disappear, it stopped being counted. It can work for a while, if people are warned and told when to come back.

**6.** For example, always review the 25 about salaries and customer data, and draw 28 of the other 65 at random. That’s 53 and 371 minutes. 37 are left unreviewed, none of the most sensitive ones. If the agent gets things wrong equally in every kind of request, that would be about 37 excess permissions in ten days, against 45 with the random draw. Nobody measured whether it gets more wrong in the sensitive ones. An excess permission can still get out in those 37, and if someone sorts a sensitive request wrongly, it goes into the draw. Another rule is fine if it fits in the 375 minutes and says what it leaves unchecked.

**7.** One answer you can defend: A, because it’s the only one where everything comes out and everything is reviewed. It would change if a trial with errors planted on purpose showed that the helper finds far fewer, or if their 300 minutes were needed for another task. You can also defend the sample from question 6, if the risk it leaves is accepted in writing. What doesn’t hold is choosing C because “the queue goes down”, or B without saying that errors get out.

## 6. Spending

| Situation | Spending per day | Come out | Spending per request |
| --- | --- | --- | --- |
| Before the agent | 360 | 60 | 6.00 |
| With the agent, 5 minutes | 400 | 75 | 5.33 |
| With the agent, 7 minutes | 400 | 53 | 7.55 |
| With the agent, 7 minutes and A | 400 | 90 | 4.44 |

**2.** Per day, less isn’t spent in any: it’s always 40 more. Each request costs less with 5 minutes and with change A. With 7 minutes and no changes, more is spent and less gets finished.

**3.** 310 per day and 5.85 per request. Spending goes down, because something stopped being paid for. But 53 come out, fewer than before; the queue still grows by 37 per day; and A can no longer be done, because that was the person who helped. The calculation doesn’t show what happens to them either, or who drafts if the agent fails.

## 7. The flaw reports

**The half day of fixing is best:** 12 get fixed per day instead of 8.

| | Come out per day | Queue at reproducing after ten days | Queue at fixing after ten days |
| --- | --- | --- | --- |
| Today | 8 | 80 | 40 |
| With the agent | 8 | 0 | 120 |
| With the half day | 12 | 80 | 0 |

**What’s true in the note.** The queue that grows most today is the one at reproducing: 8 per day against 4 at fixing. It’s also true that the agent reproduces what several people would: 100 against 12. It doesn’t follow that less is spent.

**What isn’t.** The step that decides how many come out is fixing, which can do 8. The longest queue isn’t always at the slowest step: here reproducing gets 20 and already holds some back before they arrive. With the agent, 8 still get fixed and the same 120 reports wait, all at fixing. Spending goes up by 100 per day: the note doesn’t say that anything stops being paid for.

**What’s still gained with the agent.** You know the same day which flaws were confirmed, and the most serious one can be fixed first. If that matters more than the number, it’s a reason to choose it, and you have to say so.

**What would turn it around.** Fixing already being able to do more than 12 per day. For example, with 18: today 12 would come out, because reproducing would hold things back, and with the agent, 18. Another valid answer: more than a third of the reports turning out to be false when reproduced. Fewer than 8 would reach fixing and it would have time to spare. Any other fact is fine if it comes with a number and the calculation that shows it.

## Checking it with a program

It’s optional. This Python program goes through the four steps day by day and stops if a row doesn’t add up. Its names are in Spanish: *entran* is what comes in, *puede* what each step can do, *colas* the queues and *terminados* the finished ones.

```python
def proceso(entran, puede, dias=10, colas=(0, 0, 0, 0)):
    colas = list(colas)
    empezaron = sum(colas)
    terminados = 0
    for dia in range(dias):
        llegan = entran
        for paso in range(len(puede)):
            ayer = colas[paso]
            salen = min(ayer + llegan, puede[paso])
            colas[paso] = ayer + llegan - salen
            assert ayer + llegan == salen + colas[paso]
            llegan = salen
        terminados += llegan
    assert empezaron + entran * dias == terminados + sum(colas)
    return terminados, colas

print("antes", proceso(90, (120, 60, 75, 200)))
print("agente, 5 min", proceso(90, (120, 400, 75, 200)))
print("agente con cola", proceso(90, (120, 400, 75, 200), colas=(0, 300, 0, 0)))
print("agente, 7 min", proceso(90, (120, 400, 375 // 7, 200)))
print("cambio A", proceso(90, (120, 400, 375 // 7 + 300 // 7, 200)))
print("fallas, hoy", proceso(20, (25, 12, 8, 30)))
print("fallas, agente", proceso(20, (25, 100, 8, 30)))
print("fallas, corregir", proceso(20, (25, 12, 12, 30)))
```

Save it as `proceso.py` and run `python3 proceso.py`. In Python, `//` divides and keeps the whole part. This is the output it gave on macOS, with Python 3.14.3. First comes what was finished in ten days and then the four queues:

```text
antes (600, [0, 300, 0, 0])
agente, 5 min (750, [0, 0, 150, 0])
agente con cola (750, [0, 0, 450, 0])
agente, 7 min (530, [0, 0, 370, 0])
cambio A (900, [0, 0, 0, 0])
fallas, hoy (80, [0, 80, 40, 0])
fallas, agente (80, [0, 0, 120, 0])
fallas, corregir (120, [0, 80, 0, 0])
```
