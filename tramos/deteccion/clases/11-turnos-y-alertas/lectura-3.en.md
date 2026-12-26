---
original: 4695ae4d78e1
---
# Testing the change without rewarding haste (8 min)

To compare with your table:

- **“A closed account signed in”.** Interrupt. It doesn’t go off because it hasn’t happened, and if it does nobody else alerts. Leaving it on costs nobody any attention.
- **“One wrong password”.** Retiring it is reasonable: there is nothing to do, and another rule watches for insistence. Sending it to working hours can be defended too, if someone is going to use that list for something.

## Running the month again

A decision sounds good until it’s tested. The cheapest way is to take the alerts that already happened and ask what would have happened with the new rules. You look at three things at once:

1. **The load.** Does any shift go over the limit?
2. **The real cases.** Does each one keep at least one alert?
3. **The delay.** How much later would each one have been seen, and could it wait that long?

Just one isn’t enough. If you switch off every rule, the load is perfect. If everything goes to working hours, no alert is lost, and on Saturday night someone gets in who is seen on Monday.

**What this test doesn’t say.** The decisions were chosen by looking at that same month, so it was to be expected that they’d do well there. You can only run again what some rule already raised: a problem nobody saw isn’t in the spreadsheet. And it measures when the alert **arrives**, not when someone deals with it. That’s why each decision has a date: after two or four weeks you repeat the count with new alerts.

## The measure that spoils itself

If people close 100 alerts a week, it’s tempting to measure who does it fastest and give them a prize. Three problems:

- **Whoever closes controls it.** The shortest way to lower the closing time is to close without looking. In the spreadsheet it looks the same as a job well done, with a better score.
- **It mixes different things.** A guide by PagerDuty, a company that makes software for on-call teams, warns that mean time to acknowledge and mean time to resolve are blunt measures: they don’t separate what matters from what doesn’t. Ten one-minute closes cover up one that needed two hours.
- **It pays for the symptom.** Whoever finds the cause and gets the rule to stop going off closes fewer alerts than whoever closes them every day.

This isn’t just theory. A study with analysts at security centres reports that some are assessed on the tickets they close, and that the pressure leads to mistakes and more fatigue.

That doesn’t prove that anyone where you work closes without looking. It says that, with that prize, a falling number **is no longer enough to know** whether the work is getting better.

## What to look at instead

Measures that improve when the work improves:

- how many shifts went over the limit;
- how many recurring causes got fixed;
- in a random sample of closed alerts, how many were correctly closed when looked at again;
- how many real cases had an earlier alert closed without doing anything.

They describe the alert system, not a person. If the last one goes up, the first question is how much load there was that night.

## To decide without help

Fictional case. At a museum they raise the threshold of a noisy rule. Someone writes: “We ran March again: the busiest shift ended up at 2, right on the limit. March’s three real cases keep their alert. One is seen 30 hours later. Done, it works, and since closing time dropped by half, you can tell we now look more carefully.”

Write what still has to be found out and which sentence doesn’t hold up.

## To take with you

- Attention is limited. You measure it shift by shift, because the average hides a bad night.
- You decide by rule: interrupt, look at it in working hours, group, fix or retire. Always with a reason, a person responsible and a date.
- “Closed without doing anything” doesn’t prove the alert was no use.
- You run the month again and look at the load, the real cases and the delay together.
- If you reward closing fast, closing fast stops telling you that someone looked.

> **Source:** that mean time to acknowledge and mean time to resolve are blunt measures and don’t separate incidents by importance, adapted from [On Call Culture](https://github.com/PagerDuty/goingoncall-docs/blob/main/docs/culture.md), “Iteration and Improvement”, by PagerDuty, [Apache 2.0](https://www.apache.org/licenses/LICENSE-2.0). Changes: summary.
>
> **Look only:** the pressure to close tickets, in the introduction to [99% False Positives](https://www.usenix.org/system/files/sec22-alahmadi.pdf), by Alahmadi, Axon and Martinovic, who take it from earlier work. In English, paraphrased. The three checks, the four measures and the museum are our own.
