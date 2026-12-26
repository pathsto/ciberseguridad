---
original: 0170d14e76b7
---
# Solution: the library’s submission

The wrong ones are **2**, **5** and **8**.

## The three wrong ones

**2. The test looks at the old service.** **Evidence:** it uses a pretend service that answers with an error (fact 4), and the new one doesn’t answer like that: it says “received” (fact 3). With that test, the result was going to be the same whatever changed. **Minimum test:** have the pretend service answer like the new one, “received” and then the report, and see whether the program notes the bad address. **Correction:** “A badly written address is no longer noticed when sending: `test_direccion_mala` still imitates the old service”. **What it took to notice:** asking whether the test could fail because of the change.

**5. There’s nowhere to go back to.** **Evidence:** the old service closes on Friday. Tuesday’s rehearsal worked because it still existed (fact 6). **Minimum test:** repeat the rehearsal with no connection to the old service: the commit comes back, and no reminder goes out. **Correction:** “Until Friday you can go back to the earlier commit. After that, if the new service fails, Elsa makes phone calls”. **What it took:** putting a date on the way back.

**8. It moved.** **Evidence:** before, the service warned on the spot. Now the warning is a report that goes to a mailbox nobody reads (facts 3 and 9). **Minimum test:** send a reminder to a badly written address of your own and see, the next day, whether anyone at the library found out. **Correction:** “The risk of not hearing about a bad address moved to the report, and it still has to be said who reads it”. **What it took:** following the information all the way to a person.

## The right ones that look like them

- **1** comes from fact 1: 5 plus 2 is 7.
- **3** comes from fact 2. It’s about where the change was made, not about how far its effect reaches.
- **4** comes from fact 5. It’s also a test that passed before and after, like the one in sentence 2. The difference is that what it looks at doesn’t depend on the service.
- **6** comes from fact 8. An option that was ruled out can still be well thought through.
- **7** comes from fact 7. It says “at least one”, and one arrived.
- **9** comes from fact 6, and only speaks about that day. It’s what sentence 5 stretches to the following month.
