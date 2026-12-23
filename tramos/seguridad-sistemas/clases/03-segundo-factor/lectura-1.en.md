---
original: 49de55c425a6
---
# What a code proves

## A code for a panel

Fictional case. At a bird-ringing centre, people catch birds with nets, put a numbered ring on them and let them go. The records are entered in a web panel. Nadia gets in with her password and a second factor: a six-digit code shown by an app on her phone, which changes every 30 seconds.

How does the panel know which code to expect, if the phone tells it nothing? Both do the same calculation. The method is called **TOTP** (*time-based one-time password*) and uses two pieces of data:

- **A shared secret.** The panel created it when Nadia turned on the second factor and passed it to the phone, almost always with a QR code. Both have it.
- **The step number.** It’s how many 30-second periods have passed since the beginning of 1970. It comes from the clock.

With the secret and the step you compute an **HMAC**, a calculation that mixes a key with a message: without the key, nobody gets the same result. Six digits are taken from it. In the practice you’ll see how.

## A worked case

The panel accepts the code for the **current step** and the one for the **previous step**. The previous one is needed because a person takes time to type and the network takes time to deliver. Nadia’s phone showed `482913` from 10:00:00 to 10:00:29. The clocks agree.

| What arrives | At what time | Accepted? | Why |
| --- | --- | --- | --- |
| `482913` | 10:00:12 | Yes | It’s the one for the current step and nobody has used it |
| `482913`, from another computer | 10:00:20 | No | It has already been accepted once |

Now another day, with another code, which the phone showed from 11:00:00 to 11:00:29. Nobody had used it:

| What arrives | At what time | Accepted? | Why |
| --- | --- | --- | --- |
| That code | 11:00:41 | Yes | It’s the one for the previous step |
| The code another phone showed at that same time, unused | 11:01:05 | No | It’s now two steps back |

The standard recommends accepting a single step of delay. A longer window forgives more delays and also gives more time to whoever got hold of someone else’s code. And it forbids accepting the same code twice.

## What has been proved

When the panel accepts a code, it knows one thing: **whoever sent it had the secret, or got hold of the code less than a minute ago.** They may also have guessed it by chance. With six digits there are a million codes, so the panel has to limit failed attempts.

| Statement | Does the code prove it? | Why |
| --- | --- | --- |
| Something that has the secret computed it | Yes, unless someone guesses it by chance | Without the secret it can’t be computed |
| Nadia sent it | No | It’s six digits: they can be read, dictated and typed again |
| Nadia typed it on the real panel | No | The code doesn’t say where it was typed |

The last row is the important one in this class. Nothing in `482913` says “this is for the ringing panel”.

## What the panel stores

To do the calculation, the panel needs each person’s secret. Whoever copies that list can compute the codes of every account. That’s why you have to limit which people and which programs can read it.

Before the check, cover the tables and say from memory what an accepted code proves and what it doesn’t.

> **Source:** the step calculation, the recommendation to accept at most one step of delay, the risk of a longer window and the ban on accepting a code twice, from §§4.2 and 5.2 of [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), by M’Raihi, Machani, Pei and Rydell. That attempts have to be limited and stored keys protected, from §§3.1.4.2 and 3.2.2 of [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), by NIST, the United States standards agency. Both are only linked. The case, the codes and the times are made up.
