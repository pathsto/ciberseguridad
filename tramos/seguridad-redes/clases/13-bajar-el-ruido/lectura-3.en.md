---
original: 1d38ad0177fa
---
# Choosing a change that can be reviewed (8 min)

Making an exception for `monitor` looks perfect: the noise goes away and no new case is missed. But that count is about **a morning that has already happened**. It says none of the known problems came from `monitor`, not that one never will.

If someone uses `monitor` tomorrow to get into another console, the rule stays silent. And since nobody gets an alert about what raised no alert, it doesn’t get noticed either.

## Three things to write down

- **Reason.** Which alerts it removes and why they’re useless: is the rule wrong, or right about something allowed?
- **Scope.** The smallest part that solves the noise: which rule, which host, what for.
- **Review date.** The day someone looks again at whether it’s still needed. The NIST guide asks for tuning to be reviewed periodically, and singles out the exception lists.

Compare two records from the workshop, a fictional case:

| | Record 1 | Record 2 |
| --- | --- | --- |
| Reason | It’s very noisy | `monitor` checks the boiler every hour; it’s on its task list |
| Scope | `monitor`, in every rule | `monitor` towards `caldera:8080`, in this rule |
| Review | | 1 March, or earlier if the task changes |

Both remove the same three alerts from that morning. The count alone doesn’t tell them apart. The difference shows up the day `monitor` does something else.

## Usual doesn’t mean allowed

When you describe what’s usual on a network, its everyday values and times, you find things that repeat every day. That something repeats helps you find what to ask about. It doesn’t answer the question: a connection nobody asked for can also happen every night. An exception rests on who allowed it, not on how many times it happened.

## Try it on another week

If you choose the change by looking at one week and measure it on that same week, it will come out well: you made it to measure. That’s why it’s worth:

1. choosing it with some alerts;
2. measuring it with **others**, that you didn’t look at when choosing;
3. counting the three numbers both times.

That doesn’t prove nothing will be missed either. It proves it worked on two weeks instead of one.

One more thing that helps: silencing an alert doesn’t always mean deleting the data. The NIST guide says that in some products turning off an alert also turns off the detection, and in others detection goes on without alerting. Knowing which one you have tells you whether you’ll be able to look up later what was silenced.

## To take with you

- How much of the queue is useful depends on the rule and on how many problems there are to find.
- You count three numbers: useful, useless and missed cases. One alert less isn’t always one case less.
- If the rule was wrong, you correct it. If it was right about something allowed, you make an exception for just that.
- “Nothing was missed” means “nothing that we know of, on the days we looked at”. That’s why the change carries a reason, a scope and a date.

> **Reference only:** [NIST SP 800-94](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-94.pdf), §3.2.3, in English. Paraphrased; the case and the records are our own.
