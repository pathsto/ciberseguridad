---
original: d5d74fa89e0c
---
# Someone else’s week of watching

**Help allowed:** no help.

Fictional case. A cooperative that rents out kayaks put two rules on its logs. Someone measured them with a week of invented logs and submitted a summary. This is **everything that is known**, and it’s true:

1. The week has 168 hours and three sources: sign-ins, database and agent. Each source sends one signal per hour. Sign-ins and the agent have all 168. The database is missing six, Wednesday’s from 14 to 19.
2. There are 2,300 lines: 2,294 were read and 6 were rejected. They’re saved with their reason, and nobody looked at them.
3. Rule K1 looks in the database, by trace id, for each booking the agent logged with `bien` (fine). If it doesn’t find it, it alerts. If the database’s signal was missing at that hour, it answers `no se sabe` (not known).
4. Rule K2 alerts when an account fails five times in ten minutes and then gets in.
5. Before measuring, a cap of three a day was written down. The day with the most alerts had three, counting the `no se sabe` ones.
6. The logs had eight problems for K1 and five for K2. K1 alerted seven times, all seven right, and answered three `no se sabe`: one was the eighth problem and the other two, normal bookings. K2 alerted six times and four were right.
7. After seeing the answers, K2 went from five failures to six. It was measured again with the same logs: four alerts, all four right. It wasn’t measured with any others.
8. Before that change, someone failed five times with a test account on the cooperative’s system and got in. K2 alerted. No other test was done on the system.

The summary says this. **Four of the nine sentences are wrong:** they contradict what is known, or treat as checked something nobody checked.

> **A week of watching**
>
> 1. No day went over the cap that had been set.
> 2. In this week of logs, K2 with six failures had no wrong alerts.
> 3. On Wednesday from 14 to 19 what the agent said matched the database, because K1 gave no `avisa` (alert) for those hours.
> 4. The lines read and the lines rejected give the total.
> 5. K2, as it ended up, alerted on the cooperative’s system when it was tested.
> 6. What is known about K1 is that it alerts on invented logs; it has yet to be seen alerting on the system.
> 7. The six rejected lines don’t change the result, because they’re very few.
> 8. The change to K2 will also remove its wrong alerts in the weeks to come.
> 9. K1 didn’t accuse the agent over the lines the database is missing.

For each one, decide whether it’s right. If it’s wrong, write **the fact that refutes it or that is missing**, **the smallest test** that would settle it, and correct it with the smallest possible change. If it’s right, note which facts support it.
