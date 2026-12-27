---
original: 398a02da5775
---
# What the program looks at before moving

## Raising: that it exists, and that there’s room

The program asks two questions, in this order:

1. **Does it cite an event that exists?** An event is a line a system wrote down when something happened. If it doesn’t exist, the alert stays where it was.
2. **Is there room under the limit?** If there is, it goes up. If not, it doesn’t move and goes on the **waiting for a place** list.

That’s little, on purpose. It doesn’t check whether the event is serious: whoever opens the alert will see that soon enough.

The order matters. A request without an event doesn’t take up a place or go on the waiting list.

## Lowering: that everything is checked

Reminder: a **claim** has a text, a type (fact, absence or inference) and its evidence, and the program checks the evidence, not the sentence. A fact cites a record, a field and its value. An absence says what was searched for, where and at what hours; it counts if the search gives zero and no data is missing for that time. An inference can’t be checked that way: its state is “for review”.

To lower an alert, **all three** have to be met:

1. **It brings at least one claim.**
2. **All of them** come out checked. “For review” isn’t checked.
3. **Each one is about this alert:** it names its machine or its account.

The first one looks unnecessary. But “are they all checked?” gives yes when there are none. In Python, `all([])` gives `True`. A request with nothing in it would pass the strictest check.

If something fails, the alert stays in its place in the queue, with the reason written down. If it passes, it leaves the queue and goes on the **lowered** list. It isn’t closed: a person still has to review it.

## Checked doesn’t mean it was right to lower it

Fictional case, the cable car one. The agent lowers T-2 and says: “It’s the clock’s account, which always fails”. It cites two facts:

- event 31, `cuenta` (account) = reloj (clock);
- the inventory, about the reloj account: `uso` (use) = recording the time of each trip.

Both are true and are about T-2. The program lowers it. Whoever opens the whole records sees something else: the attempts came from an outside address, and the clock is in the machine room. The facts were true and the alert mattered. The agent told what supported its idea and **didn’t tell the rest**.

No rule of this kind can stop that, because it looks at what was cited. What the rules do is put T-2 on a short list instead of losing it at the bottom of a long one.

## Counting isn’t enough

At the end there have to be the same alerts as at the start, **once each**, between the queue, the lowered ones and the closed ones. Adding up isn’t enough: if one was lost and another was repeated, the total is the same.

There also has to be a reason for each request, including the ones that weren’t carried out. Without that, nobody can review later why something was moved.

## One to complete

The cable car’s agent asks to lower T-7, a warning from the `boletería` (ticket office) machine. It brings two claims:

- a checked fact: event 40, from the `boletería` machine, says `resultado` (result) = correcto (successful);
- an absence: there were no failures on `boletería` from 09:00 to 12:00. The search gives zero. That day no data arrived from that machine between 10:30 and 11:00.

Complete in your notes: “The first claim… The second… T-7 ends up in…, with the reason…”.

> **Sources:** asking for more to dismiss than to escalate, from §V.A of [From Investigation Failures to Reliable SOC Agents](https://arxiv.org/abs/2610.10608), by Tsegai, Kantchelian, Yao and Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Recording what is done with each alert, so that none is dismissed without a good reason, from “Triage quality” in [Building a Security Operations Centre](https://www.ncsc.gov.uk/collection/building-a-security-operations-centre/incidents), by the UK’s National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary and application to an agent’s requests. The rules and the case are our own.
