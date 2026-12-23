---
original: 0138b7040ffd
---
# Solution: the report on the two alerts

The wrong ones are **3**, **5** and **7**.

## The three wrong ones

**3. One line doesn’t speak for the other 339.** That it wasn’t another person is true; what is false is that this line is enough. **Evidence:** `lecturas.log:300` is one read out of the 340. If someone had read half of them from another machine, that line would look the same. **Smallest test:** search `lecturas`, at that time, for that account’s reads with `origen <> '10.4.1.40'`. You expect zero rows, with that hour’s signal. `agente.log:229`, which is the request for all 340, works too. **What it took:** asking whether the evidence covers every case or one.

**5. The rule was right.** **Evidence:** the rule raises an alert when the agent reads 100 or more different files from a folder it hasn’t read in seven days. It read 340 from `/fotos/`, and there are none in the seven days before. **Smallest test:** count the different files and search for earlier reads of `/fotos/`. You expect 340 and zero. **What it took:** separating two questions. Did what the alert says happen? Yes. Was it allowed? Also yes. That is “allowed activity”.

**7. Almost ten hours are missing.** **Evidence:** a permission lasts 24 hours at most, and the reads started at 14:06 on the 19th. One granted at 15:00 on the 18th would have been valid, and that search doesn’t see it. That the source is complete counts for the hours that were looked at. **Smallest test:** the same query from 14:00 on the 18th, with its 25 signals. You expect zero rows, and only then does it fall. **What it took:** working out the start of the search from how long a permission lasts, not from the day of the alert.

## The ones that hold and look like them

- **1** is correct: `permisos.log:212` shows what there was. To say there wasn’t another you need a search.
- **2** looks like 3, and the evidence is different: that line is the request for the 340, not a single read.
- **4** is correct. Without saying it is the only text that day, it wouldn’t be enough: there could be another one before. The reads ended at 15:34:10, and the text was read at 15:52:40.
- **6** is correct: the outcome depends on there being no permission. Who wrote the text goes in what isn’t known.
- **8** looks like 7, because both are about signals. Six are missing from `ingresos` on `bibliobus`, and neither of the two outcomes rests on that source.
- **9** is correct: the text came when the reads had ended, and it can be there just the same with any of the four. It is a row for the separate list.
