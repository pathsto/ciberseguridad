---
original: 9bbed01b5a09
---
# What to do with a difference, and what doesn’t show

To compare with your table from reading 2: the `remera` keys and the held packages are “the same”, because it was possible to look and there was nothing there, as decided. The log one is “I couldn’t check”: the silence doesn’t say the service wrote nothing.

## One question for each difference

Does it **contradict a written decision**?

- **Yes.** Repair the machine. Don’t change the baseline so it stops warning you.
- **No: it falls within what was left open.** There’s nothing to repair. Update the baseline, with the date and the reason, or change it back. Both are valid.
- **There’s no decision about that.** One is missing. Make it, write it down, and only then do you know whether anything needs repairing.

What decides is the text of the decision, not how odd it looks. A different shell catches the eye and may break nothing. One extra word in a sudo rule is easy to miss and may break it.

## Repairing without wiping the trail

1. **Save the report** before touching anything. It’s the picture of what was there.
2. **Find out who and when**, if it matters: the system log says which account, and only so far.
3. **Repair one at a time**, in the right place. If it’s urgent, first whatever opens a way in.
4. **Test both sides**: what shouldn’t be possible no longer is; what should be possible still is.
5. **Run everything again**, not just that row. A repair can move something else.

## What a clean report doesn’t say

A report with no differences says the rows that were looked at are as decided, at the moment they were looked at. This is left out:

- **What isn’t in any row.** If nobody looks at a program’s permissions, a change there doesn’t show up.
- **What’s written in one place and running in another.** A service’s unit file may be corrected while the process is still the old one.
- **What happened between two reviews** and was undone.
- **What someone with root changed**, if they also changed the list or the script. With root, the comparison can be made to come out right.

For the last point, the Debian handbook suggests keeping the reference data on read-only media. A copy on another machine is useful too: the list is compared before it’s used.

There are tools that cover other parts. `dpkg --verify` compares files with the checksums of the package that installed them, and AIDE keeps a fingerprint of each file and warns which ones changed. They find things your script doesn’t look at. They don’t know what you decided: you supply that.

## To decide without help

Fictional case. An amateur radio club has a machine with four decisions: Odilia and Fermín log in, each with one key; the `antena` service runs with its own account; the logs are kept for 60 days. Today’s report, made with `sudo`, shows two differences: Fermín’s key has another comment at the end, and there’s a new key in Odilia’s account. The logs are at 60 days, and `antena` is the same. Someone suggests: “Let’s add the new key to the list, so it doesn’t bother us next month.” Before the check, write what you’d do with each difference, in what order, and what piece of information you’re missing. The reading doesn’t solve it.

## To take away

- What’s expected is written from the decisions, not by copying what’s there.
- There are three answers: the same, different and I couldn’t check. The third is never rounded up to “fine”.
- A difference is repaired if it breaks a decision. The baseline isn’t changed to keep it quiet.
- A clean report speaks about what was looked at, at that moment. Write down what it doesn’t look at too.

> **Source:** that an unexpected change is worth investigating, the limits of `dpkg --verify` and of a database kept on the same machine, and the copy on read-only media, adapted from §14.3.4 of [The Debian Administrator’s Handbook](https://debian-handbook.info/browse/en-US/stable/sect.supervision.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/); changes: summary in our own words. The order for repairing and the cases are our own. That the process can go on with the previous configuration we tested in this class’s lab, on Debian 13.
