---
original: 470b657ac799
---
# Solution: the summary for the meeting

The wrong ones are **2**, **6** and **8**.

## The three wrong ones

**2. Criterion 2 doesn’t ask for harm.** **Evidence:** it says you escalate if `copias` did something that isn’t its job, “even if no damage is visible”. `copias` logs in once a day, at 03:00, from `10.4.1.30`; that time it logged in at 11:52 from the front desk. **Smallest test:** read criterion 2 again next to case C. It has to be met with the first two lines, without using the third. **What was needed:** going through all four criteria, not just the one about damage.

**6. There are 222 lines and 216 records.** **Evidence:** six lines arrived twice. **Smallest test:** the query in part 4, with `COUNT(*)` and `COUNT(DISTINCT objeto)`: 222 and 216. **What was needed:** asking what each number counts. Your working notes said 222, and a working note gets checked before you pass it on.

**8. Two are missing.** **Evidence:** the signals from `agentes` for 14 and 15 aren’t there: there are 10 out of 12. **Smallest test:** the query for the signals in part 4. **What was needed:** looking at whether the source was complete before trusting it. It’s what prevents you from saying that nothing got out.

## The ones that hold up and look like them

- **1** looks like 2: both are about a case with no harm. In both you have to escalate, each by its own criterion.
- **3** is right: the pause can be undone and the read can’t.
- **4** looks like 6 and uses the right number: 900 minus 216 is 684. It comes from `lecturas.log`, which has its 12 signals.
- **5** is right: `rocio` doesn’t administer machines, it’s been 15 minutes, `/socios/` wasn’t touched and there’s no decision pending from Irene.
- **7** is right: it’s what “Clear, Live Handoff” asks for.
- **9** is right: `bitacora.txt:11`. The copy has to be made before 15:00.
