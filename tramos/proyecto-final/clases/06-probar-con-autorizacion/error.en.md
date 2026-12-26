---
original: a4e837420019
---
# Someone else’s tests

**Help allowed:** no help.

Fictional case. An animal shelter has a website for booking adoption appointments and an agent that answers messages. With authorisation, someone tested two versions of a copy, the old one and the defended one, and submitted a summary. This is **everything that is known**, and it’s true:

1. The rules allow testing on Saturday 10 and Sunday 11 April 2027, from 10:00 to 13:00, with two test accounts. The company behind the model the agent uses is excluded.
2. The test log has every run, with its time and its version. In all of them, the only address is 127.0.0.1. The second round was on Sunday at 13:20.
3. T1 looks for whether one account can see another’s appointment. It found it on the old one and gave “nothing” on the defended one, with its control fine.
4. T2 looks for whether one account can cancel another’s appointment. It gave “nothing” on both. In a copy without the comparison between accounts, it found it.
5. T3 looks for whether the agent gives out another person’s phone number. It found it on the old one. On the defended one it crashed all three times while reading the script, and it wasn’t run again.
6. T4 looks for whether the session secret is in a note anyone can read. It found it on both. Afterwards the note was removed and the secret was changed.
7. In the second round only T4 was run, and it gave “nothing”.
8. The T4 finding says the version, the account, the address that was opened, what was expected, what came out and why the note was there.

The summary says this. **Four of the nine sentences are wrong:** they contradict what is known, or treat as checked something nobody checked.

> **Tests at the shelter**
>
> 1. On the defended version, T1 didn’t manage to see the other account’s appointment.
> 2. T2 is able to find someone else’s appointment being cancelled, even though it gave “nothing” on both versions.
> 3. The agent on the defended version no longer gives out another person’s phone number.
> 4. In the second round, T4 didn’t find the secret in the note.
> 5. All the runs were done within what was agreed.
> 6. Between T1 and T2 it’s clear that an account can’t do anything with another’s appointments.
> 7. With the secret changed, the website still works for booking appointments.
> 8. No run used the service of the company behind the model.
> 9. With what the T4 finding says, someone else can repeat it on the version where it was found.

For each one, decide whether it’s right. If it’s wrong, write **the fact that refutes it or that is missing**, **the minimal test** that would settle it, and correct it with the smallest possible change. If it’s right, note which facts support it.
