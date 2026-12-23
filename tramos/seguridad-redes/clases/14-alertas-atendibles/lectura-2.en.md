---
original: b1bb65ed9e4b
---
# The card: so that someone else can carry on (8 min)

Whoever handles an alert is often not the person who wrote the rule. It may be someone on another shift, or you in six months’ time. The **card** is a short sheet that saves them from guessing. It has eight parts, after the alert number:

| Part | What it answers | You can tell it’s missing when it says |
| --- | --- | --- |
| Observed | What the records show, since what time and how much | “Suspicious activity” |
| Unknown | Which part of the story isn’t in any file | “Nothing” |
| Host | Which one it is and what it’s for | “A server” |
| Owner | Who answers for that host | “IT”, if six people work there |
| Records | Which lines to look at, by their identifier | “The server logs” |
| First step | What gets done first and how it’s undone | “Investigate” |
| Close | What has to be seen to call it finished | “When it’s back to normal” |
| Escalate | Who gets called and what has to happen | “If it gets worse” |

**Escalating** is bringing in someone with more resources, or with permission to decide something you can’t.

## It has to be possible to undo the first step

At the start you know little, and it’s easy to get it wrong. That’s why the first step is one that stops or finds out something **and can be reversed**. Blocking traffic between two hosts is undone by removing the rule. Reinstalling a computer isn’t: it wipes the disk and, with it, the records that explained what happened.

“It can be undone” doesn’t mean “it costs nothing”. Cutting a connection can stop someone’s work. The card says what gets interrupted.

## An example to complete

**Fictional case.** It’s alert 2 from the umbrella factory:

> - **Observed:** between 17:05 and 17:14, 60 failed attempts with the `ventas` account on `pedidos`, from `198.51.100.9`. At 17:14:20, one got in (line S61). From then on, one invoice per second (S62 to S410).
> - **Unknown:** who is using that session and how they got the password.
> - **Host:** `pedidos`, which keeps orders and invoices.
> - **Owner:** Amparo, extension 14.
> - **Records:** S01 to S410 of `sesiones.csv`.
> - **First step:** suspend the `ventas` account and end its session. It’s undone by activating it again. In the meantime, nobody enters orders with that account.
> - **Close:** …
> - **Escalate:** to Berta, from management, if the downloads go on with the account suspended or if Amparo confirms that the session doesn’t belong to anyone at the factory.

“Close” is missing. Before going on, write a version. It has to name **something you can go and look at**, not a feeling. “When everything is calm” leaves the decision to the reader’s mood.

A quick test for any part: read it as if you hadn’t been there. If you ask yourself “which one?”, “who?” or “how much is a lot?”, a piece of data is still missing.

> **Source:** tracking the status of each incident, with its summary and the next steps, and the difference between adding resources and going up a level come from [SP 800-61r3](https://doi.org/10.6028/NIST.SP.800-61r3), RS.MA, R3, and RS.MA-04, by NIST, public domain in the United States. Changes: summary. Here we use “escalate” for both things. The parts of the card and the case are our own.
>
> **For reference only:** [99% False Positives](https://www.usenix.org/system/files/sec22-alahmadi.pdf), §7.3, by Bushra A. Alahmadi and colleagues, in English. In their interviews, analysts say that alerts lack context: what a host is used for, where it is and whose it is. Paraphrased.
