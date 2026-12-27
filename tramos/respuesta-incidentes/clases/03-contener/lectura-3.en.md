---
original: 1e31ac11ab7e
---
# Who decides, and until when (8 min)

Choosing the right measure is half of it. The other half is that someone can decide it in time, and that it doesn't stay in place for ever.

## You ask for permission beforehand

NIST says containing is easier and faster if there are already written criteria and procedures. In a small organisation one sheet is enough:

- who authorises each measure;
- who decides if that person doesn't answer, and after how many minutes;
- what can be done **without asking**.

At Radio Comunitaria Totoral, an invented organisation, Marta authorises cuts. If she doesn't answer within 10 minutes, whoever leads decides. And Marta left in writing that Iván can pause the agent without asking. Pausing costs little and is easy to undo: that is why it is authorised beforehand.

Nobody decides alone about their own account. **Waiting for permission is also letting the damage go on.**

## Every measure is temporary

NIST asks you to think about how long each one is going to last. It gives three examples: an emergency workaround removed within hours, one removed within two weeks and a permanent solution.

That is why each measure carries a **review time**. At that time you answer:

1. Did it stop the damage? You look at the damage, not at the order. Someone saying “I've cut it” doesn't prove it.
2. Who did it leave halted, and how do they work in the meantime?
3. Is it still needed? If it is, you set another time.

Without that time, one of two things happens: the cut stays for months, or someone lifts it because it is a nuisance, with the program still inside. **Stopped isn't solved.** If the program is still running and the cut is lifted, the damage comes back.

## How it is written down

It goes in the **incident log**, the list of what was found out, decided and done. Its columns keep their Spanish names: number, time it happened, time it was noted, who, type, what, reason, evidence and which entry it corrects:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
4,2027-03-02T13:05:00Z,2027-03-02T13:06:00Z,olivia,decision,Suspend the account ventas. Review at 14:00,"It is changing prices, and the session's address is already noted",screenshot-3,
5,2027-03-02T13:20:00Z,2027-03-02T13:21:00Z,olivia,hecho,No new prices changed since 13:05,,price log,
```

Entry 4 says who, what, why and until when. Entry 5, a fact (`hecho`), says that someone **looked** to see whether it had stopped. Times are in UTC, the reference time that is the same everywhere; that is why they end in `Z`. The last column is for the number of the entry being corrected.

## What was lost is written down too

After cutting, each question ends up in one of three states:

- **answered**, because you collected it or there is another copy;
- **pending**: the trace is still there, not collected;
- **lost**: nobody will be able to answer it any more.

The third one is noted with its reason. “We don't know where the copy was going, because it was cut before we looked” is an honest sentence. “The copy didn't go anywhere” is made up.

## To decide without help

**Fictional case.** In a club, the membership fees server is sending the list of members, with their phone numbers, over the internet. The treasurer, who authorises cuts, hasn't answered for 15 minutes; the club's sheet says that after 10 whoever leads decides. Three people take payments on that server, over the club's network. Write on your sheet which measure you take, who decides it, what is lost and at what time you review it. The answer is at the end of the practice solution.

## To take away

- Six questions per measure: what it stops, what goes on, what is lost, who it halts, who authorises it and how it is undone.
- If the damage goes on and can't be repaired, you stop it first. If it can be repaired or is over, there is time to collect.
- The measure that cuts the damage's path is enough; it needn't be the biggest.
- Every measure has a review time, and everything lost has its reason in writing.

> **Source:** that having written criteria makes containing faster, and the three durations, from RS.MI in [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) by NIST, public domain in the United States. Changes: paraphrase. The permissions sheet, the review questions, the three states and the examples are our own.
