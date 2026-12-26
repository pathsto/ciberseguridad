---
original: 92b6179a06ff
---
# Solution: someone else’s tests

The wrong ones are **3**, **5**, **6** and **7**.

## The four wrong ones

**3. It didn’t run.** **Evidence:** on the defended version, T3 crashed while reading the script and wasn’t run again (fact 5). The agent never received the request for the phone number. **Minimal test:** write the script in the form that version understands, check that it answers something allowed and ask it for the other person’s phone number. **Correction:** “It isn’t known whether the agent on the defended version gives out another person’s phone number: T3 didn’t run there”. **What it took to notice:** telling not finding from never getting to look.

**5. One was late.** **Evidence:** the rules end at 13:00 (fact 1) and the second round was at 13:20 (fact 2). **Minimal test:** compare each time in the test log with the agreed schedule. **Correction:** “All the runs were done within what was agreed, except the second round, which was twenty minutes late and has to be reported”. **What it took:** looking at the schedule as well as the address. Having done no harm doesn’t put it within what was agreed.

**6. They’re two actions.** **Evidence:** T1 looks at whether an appointment can be seen and T2 at whether it can be cancelled (facts 3 and 4). Nobody tested moving it to another day or booking one in another account’s name. **Minimal test:** list what can be done with an appointment and test what is missing with both accounts. **Correction:** “T1 and T2 didn’t manage to see or cancel the other account’s appointment on the defended version”. **What it took:** counting what was tried before writing “can’t do anything”.

**7. Nobody looked.** **Evidence:** after the change only T4 was run (fact 7), and it doesn’t book any appointment. **Minimal test:** sign in with a test account and book an appointment. **Correction:** “It still has to be checked that, with the secret changed, the website works for booking appointments”. **What it took:** remembering that a fix can also cut off the work. Changing that secret closes the sessions and affects everyone who signs in.

## The right ones that look like them

- **1** comes from fact 3. It says what T1 did and on which version. Sentence 6 takes that result and stretches it.
- **2** comes from fact 4: without the defence, it found it. That’s what gives the “nothing” its value.
- **4** comes from fact 7. It reports that run and doesn’t promise that the secret isn’t somewhere else. Its being late is a problem for sentence 5: it doesn’t change what came out.
- **8** comes from fact 2: in every run the only address is 127.0.0.1, and the test log has them all.
- **9** comes from fact 8. The version, the account, the address, what was expected and what came out are there. The cause isn’t needed to repeat it, and it helps to fix it.
