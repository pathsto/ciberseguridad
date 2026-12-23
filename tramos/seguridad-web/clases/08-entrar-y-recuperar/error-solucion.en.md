---
original: 77c2510aafec
---
# Solution: the notes on the two doors

The wrong ones are **2**, **7** and **9**.

## The three wrong ones

**2. A thousand accounts are a thousand different failure counts.** Each name adds a single failure, and the wait starts at the third. **Evidence:** the table of rules in part 3: the first three failures of each name answer 401. **Minimal test:** one attempt with the same wrong password for `ana`, `bruno`, `tomas` and `carla`. All four answer 401; if the limit stopped it, one of them would answer 429. **What it took to notice:** asking what repeats. In that attack the password repeats, and the limit counts names.

**7. Half an hour is enough to use it again.** The link stays in the email and in the browser history. If it is not used up, someone who finds it 10 minutes later changes the password `ana` has just chosen. **Evidence:** the “only once” rule in part 4, and the application from the start, which accepts the same link twice. **Minimal test:** use the link with one password, use it again with another without moving the clock, and sign in. The first one has to get in; if nobody uses the link up, the second one gets in. **What it took to notice:** separating two risks. Expiry limits how long it works; using it up limits how many times.

**9. The page does not show what was written.** It is made precisely to say nothing. An application that writes an extra message would give the same page. **Evidence:** the messages are in the file, not in the response. **Minimal test:** request the link for both names and count the lines in the file: there has to be one, for `ana@correo.example`. **What it took to notice:** looking where the effect is left. That there is no message for the invented name is true in this application; what is wrong is saying that the page shows it.

## The correct ones that look like them

- **1** asks you to look at what the page does not say, which is what **9** lacks.
- **3** and **4** talk about the limit with a single name, which is what this limit does look after. **4** says “could”, and with that rule changed it would be so: each attempt would start the wait again.
- **5** is correct. With a short code, six digits for example, it would not be enough: the hashes of all of them can be calculated.
- **6** is correct: the application asks for the time from the function the test gives it.
- **8** is correct and does not promise too much: it talks about that header and that test, and it looked at the message, which is where the effect is left.
