---
original: 3e998ca24824
---
# Solution: the guide to adding the south zone

The wrong ones are **2**, **4** and **6**.

## The three wrong ones

**2. Noting it down isn't giving notice.** `revocar.sh` writes in `sur`'s register, which is on its computer. The desks look at the list they have, and that one didn't change. **Evidence and smallest test:** publish a list, run `revocar.sh` and verify with the earlier list: it gives `OK`. That's what happened in part 4 with `norte-lunes.crl`. **What was needed:** publishing a new list with `publicar.sh` and having each desk receive it.

**4. The new certificate also works for whoever copied the key.** The list names serial numbers, not keys. The new certificate has another number and isn't on the list. **Evidence and smallest test:** in part 4, `reloj-07b` is accepted with the same list that rejects `reloj-07`. That one had a new key. With the old key the list would answer the same, because it doesn't look at it, and the copy would work again. **What was needed:** a new key pair, as well as the new certificate.

**6. The clock issued by mistake is accepted.** `pathlen:0` counts the authorities left **in the middle**, and the last certificate in the chain isn't counted, even if it says `CA:TRUE`. **Evidence and smallest test:** in part 3, `reloj-08` was issued with an intermediate's limits and gave `OK`. What got rejected, with error 25, was `reloj-98`, the one `reloj-08` signed. **What was needed:** reading which of the two the limit acts on. `pathlen:0` holds back the damage from the mistake, not the mistake. The badly issued clock gets revoked and issued again.

## The correct ones that look like them

- **1** is correct: without the intermediate the chain doesn't reach the root. It's error 20 from part 3.
- **3** is correct: the signature covers the whole list. It doesn't say it's the latest: for that you have to look at the dates.
- **5** is correct: `emitir.sh reloj-07 reloj-99 reloj` finishes without complaint, and the rejection only appears in `openssl verify`.
- **7** is correct: the root signs itself, and anyone can do that.
- **8** is correct: it's error 12, and no clock is revoked.
- **9** is correct: without `-crl_check`, `reloj-07` gives `OK` even though it's revoked.

Shortcuts don't work here: the wrong ones are neither the longest nor the shortest, and 3 and 8, which are both about the list, are correct.
