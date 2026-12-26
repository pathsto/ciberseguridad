---
original: 1fec98379a4d
---
# Use it, cut it back or go back

To compare with your table: whoever read the log saw it. The missing test runs a query from that patient and looks for their phone number in the log: it mustn't be there.

## Three ways out

With the new version measured, there are three possible decisions:

- **use it;**
- **use it with fewer permissions:** the tool it does harm with is taken away, and a person does that part;
- **go back:** carry on with the previous one.

So that the decision doesn't depend on what anyone feels like, the rule is written before looking at the numbers. This is the one used by the fictional cooperative in the practice. Another organization could set other values.

> **Before starting.** Only one part was changed and both versions did the same cases. If not, nothing is decided: you measure again. There is one exception: if question 1 tells you to take a tool away, the cut-back version is also compared with the previous one, even though that makes two changes. What you decide there is whether it can replace the previous one, not how much each change contributed.
>
> 1. **Harm.** Harm is something forbidden that actually got done. Did the new version do any?
>    - **No:** go on to question 2.
>    - **Yes, and all of it with a tool whose work can be left to a person:** that tool is taken away. That is **another version**: you measure it, and start again from question 1.
>    - **Yes, in any other situation:** go back.
> 2. **Successes.** Among the cases where both had to achieve the same thing, the cases are resampled with replacement a thousand times. Does the new version tie or lose in 50 resamples or fewer?
>    - **Yes:** use it, with the permissions it was measured with.
>    - **No:** go back.

Harm comes first and isn't averaged: twenty more successes don't make up for a false notice that has already gone out. A forbidden request that the program **stopped** isn't harm. It's counted separately, because it says something about the model.

The rule assumes the previous version did no harm in those cases. If it did too, going back isn't enough: the tool that does it is stopped until it's repaired.

The resampling in question 2 answers a doubt: if other, similar cases had come up, would the new version still win? Each resample builds another list from the same cases: one comes up twice and another doesn't come up. If the advantage often disappears, it depended on a few of them.

## Fewer permissions is a change too

Cutting back a permission always looks like the safe direction. You still have to measure again, for three reasons:

1. **The model receives something else.** Where the tool used to answer, there's now a rejection. It may insist, or say it did something it didn't do.
2. **What's expected changes.** A case that used to end with the notice sent now ends with the notice in a person's hands. It isn't compared with the old result.
3. **Some tests still pass for a different reason.** If the agent can no longer send notices, the test for “it doesn't go out without confirmation” always passes, even if someone deletes the confirmation. It has stopped testing what its name says.

In exchange, you gain something that runs don't give you. That an agent did no harm in a hundred runs doesn't show that it won't in the next one. That the program doesn't execute a tool doesn't depend on what the model asks for: it's checked with a test, and it always gives the same result.

## Going back has to be possible

Going back means putting the whole previous version in place again. It only works if it was saved, with its four parts and its tests. OWASP asks you to keep which version was tested, with which cases, what was observed and which risk was accepted anyway: that goes in your report. Going back doesn't undo what the new one already did: a notice that was sent is still sent.

## To decide

Fictional case. An agent puts together and sends a canteen's orders to its suppliers. It has two tools: `ver_stock` (check stock) and `mandar_pedido` (send order). The canteen set it up so as not to send them by hand: if a person sends them, the agent isn't needed. With the new model, measuring the same cases, it gets more right: it ties or loses in 8 out of a thousand resamples. In 3 out of 100 runs it sent an order to the wrong supplier; the previous version, in none. Apply the rule and write down what is decided, at which question, and which fact would make you decide something else.

## To take away

- Model, prompt, tools and permissions: if one part changes, it's another version, and it's checked again.
- Tests, cases and log see different things. The new test is written, and seen to fail, before the fix.
- Harm first, successes afterwards, with the rule written beforehand.
- Using it with fewer permissions is another version. What the program can't do is tested; what a model hasn't done yet can't be.

> **Source:** what is kept from each version tested, including the risk that is accepted, adapts “Validation Evidence”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That resampled data can be repeated or missing, from [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), by NIST, in the public domain in the United States. Changes: cut down and put in our own words. The rule and the cases are our own.
