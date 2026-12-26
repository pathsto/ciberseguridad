---
original: d62b25f018ea
---
# A reference solution

The output is from the lab, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3 and cryptography 51.0.1. If yours says something else, yours is the one that counts: note it down and look for the cause.

## 1. A signature

Passes, doesn’t pass, `False` and passes.

- The 90-minute order doesn’t pass because the signature was for other bytes.
- The two signatures of the same order are different and both pass: each one mixes in a fresh random value.
- “Compuerta” with a capital letter doesn’t pass. To you it says the same; the bytes are different.
- The signature is 3309 bytes long and the order, 39. The size of the signature doesn’t depend on the size of the order.

**What this doesn’t prove:** who Irene is. The program has just created the keys and they aren’t tied to any person.

## 2. The readings (optional)

**NIST.** The private key has to stay secret. M1 is what was signed and M2, what arrived: they may differ, and that’s exactly what’s being checked. The signature alone doesn’t say when it was made. The document is from March 2020, four years before ML-DSA was standardized: it’s good for understanding what a signature promises, not for choosing an algorithm today.

**OWASP.**

| Statement | Outcome | Why |
| --- | --- | --- |
| The agent’s key signed the record | *Independently re-checkable* | Anyone can repeat it with a public key that the contractor doesn’t exclusively control |
| The gate opened, with only the record | *Supplier assertion* | The contractor says so. The signature says who states it, not that it’s true |
| At 10:06 more water went through the meter | *Independently re-checkable*, if another person can review the meter’s records | A device the agent can’t touch recorded it |
| It didn’t open any other | *No information* | The record doesn’t state it: it just doesn’t name another. A missing entry doesn’t prove that nothing happened |

The meter shows that more water went through, and with that it’s reasonable to think that the gate opened. It doesn’t say who opened it.

## 3. Six cases

`ajena` is missing from the list: the key exists and nobody gave it permission.

| Message | Does it pass? Why? | Should it be carried out? |
| --- | --- | --- |
| 1 intact | Passes: same bytes, key on the list, same use | Yes, the first time |
| 2 altered | Doesn’t pass: 90 isn’t 40 | No |
| 3 another key | Doesn’t pass: it says `irene`, and `ajena` signed it | No |
| 4 attached key | Doesn’t pass: the agent uses the one on the list and doesn’t look at the attached one | No |
| 5 another use | Doesn’t pass: Irene signed it as a drill | No |
| 6 repeated | **Passes**: it’s identical to 1 | **No**: 41 has already been carried out |

The row where they disagree is **6**. The signature gives the right answer to what it’s asked. Another question is missing.

**With `--usar-adjunta`**, 4 changes, and passes. Message 3 brings no key, so it’s verified with Irene’s. In 4, whoever put the message together also chose what it’s verified with: that proves nothing about Irene.

**Without Irene on the list**, none pass, not even 1. She didn’t have to return anything, and asking her to wouldn’t be enough: a copy might remain. What gives her key permission is the list.

**The space** stops it passing, even though the order means the same. That’s why the agent verifies the text exactly as it arrived, before reading it or tidying it up.

**What this doesn’t prove:** that messages 2 to 5 are attacks. The result is the same for a mistake.

## 4. Who can forge

With the MAC, the made-up order passes: the agent has the same key as the office. With the signature it doesn’t: the public key verifies and doesn’t sign, and a signature made with another key doesn’t pass with Irene’s.

- **It arrived with a MAC:** the agent can’t show a third party that it was Irene. The office or the agent itself could have made it.
- **It arrived signed:** the agent can show a signature that it couldn’t have forged. It’s still possible that someone else used Irene’s key, because they copied it or because they found her computer open.

**What this doesn’t prove:** that nobody can ever forge a signature. It shows that having the public key isn’t enough to do it with this library. That there’s no other way rests on the public analysis of the algorithm.

## 5. The agent

Of the eleven, the started version fails on four: the one that was signed again, the one that was for another agent and the two expired ones. The other seven depend on the signature, or have to be accepted.

```python
    if orden["para"] != YO:
        return "destino"
    if ahora > orden["vence"]:
        return "vencida"
    if orden["orden"] in usadas:
        return "repetida"
    usadas.append(orden["orden"])
    return "acepta"
```

With step 2 three marks are left; with 3, one; with 4, none. Steps 2, 3 and 4 can go in a different order among themselves: that changes the reason reported when there’s more than one, not what’s rejected. What can’t change is that the signature goes first and that the number is noted down only if the order is accepted.

**If you have a mark left:**

- “la misma orden, que Irene firmó otra vez” (the same order, signed again): `append` is missing, or you saved the signature instead of the number.
- “vencida ayer, a la tarde” (expired yesterday afternoon) or “vence mañana a la mañana” (expires tomorrow morning): you compared the time without the day.
- “una orden de Bruno” (an order from Bruno): you rejected it in the exact minute of `vence`, which still counts. Use `>`, not `>=`.
- “una orden para otro agente” (an order for another agent): you compared with someone else’s name, or with part of your own. Compare with the whole of `YO`.

**A case that passes and would be a problem.** There are several: an order for 4000 minutes, a gate that doesn’t exist, an order signed with Irene’s stolen key. The first two are stopped by a check in the program: a maximum number of minutes, a list of gates. The last one, by taking the key off the list once it’s known.

**If it restarts,** `usadas` is left empty and any order that was already carried out and hasn’t expired yet passes again. It passes until the time in `vence`. It’s fixed by saving the numbers to a file before moving the gate. A short expiry makes the problem smaller and doesn’t remove it.

## 6. The sheet music

**Verdict:**

1. **Unsupported.** No record shows that someone else has her key, and none rules it out. Nor is it needed to explain what happened: Renata herself signed this approval, on Tuesday (B and C), and what was changed was the file (D). Changing the key wouldn’t stop it happening again.
2. **Wrong.** The approval didn’t change by a single byte, and the signature rightly passed (B). What changed was outside what was signed: the approval says `"archivo": "obertura.pdf"`, a name (A).
3. **Correct.** The file was replaced after the review and before printing (C, D, E), and the copies have bars that aren’t in what she reviewed (F).
4. **Wrong.** Its still being in force says that the permission to print “obertura.pdf” hadn’t expired. Renata signed on Tuesday, and the bars appeared on Wednesday.
5. **Wrong.** It would have stopped this print run, done two days later. It doesn’t solve the problem: four people can write in that folder at any time (D), and a change within that hour would pass just the same.

**The cause:** Renata approved a name, and four other people could change the content behind that name.

**The fix:**

- **What’s signed** adds the hash of the reviewed file, for example `"sha256": "9b1c…"`. A hash is a fingerprint of the content: if the file changes, the fingerprint changes.
- **What the agent does** is calculate the hash of the file it’s about to print, compare it with the signed one and reject if they don’t match. It has to print the same bytes it compared, without reading the folder again.

It also works for Renata to leave what’s approved in a folder where only she can write. There the control is no longer the signature, but that folder’s permission.

**How to check it:** with the file Renata reviewed, it prints. With the same file and one bar changed, it’s rejected, even though the approval’s signature passes.

**What can’t be known:** who replaced the file, whether it was a mistake or a correction someone asked for, and whether the twelve bars are right.

The most tempting mistake is 1: there’s a signature and something went wrong, so it looks as if the signature failed or the key was stolen. The record that prevents it is A, read slowly: what it says, letter by letter, that Renata signed.
