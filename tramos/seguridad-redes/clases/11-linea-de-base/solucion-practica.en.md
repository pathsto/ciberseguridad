---
original: 35a5d00d647d
---
# A reference solution

The output comes from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3. If yours says something else, yours counts: write it down and look for the cause.

## 1. The guide and one host’s table

- **The advantage.** It can notice threats that nobody had described yet: “very effective at detecting previously unknown threats”. A signature, on the other hand, looks for something already known.
- **What can go wrong while building the profile.** One: that there’s already harmful activity inside, and it ends up as normal (“Inadvertently including malicious activity as part of a profile is a common problem”). Another: that something legitimate that happens every so often is missing. The guide gives the example of maintenance that “occurs only once a month”.
- **Static or dynamic.** The static one gets old because the network changes: “will eventually become inaccurate”. The one that adjusts itself can get used to something that grows little by little.
- **The prediction.** The mean comes out lower than the median. The four weekend days pull it down, with around 7 to 11 thousand bytes.

**What this doesn’t show:** that any of those things happens on this network. The guide says what to look for.

## 2. The baseline, by hand

| | Median | Minimum | Maximum |
| --- | --- | --- | --- |
| `oficina` bytes | 2,430,906 | 7,172 | 2,914,946 |
| `oficina` destinations | 4 | 1 | 5 |
| `grabadora` bytes | 206,183,754 | 193,133,726 | 223,487,264 |
| `grabadora` destinations | 2 | 2 | 2 |

- **Hours of `oficina`:** 12 to 20. 12 appears on all fourteen days; the others, on ten, and ten is more than seven.
- **Hours of `grabadora`:** 13 to 20.
- **The median of `oficina`, step by step.** The seventh value is 2,416,694 and the eighth, 2,445,118. They add up to 4,861,812, and half of that is 2,430,906.

The most common mistakes:

- **Taking the seventh or the eighth** instead of averaging them.
- **Not sorting.** The middle of the list by date isn’t the median.
- **Leaving out the weekends** because “they don’t count”. It may be a good idea, and part 3 tries it, but it’s a different baseline and you have to say so.

**What this doesn’t show:** that those fourteen days represent the network well.

## 3. The same calculation with Python, and day 15

- `median` gives 2430906.0 and `mean`, 1866531. The mean falls 564 thousand bytes lower.
- The line that decides the hours is `"horas": {h for h, n in cuantos.items() if n * 2 >= len(dias)}`: the number of days with that hour, times two, has to reach the total number of days.
- **Working days only.** The median bytes of `oficina` goes to 2,614,245 and the minimum, to 2,334,938. In destinations, the minimum goes from 1 to 4. For the other hosts almost nothing moves, because they work every day.
- **A Tuesday with a million bytes** would be within the fourteen-day baseline and outside the working-day one. It’s less than half of what an ordinary Tuesday sends, and the first baseline doesn’t notice. For a Tuesday the second is better. The cost is that it has ten days instead of fourteen.
- **Day 15:** `mostrador` is within on everything. `oficina`, outside on destinations: 16, with a maximum of 5. `grabadora`, outside on all three measures. `secado`, outside, below, on bytes, and it’s missing 15 and 18. `agente` has no history.

**What this doesn’t show:** anything about the causes. The program compares numbers.

## 4. From a deviation to a question

| | What changed | Everyday explanation | Record | How it ends up |
| --- | --- | --- | --- | --- |
| `grabadora` | 6,428,759,884 bytes, around 31 times the median; one more destination, `copias`; activity at 05 | A scheduled full backup | `tareas.txt` and `copias.log` | **Explained** |
| `oficina` | 12 new addresses on port 443, of around 2,000 bytes each, at 14 | A program update | `actualizaciones.txt` | **Open** |
| `secado` | 6,580 bytes, with a minimum of 8,050; 15 and 18 are missing | It was switched off | `tareas.txt` | **Explained**, according to the plan |

Your explanations may be others. What matters is that the record you chose can contradict them.

- **`grabadora`.** The task says “day 1 of each month, 05:00”, towards `copias`. The server’s record shows that backup from 05:00:47 to 05:40:41, finished fine, with 5,978,204,160 bytes of files. The flow has 6,214,508,320 because it counts whole packets, with their headers. The time, the destination and the size are covered. Besides, there was a similar one on 1 November.
- **`oficina`.** Updates run on Wednesdays at 18, from a single address, and none is noted down for 1 December. That explanation falls, and none of the twelve addresses is in `destinos.txt`. It isn’t proof of an attack: a web page can also request things from many addresses. What comes next is to look at which names `oficina` looked up around 14 and which program opened those connections.
- **`secado`.** The planned switch-off, from 14 to 20, covers exactly the two missing hours. The table says what was **planned**. To confirm that it happened, you can look at whether the filter has been changed or whether the host noted that it was switched off. If you left it open because of that, that’s fine too.

**`agente`** is compared with its registration: it needs three destinations and talked to four. The extra one is `copias`, at 13:05. `copias.log` shows that the server rejected it for lack of permission. It’s an **unwanted** attempt: its registration doesn’t ask for that destination and the server gave it no permission. The cause is still open: it may be an extra setting, a misunderstood request or someone else’s text that the agent obeyed. You look at the agent’s record at that time. If you left it **open** because the cause is missing, that’s fine too.

**What nobody marked.** `mostrador` sends around 41,500 bytes every day, at 06 UTC, 3 in the morning at the workshop, to `198.51.100.77:443`. `destinos.txt` has it as retired: it’s the remote support of a previous supplier, and the program still has to be removed. It’s **unwanted**. The comparison didn’t show it because it was there on all fourteen days: it adds to the median, the destinations and the hours. On 1 December nothing changed.

**The three traps:**

1. `grabadora`: it looked like the most serious deviation and it was the monthly backup. The fourteen days go from the 17th to the 30th, and never included a day 1.
2. `mostrador`: it looked like the calmest host and every day it uses a connection that has been retired.
3. `agente`: you can’t say whether 4.8 MB is a lot or a little, because it arrived that day.

**The fix.** One possible version:

- **When to recalculate.** `mostrador`, after removing the old program, with later days. `agente`, when it has two weeks, and without accepting the request to `copias`. `oficina`, when the 1 December matter is closed. The other two, on a fixed date or if their work changes.
- **Day 15 isn’t added.** With it, the range of destinations of `oficina` would go from 1 to 16, and the bytes of `grabadora`, up to 6,428,759,884. Next time it wouldn’t alert.
- **Who decides.** Nadia, who is responsible for `mostrador`, with one line per destination: what for, since when and when it’s reviewed. The program doesn’t decide it, and neither does having been there for fourteen days.
- **Next month’s backup.** Write down what’s expected: day 1, 05 UTC, towards `copias`, port 445, around 6,200 million bytes. That day it’s compared with that, and whatever else `grabadora` does, with its baseline. Making an exception for the whole host would hide anything else.

**What this doesn’t show:** that there isn’t another unwanted connection. The list of destinations may also be wrong or old.

## 5. A new round

Round 5:

| | Answer | What decides it |
| --- | --- | --- |
| A | `sin-historia` | It doesn’t appear in `historia.csv` |
| B | `bytes horas` | 3,325,046 bytes, with a minimum of 6,650,094, and activity at 07, which was never seen |
| C | `dentro` | Bytes and destinations within the range; the hours, the usual ones |
| D | `bytes destinos` | 304,263,450 bytes, with a maximum of 89,489,250; 10 destinations, with a maximum of 4 |

Hour 22 for B and C was seen on only three days out of fourteen: it isn’t usual, and it wasn’t there on day 15. If `check.sh` says “Ronda: todo coincide” (everything matches), your decision is right.

## 6. The umbrella factory

1. **Wrong.** 1,150 is within the range only because on the 9th there was a one-off sending of 1,400. It’s almost ten times the median, and no task is noted down for the 17th. It stays open.
2. **It holds.** 46 goes over the maximum, 44.
3. **Not enough evidence.** One measure was outside by a little, and destinations and hours are within. That also happens without anything having changed. The data doesn’t say whether there’s a problem.
4. **Wrong.** The stock server received both uploads on the 17th. What changed is the path: since the 16th the two are on the same subnet, and that traffic no longer goes through the router, where the sensor is.
5. **It holds.** It only says that the measures didn’t change, and that’s so.
6. **Wrong.** The list gives it a single destination, and `192.0.2.50` isn’t that one. Being there since the first day makes it usual, not necessary.
7. **It holds.** It talked to five and needs three. No history is needed to say so: it’s compared with what it needs.

**`corte`:**

- **What changed:** it sent 1,150 MB, with a median of 120, to three destinations, the usual number, and at the usual hours.
- **What has to be ruled out:** that the catalogue, or part of it, was sent again.
- **Which record does it:** the flows of the 17th separated by destination. If the extra went to the print shop, next comes the record of the print shop or of the program that sends the catalogue. If it went to another destination, that explanation falls.

**`deposito`.** With new days, the baseline would give zero and would say that the usual thing is to see nothing. It would be true and it wouldn’t help to notice a failure. You need another place to look from: the stock server’s record, which shows each upload, or a sensor that sees that subnet.

**The order.** A defensible one: first `192.0.2.50`, because it’s been there for at least fifteen days, goes out to the internet and nobody asked for it. Then the two extra destinations of `corte-2`, which is just starting and easy to correct, and then `corte`. `ventas`, last. Putting `corte` first, because of the amount of data, can also be defended if you explain it.
