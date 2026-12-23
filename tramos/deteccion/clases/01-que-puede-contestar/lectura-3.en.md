---
original: 304c6cf087ff
---
# When it arrived, how many times and what the signal doesn’t prove (7 min)

## Two times on each line

A log travels: it’s written on one machine and stored somewhere else. That’s why it helps to have two times:

- **`hora`**: when the event happened, according to the machine that recorded it.
- **`hora_llegada`** (arrival time): when it was stored in the place where you’re going to search.

The difference is the **delay**. Seconds is normal. If a machine loses its connection, it keeps its lines and sends them together later.

**Fictional case.** A rowing club’s laptop loses its internet connection on Saturday at 15:00. On Sunday at 10:00 it comes back and sends everything. On Saturday night someone searches, finds neither signals nor events from 15:00 on, and writes “no data”. They were right. On Sunday, the same search finds six sign-ins.

Today’s gap may be filled tomorrow. That’s why an answer also carries **when the search was made**.

## Lines that arrive twice

When a connection is cut in the middle of a delivery, the machine may send the same batch again. That leaves identical lines, with the same `hora` and a different `hora_llegada`. If you count them all, you inflate the result.

But two identical lines can also be two events in the same second. You don’t delete either: you mark the second and look for a clue. With one signal per hour there’s a very good one:

| What is repeated in that hour | Most reasonable reading |
| --- | --- |
| All the lines, **the signal too** | The batch was sent again: there’s only one signal per hour, so two aren’t two events |
| A single line, and the signal is there once | It stays in doubt: they may be two identical events |

In the first case each line is counted once, and you say so. In the second you count one and note the other as doubtful.

## What the signal doesn’t prove

The signal proves that the program that sends the logs was working at that moment, and that its line arrived. It doesn’t prove:

- **that everything gets recorded.** If nobody configured the log to keep the reads of a file, there’s a signal and the reads aren’t there;
- **that the whole hour is complete.** One signal per hour may miss a ten-minute cut;
- **that nobody deleted a line.** Whoever controls the machine can tamper with what gets recorded there.

That’s why the phrase is “no events were **recorded**” and not “nothing happened”.

## Your turn

**Fictional case.** A vet’s clinic asks: “Did anyone open the medicine cabinet last night between 00:00 and 04:00?”. The lock records each opening, with the card used. There are four signals, at 00, 01, 02 and 03. There are no openings. The last line arrived with an eight-second delay.

Decide on the answer and write it in one sentence, with its reason and with something it doesn’t show. You’ll need it in the check.

> **Reference only:** that the time of the event may differ from the time of logging is in “Event attributes”, in the [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Paraphrase; the cases are our own.

## Takeaways

- Before searching, look at four things: the field, the machines, the period and the arrival.
- With a signal and no events, no events were recorded. With no signal, there is no data.
- What’s missing doesn’t show up by itself: you have to compare with the list of what should be there.
- An answer says which part it covers, which count supports it and when the search was made.
