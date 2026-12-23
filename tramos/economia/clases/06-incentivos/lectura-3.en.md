---
original: bf44f8f8cafc
---
# A second measure that looks at what’s missing (8 min)

Rewarding harm avoided seems to solve everything. But someone has to write down how much harm each case avoids. If the same person who gets the bonus writes it down, all it takes is a bigger number.

**Almost every rewarded measure leaves some way to look good without helping.** In this class we call it gaming the measure. It’s worth looking for it before someone else finds it.

## Where to look for the gaming

There are four places to look:

- **Choosing.** The cases that count get done and the ones that matter are left. That’s what happened in the previous reading.
- **Closing without resolving.** The case shows as closed and the problem is still there.
- **Splitting.** One job is written down as two.
- **Changing the record.** More harm, fewer minutes or another category is written down, or what goes wrong is taken off the list.

In the last three, the day is the same or worse and the number goes up. That’s why looking at the number isn’t enough.

## The second measure

A **second measure** is useful if it **gets worse when someone games the first one**. It doesn’t have to be complicated:

| What is rewarded | How it’s gamed | Second measure |
| --- | --- | --- |
| Cases closed | Closing without resolving | How many are reopened |
| Cases closed | Choosing the easy ones | The most serious case still open |
| Harm avoided, as written down by whoever handles it | Writing down too much | The harm estimated by another area, with no bonus, on a sample |

One that looks at the same thing doesn’t help. If the number of cases closed per day is rewarded, adding the number per week shows nothing new.

**Who writes it down** matters too. It’s better if it’s someone with no bonus, or a record that makes itself. And there’s no need to add ten measures. Each one takes work, and watching people too closely can anger those who work well and end in worse work.

## Two teams with opposing goals

Sometimes nobody is gaming anything: there are two rules that clash. In a chapter of *Site Reliability Engineering*, people from Google describe a case like that. The team that develops is evaluated on how fast it ships changes. The one that looks after the service, on it not going down. One pushes to change a lot; the other, to change little. Both do well what is asked of them.

What they did was agree on a shared number, the **error budget**: how much the service may fail in a quarter. The monitoring system measures it, not one of the teams. While there’s budget left, changes are shipped. If it’s used up, they stop. Now it suits both to look after it, and the discussion no longer depends on who insists the most.

## A case to decide

**Fictional case.** A radio archive hires a company to back up its 20 systems. It pays more if the **percentage of backups that finish without errors** is high. In May, out of 20 backups per night, 18 finish without errors. In June, the company takes the two systems that always fail off the list.

Work out on your sheet the percentage for May and for June. Did anything improve for the archive? Which second measure would show it?

The answers are in the check.

## Takeaways

- Ask what the cheapest way to raise the number is. That’s what you should expect.
- Next to each measure, write down what’s left unattended.
- The second measure has to get worse when someone games the first, and it’s better if someone with no bonus writes it down.
- If the rule makes a behaviour pay off, changing the person doesn’t change what pays off.

> **Reference only:** the case of the two teams is from “Motivation for Error Budgets”, in chapter 3 of [Site Reliability Engineering](https://sre.google/sre-book/embracing-risk/), by Marc Alvidrez and Mark Roth. That watching too closely can backfire is stated in section 6.10 of [The Economy 1.0](https://books.core-econ.org/the-economy-v1/book/text/06.html#610-principals-and-agents-interactions-under-incomplete-contracts), by the CORE Econ team. The four places to look, the table and the radio archive are our own.
