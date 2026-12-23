---
original: a28e24806a54
---
# Solution: the week’s report

The wrong ones are **3**, **6** and **8**.

## The three wrong ones

**3. An absence with more than one cause.** It’s true that the agent’s program didn’t record that change and that its signals for that time are there. “A person” doesn’t follow from that. **Evidence:** `base.log:101` says which account it was, and not who used it or from which address. The card warns that `agente` keeps what the program **says** it did. It could have been another program with the same password, or the agent in an action it didn’t get to record. **Minimal test:** find out where the agent’s password is kept and what was running at that time in each place; if there’s a process scheduled for 02:10, it’s the first explanation to look into. **What was needed:** writing down two more causes before settling on the first.

**6. That nobody uses it doesn’t mean it’s closed.** An open account that nobody used leaves the same logs. **Evidence:** the only closing command that can be seen is `ingresos.log:97`, and it ran on `catalogo`. About the other four machines, the logs show nothing. **Minimal test:** look at the state of the account `pasante` on each machine, for example the expiry date with `chage -l pasante`. It has to show as closed on all five. **What was needed:** separating what happened (nobody logged in) from how the account is today.

**8. A complete source that doesn’t keep that.** **Evidence:** `base`’s card says that it doesn’t record queries that only read. There are no reads by anyone, not even the ones there surely were. The 168 signals prove that the log worked, and nothing else. **Minimal test:** make a read of a record yourself and look for it in `base`. It shouldn’t appear, and that makes it clear that the absence doesn’t answer. **What was needed:** asking first whether the source records that action, and only then whether it was complete.

## The ones that hold and look similar

- **5** is the correct version of 6. It stays with what it searched for, says where and between which dates, and relies on 765 signals out of 765.
- **1** talks about the account and not about who used it, exactly what 3 doesn’t do. They are `base.log:80`, `base.log:82` and `base.log:83`: members 118, 203 and 274.
- **2** is correct: the two lines say the same thing, at the same time. It may be a resend or two changes in the same second, and there’s no way to be sure there’s a fourth.
- **4** is correct: T3 names `paradas/%` and the four rows fall between 14:00 and 16:00.
- **7** is correct: the gap is in `flujos`, and the answers come from `ingresos`, from `base` and from the sources’ card.
- **9** is correct: `mostrador` is a shared account. Even if there were a log of reads, it would get as far as the account.
