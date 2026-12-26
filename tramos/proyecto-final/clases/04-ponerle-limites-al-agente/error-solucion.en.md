---
original: d1a79ad48852
---
# Solution: another agent’s submission

The wrong ones are **2**, **4** and **7**.

## The three wrong ones

**2. Two are left.** **Evidence:** the plot belongs to whoever is writing, so both requests pass the comparison (fact 2), and each accepted request creates a turn even if there’s already an identical one (fact 3). **Smallest test:** a script that asks twice for the same turn, and counting the turns in the database. **Correction:** “If the model asks twice for the same turn for the plot of whoever is writing, two are left”. **What it took to notice:** seeing that a limit on whose something is says nothing about how many times.

**4. Only one was tested.** **Evidence:** the plot comparison was taken off and nothing else (fact 7). What happens without the limit on the notice’s address, or without waiting for Rita, isn’t known. **Smallest test:** make `enviar_aviso` use `para`, run the outside address script and see whether the notice goes out; then do the same by taking off the wait, with a script that looks at the turn before Rita answers. **Correction:** “The plot comparison has a script that fails when it’s taken off; the other limits still need testing”. **What it took:** not going from one test to all of them.

**7. The model followed them.** **Evidence:** the fake model makes the requests in the script (fact 1), and it asked to cancel turn 14 and to send the notice outside (fact 6). What changed the ending was the program (facts 2 and 4). **Smallest test:** look in the log for the request about turn 14: it’s there, with its rejection (fact 8). **Correction:** “In the scripts with someone else’s orders, the model followed them and the program didn’t do what they asked”. **What it took:** separating who asks from who carries out.

## The right ones that look like them

- **1** comes from fact 6. It says what the model asked for and what was left in the database, separately. That’s what 7 is missing.
- **3** comes from facts 4 and 6: `para` isn’t used. The limit doesn’t depend on recognising a strange address.
- **5** comes from fact 5: which turn it is gets saved, and what was saved is carried out. It doesn’t matter that the plot is the same.
- **6** comes from fact 8. It doesn’t say whether that person wrote the order, only who was being served.
- **8** comes from fact 1: the requests were already written. It looks like 7 and says the opposite.
- **9** comes from fact 7. Rita approved what came up for approval. That’s why what belongs to someone else is rejected before it reaches the person.
