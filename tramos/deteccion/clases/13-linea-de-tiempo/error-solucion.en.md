---
original: 117850228959
---
# Solution: the 26 January report

The wrong ones are **2**, **4** and **7**.

## The three wrong ones

**2. It started afterwards.** **Evidence:** `flujos.log:5` is at 14:10:00 ±6 and the last read, `lecturas.log:6`, at 14:09:05 ±3. That is 55 seconds, and the margins add up to 9. **Smallest test:** `python3 taller.py mostrar corregida`, and look for the two lines: the connection has to come out further down, and the pair must not be in `pares.csv`. **What it took:** noticing that the sentence is true with the **marked** times: 14:07:10 falls between 14:06:20 and 14:09:09. The report says it uses the corrected ones, and an uncorrected one slipped in here. It matters: if it started afterwards, it may have carried all 340 files.

**4. It is known: 530 came first.** **Evidence:** `base.log:4` and `base.log:5` are from the same clock, the one on `catalogo`, and nobody adjusted it in between. Both carry the same error, so 14:31:05 comes before 14:31:12. **Smallest test:** look for the pair in `pares.csv`: it must not be there. **What it took:** first asking which clock each time comes from. The sum of 7 against 8 is done correctly; it is for different clocks.

**7. The times do not show that.** **Evidence:** `lecturas.log:5` is at 14:06:16 ±3 and `agente.log:5`, at 14:06:17 ±1. They are 1 second apart and the margins add up to 4: the pair is in doubt. **Smallest test:** look for it in `pares.csv`: it has to be there. **What it took:** not reading the order of the list as a result. Here logic also says the opposite: a server does not hand over what it has not been asked for yet.

## The ones that hold and look like them

- **1.** `ingresos.log:3` showed 14:07:20 and corrected it is 14:01:08 ±8. The read is at 14:06:03 ±1.
- **3** uses the same sum as 4 and is right. `ingresos.log:4`, 14:09:56 ±8, and `flujos.log:5`, 14:10:00 ±6, are from two clocks: 4 seconds against 14.
- **5.** From 13:59:28 ±8 to 14:06:03 ±1 there are 395 seconds. In the worst case there are 386, and six minutes are 360.
- **6.** From 15:10:00 the clock on `puesto-1` is 0 seconds ahead, with ±1. Before that it was ±8.
- **8** looks like 7 because it also speaks of a few seconds. The difference is that `agente.log:4` and `agente.log:5` are from the same clock: if it was fast, it was fast in both.
- **9.** From 14:09:05 ±3 to 14:12:38 ±1 there are 213 seconds. In the worst case, 209. With the time from `base.log:3`, 207. Three minutes are 180.
