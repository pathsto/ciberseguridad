---
original: a15dfe8223b6
---
# Cut off, recover and tell people

## What gets cut off first

**Containing** is stopping the problem from growing. It has a cost, and it’s worth saying so beforehand: turning off the website stops whoever got in and also the people who are working.

To choose the order, ask yourself three questions:

1. **What did they get in with, and what else does it open?** A password is for signing in. The session that is already open may not depend on it: on some websites it keeps working after the password is changed.
2. **What harm can happen in the next hour?** Reading isn’t the same as deleting.
3. **What is lost, and who authorises it?** Whoever investigates proposes. Stopping someone else’s work is decided by whoever coordinates.

Then you test it. “I changed the password” says what you did. “The earlier session no longer gets in” says what you achieved.

## Recover only what was affected

A backup is any use if it answers yes to two different questions: **is it healthy?** and **is it from before the harm?** Last night’s backup may open perfectly and have inside it the very thing you want to fix.

Even if it’s good, replacing everything deletes the later work. It’s nearly always better to take back only what was changed wrongly, and to record each change. Then you run the everyday tasks, because a fix can break something too.

## A worked example

Fictional case. At a community library, on Tuesday at 18:00 someone used Irma’s account and marked as returned nine books that are still on loan. It’s Wednesday at midday.

| Step | What is decided | What is lost |
| --- | --- | --- |
| 1 | Copy the database and the logs | Ten minutes |
| 2 | Close every session | All four people sign in again |
| 3 | Change Irma’s password and test that the old one doesn’t get in | Irma waits a while |
| 4 | Check the backups: Tuesday night’s is healthy and already has the harm in it; Monday’s is good | - |
| 5 | Set those nine back to “on loan”, and nothing else | If all of Monday’s backup were put back, the 31 loans from Tuesday and Wednesday would be lost |
| 6 | Lend and return a test book | Five minutes |

Step 2 goes before step 3 because the open session is the one doing the harm. The other way round also works, if the two go one straight after the other.

## Who gets told

A notice answers what happened, which data was seen, what the organization did, what the person can do and who they can talk to. Who has to be told and how soon is set by each country’s law. Telling people isn’t always compulsory, and not telling them is also written down, with its reason.

The hard part is what isn’t known. “There is no evidence that your data was seen” sounds reassuring, and if that very log is missing it misleads. Better: “For two hours we didn’t save what was looked at, so we can’t rule it out.”

> **Source:** containing and eradicating, checking the backups and reviewing what was recovered come from RS.MI and RC.RP, in table 3 of [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), from the National Institute of Standards and Technology, public domain in the United States. Changes: summary and our own example.
