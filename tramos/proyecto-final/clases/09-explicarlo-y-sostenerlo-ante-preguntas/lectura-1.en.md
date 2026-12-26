---
original: 803d8c7e6117
---
# One report, two readers

## Whoever decides and whoever maintains

The same work gets told twice. Whoever coordinates has to **decide**: what gets done, what it costs and which risk they accept. Whoever administers the systems has to **maintain it**: repeat a check, understand a change, know what to look at next month.

If you give the first person the second one’s detail, they don’t decide: they take your word for it, or leave the report for later. If you give the second person the first one’s summary, they can’t do anything with it.

That’s why the two are separate. One page at the front, which makes sense on its own. The rest, behind it.

## A decision, its cost and what remains

A finding isn’t a decision. “The storeroom door doesn’t close” informs. “Change the lock: two hours, and only one person holds the new key” can be answered with a yes or a no.

Each decision carries three things:

- **What you propose.** An action, not a topic. “Account security” is a topic.
- **How much it costs.** In the unit that person works with. If you don’t know part of it, say which part.
- **What risk remains even if they say yes.** It’s what gets forgotten most. Without it, a “yes” sounds like “problem over”.

## A worked example

Fictional case. A community garden waters its beds with a program that opens the taps at night. Someone reviewed it and wrote this first page:

> It was detected that the controller did not validate the origin of requests on the LAN, and the implementation of an ACL was therefore carried out. Evaluation of sensor redundancy is recommended. The system has been secured.

Rosario, who coordinates the garden, can’t do anything with that. The second version:

> Until Tuesday, anyone with the wifi password could open the taps. I fixed it: now they only open from Damián’s phone.
>
> I need you to decide whether we buy a second moisture sensor. It’s four hours of work. If the one we have breaks, the program waters as if the soil were dry. With two, we would notice. What neither of them prevents is a power cut.

Look at what changed:

1. **You can see who does each thing.** “The implementation was carried out” doesn’t say who. “I fixed it” does.
2. **The problem is told by what could happen**, and not by the name of the part.
3. **The acronyms are gone.** Damián will find them in the technical part, where they are useful.
4. **The recommendation became a question that can be answered.** It has a cost, and it has what is left unsolved.
5. **“Has been secured” disappeared.** It was the most reassuring sentence, and no test supported it.

Writing clearly isn’t saying less. The second version has a fact the first one hid: what happens if the sensor breaks.

> **Source:** separating a summary for whoever is in charge, without jargon and told by its effect, from the findings for the technical team comes from sections 2 and 3 of [Reporting Structure](https://wstg.owasp.org/latest/18-Reporting/01-Reporting_Structure/), in the OWASP Foundation’s Web Security Testing Guide, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Saying who does what and taking out hidden verbs, from [Writing for understanding](https://digital.gov/guides/plain-language/writing), by Digital.gov, public domain in the United States. Changes: summary and example.
