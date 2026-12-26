---
original: 0eb42131f7dd
---
# A finding someone else can use

## Who it’s for

A finding isn’t proof that you’re good at searching. It’s a job for someone else: a person who wasn’t there has to be able to **understand it, repeat it and fix it** without calling you. If a piece of information is missing, that person will test something else, it will come out fine and they’ll close the matter.

## Five sections

1. **Condition.** What you need to have in order to do it: an account, a file, being on the same network.
2. **Evidence.** On which version, which steps, what was expected and what came out.
3. **Effect.** What is achieved, as far as it was seen.
4. **Cause.** Which decision or which line allows it.
5. **Fix.** What to change and how you’ll know it’s done.

Two of them are often mixed up. “One member can see another’s address” is what happens. “The page uses the number that comes in the web address and never asks whose it is” is the cause. Whoever fixes the first hides the link. Whoever fixes the second changes the page.

## A solved case

Fictional case. On the website of a community plant nursery, a finding said this:

> “You can see other people’s orders. It’s extremely serious. I tried with several and you can see all the customers’ data. The permissions need checking.”

This is how it ended up:

| Section | Text |
| --- | --- |
| Condition | Any customer account. The order number is in the web address and goes up one by one |
| Evidence | Test copy, version of 3 May. With `cliente1` you open `/pedido/12`, which belongs to `cliente2`. A rejection was expected. The page came up, with `cliente2`’s name and phone number |
| Effect | Another customer’s name and phone number can be read. It was tested with that order. Changing it wasn’t tested |
| Cause | The page looks up the order by its number and doesn’t compare its owner with the account asking for it |
| Fix | Compare before showing. With `cliente1`, `/pedido/12` has to be rejected, and their own order, `/pedido/9`, has to open as before |

Look at the decisions:

1. **“Several” and “all” are gone.** It says which order was opened. One is enough to show the flaw, and there’s no need to gather extra data.
2. **The phone number isn’t copied.** It says that it appeared. The report will pass through more hands than the website.
3. **The effect includes what wasn’t tested.** Whoever decides how urgent it is needs to know that changing an order is an open question.
4. **The fix brings both checks:** the one that has to stop getting through and the one that has to keep working.

## What isn’t fixed, and testing again

There’s hardly ever time for everything. Whatever stays open carries **who accepts it, until when and what is done meanwhile**. “Pending” isn’t a decision: nobody made it.

After a fix, you run again the test that found the flaw. That one isn’t enough:

- **the other tests,** because two defences may depend on the same line;
- **everyday work,** because the quickest way for a test to give “nothing” is for the page not to open for anyone.

With all that done, you know that this flaw didn’t appear along that path, on that version. You don’t know that there are no others.

## To take away

- First you write what is allowed, what isn’t and when to stop.
- Each test has a control. Without it, “nothing” and “didn’t run” look the same.
- A test counts once it has been seen to find something.
- A finding can be repeated from what is written, and names the cause.
- After fixing, everything is tested again. Whatever stays open has a name and a date.

> **Sources:** that a finding should bring what is needed to understand it, repeat it and resolve it, that sensitive data should be masked and that the second round should say how each one ended up comes from “Findings”, in [Reporting Structure](https://wstg.owasp.org/latest/18-Reporting/01-Reporting_Structure/), from the OWASP Foundation’s Web Security Testing Guide, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Looking for the cause and not only the symptom comes from [SP 800-115](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf), by the National Institute of Standards and Technology, link only. Changes: summary, the five sections and the examples. This text is shared under the same licence as the OWASP guide.
