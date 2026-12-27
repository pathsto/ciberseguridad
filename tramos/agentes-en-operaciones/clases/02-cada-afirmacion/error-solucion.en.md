---
original: e8c810d04a16
---
# Solution: the summary for Elsa

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. It takes the agent’s sentence as checked.** **Evidence:** E-108 says `resultado` = fallido (failed). **Smallest test:** read the program’s line, «E-108 (…): resultado = fallido», next to the one the agent wrote. **What it took:** remembering that “checked” is about the citation. **Why it matters:** Elsa would go and inspect `carpetas` as if someone had got in.

**5. It turns an “it isn’t known” into a “no”.** **Evidence:** R-1 says `resultado` = sin dato (no data). **Smallest test:** look in R-1 for the word that says it’s safe. It isn’t there. **What it took:** looking at the reason for the rejection, as well as the state. That the tool has no data says nothing good or bad about the address.

**8. The first half of the reason sounds good and the rule is a different one.** **Evidence:** in `revisar`, every inference ends in `PARA_REVISAR`, without looking at what it rests on. **Smallest test:** both claims A-14 rests on are checked and it was still left for review. **What it took:** separating “the facts are true” from “the facts are enough to conclude this”.

## The correct ones that look like them

- **1** is correct, and it’s what 2 forgets.
- **3** is correct. It looks like 5: both come from a rejection, and this one stops at “it isn’t known”. It also gets the hours right: from 02:00 to 02:20 `bar-1` was complete and there are no events from that account; the gap starts at 02:20.
- **4** is correct for the same reason: the citation is missing, and that doesn’t prove the opposite.
- **6** is correct. Here the rejection does bring data that contradicts the claim: E-101, a successful sign-in.
- **7** is correct: from 02:19:45 to 02:31:40 is almost twelve minutes, with the same account and the same address.
- **9** is correct: `hotel-1` isn’t among the machines that send records to the `archivos` source, and the query didn’t include it.
