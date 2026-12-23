---
original: edca6315d078
---
# A reference solution

The output is the lab’s, run by its `probar.sh` on Ubuntu 24.04 with Python 3.12.3 and cryptography 51.0.1. If yours says something else, yours counts: note it down and look for the cause.

## 1. The dates

**Statement.** It asks for the move to post-quantum cryptography to be sped up, starting with what’s most critical, and for a new evaluation of how much longer today’s algorithms will be enough. It announces a more aggressive timeline. It gives no dates: it says “will soon release”.

**News.** On December 23, 2026 there was no timeline later than IR 8547. If you found one, yours counts.

**IR 8547.**

- Whoever owns the data (the *data owner*) decides, after examining the risk.
- They don’t have other dates. The *Parameters* column says “112 bits” or more, and all four fit there. A bigger number doesn’t make it post-quantum.
- Yes: the federal systems of highest value or impact, and others with highly sensitive data. For agreeing on keys, by December 31, 2030; for signing, by December 31, 2031.
- AES doesn’t appear in either. It’s further on, in table 6, with no date for leaving it.

**CSWP 39.** The **choice** of algorithm has to be protected. Otherwise, an attacker influences it so that a weak one is chosen, even though both sides have a better one.

## 2. The inventory

| | Decision | The fact that decides it | Date and owner |
| --- | --- | --- | --- |
| A | **Replace** X25519 **now**. AES-256-GCM is noted and left | Pre-quantum public key; coordinates secret until 2045 | Before the field season starts, in February. Ramiro |
| B | **Note and leave** | There’s no public key: the key is on a piece of paper | — |
| C | **Plan** | Ed25519 is pre-quantum and signs public data | Before the 2028 field season. Delfina |
| D | **Note and leave** | The key is already agreed with ML-KEM. Even if it weren’t, the data is deleted after 30 days | — |
| E | **Plan** | ECDSA signs, it hides nothing | February, when the tablets are at the base. Ramiro |
| F | **Plan** | ECDH is pre-quantum, and the secret ends in April 2027 | After the field season, or earlier if it comes with the change to A. Ramiro |
| G | **Note and leave** | HMAC isn’t public key | — |
| H | **Note and leave** | SHA-256 isn’t public key | — |
| I | **Find out** | The photos show places that are secret until 2045 and nobody knows what they’re encrypted with | This week. Ramiro. Until it’s known, send no photos that way |

Your dates may be different. They’re good if they say what they depend on and if none waits until 2030 for no reason. In D and in A you may have split the two uses into two lines: that’s better.

**The two with AES-256** are A and B. In B the key doesn’t travel and there’s no public key to break. In A, whoever records the connection can get the key if they break X25519. The AES is the same; what changes is how the key gets there.

**What changing A doesn’t fix:** whatever someone has recorded until today is still protected only with X25519. It’s worth writing down which places travelled that way.

**When to look again** at what’s noted: on a fixed date, every year for example, and when something new is published. G has one more reason: when the equipment is changed, the new one shouldn’t use HMAC-MD5. Noting and leaving doesn’t mean “it’s fine forever”.

**The most likely mistakes:** putting C or E under “replace now” because they last a long time. They do last, and that’s why they’re worth planning early; but a signature doesn’t hold a secret that can be opened later. And deciding I without the information.

## 3. Who says it

| | The source… | Words that show it |
| --- | --- | --- |
| 1 | **States** what it’s going to do | *will soon release a revised and more aggressive deprecation timeline* |
| 2 | **Doesn’t say it** | It asks for a record of, among others, *elliptic curves other than P-384 or P-521*. P-256 is included, but it doesn’t explain the reason |
| 3 | **Infers** it | *likely broken or significantly weaker*; before that he says he’s *reading between the lines* |
| 4 | **Recommends** it | *Retire P-256 now*. It says it **treats** it as broken (*treats P-256 … as broken*): it’s its policy |
| 5 | **States** it | *found weaknesses in some of the cryptography that protects the internet*. They don’t publish the methods, so nobody outside can check it with that text |
| 6 | **Doesn’t say it** | It names no algorithm |

**In the inventory.** OWASP asks for P-256 to be retired now (E and F) and deprecates X25519 and Ed25519 used on their own (A and C). It binds nobody by itself. The NSA advisory asks for those algorithms to be recorded, and it’s addressed to the United States’ national security systems, its Department of War and the companies that supply it. Neither binds the team. A good reason for bringing E forward is that the tablets come through the base in February: the change costs little that day and a lot afterwards.

**Two sentences for the team.** For example: “OWASP asks for P-256 to be dropped now, the NSA asks for a record of where it’s used, and Anthropic and OpenAI say they found weaknesses in some of the internet’s cryptography, without saying which”. “None of the sources we read shows how to break P-256, and none of them assures us that it’s still secure.”

## 4. The receiver decides

**As supplied,** it accepts messages 1, 2 and 3 with both lists. With `--solo-2` nothing changes, because `recibir` never looks at `permitidas`. The list is written down and nobody uses it.

- 4 doesn’t pass: an Ed25519 signature is no good as an ML-DSA signature.
- 5 doesn’t pass for the same reason, the other way round.
- 6 doesn’t pass: `firma_pasa` doesn’t know version 3.

**Step 1:**

```python
    if ficha["version"] not in permitidas:
        return "version"
```

With `{1, 2}`, 1, 2 and 3 still get in. With `{2}` only 1 gets in; 2 and 3 are rejected because of the version. 5 and 6 may say “version” or “firma” depending on what you look at first: both things are wrong in them.

**2 and 3** can’t be told apart. Both carry a version 1 signature that passes, and that’s the problem: if anyone can forge it, its passing doesn’t separate the real record from the false one. The day version 1 is removed, the old tablet is rejected too. It has to be updated first.

**If you had a mark left** in `check.py`:

- “una v2 con la firma en orden, con solo la 1 permitida” (a v2 with a good signature, with only 1 allowed): you compared with a fixed number instead of looking at `permitidas`.
- “una v1, con las dos permitidas” (a v1, with both allowed): you always reject 1, and it’s still needed during the change.

**What this doesn’t prove:** that someone can forge Ed25519 signatures today. We assumed that, with the test key.

## 5. The old archive

As supplied, record 4 doesn’t pass in version 1 and **passes in version 2**. The program put a new, valid signature on a text someone had changed. Whoever looks only at the new archive sees five records in order.

```python
    if not firma_pasa(ficha, publicas):
        return None
```

**Record 4** is set aside and compared with other evidence: the field notebook, a photo, an earlier copy. In the lab, someone changed “capa 5” (layer 5) to “capa 2”. The signature doesn’t say which is the right one or whether it was on purpose. If the notebook clears it up, Delfina can sign a new record with the right information.

**Until when it works:** while nobody else can forge version 1 signatures. After that, a false record would pass the check and come out converted. You’d need something that doesn’t depend on that signature, for example a list of the records’ hashes made earlier and kept out of reach of whoever might change them.

**What this doesn’t prove:** that the four converted records tell the truth about the find. They say the same as what was signed.

## 6. The perfumery

**Verdict:**

1. **Wrong.** The rule doesn’t look at size. RSA is pre-quantum public key and it protects something that has to last until 2040 (A). It’s “replace now”.
2. **Wrong.** Three travelled in version 1 (D).
3. **Unsupported.** No record shows that someone copied them, and none rules it out. You decide as if it could have happened, because a copy like that leaves no trace in these logs. But you don’t write that it did.
4. **Wrong.** The laboratory’s list is looked at when the file **has already arrived**. The laptop would carry on sending version 1 (C): the next formula would travel with RSA and only then be rejected. The rejection warns you; it doesn’t undo the journey.
5. **Correct.** HMAC-MD5 isn’t public key (G). With the usual proviso: new equipment shouldn’t use it.
6. **Wrong.** NIST’s standards bind United States federal agencies, and no law or contract requires them of the perfumery. The orders are still planned: it’s pre-quantum public key (F). And OWASP asks for P-256 to be retired now, as a recommendation.

**First** comes the workshop laptop: update it, or stop sending formulas from there today. The secret is lost on the journey, so it’s fixed at the sender.

**The order:** the laboratory already understands version 2; the laptop is updated; you check that no other machine is still sending 1; the 1 is removed from the laboratory’s list, with a date and in Violeta’s name. And you write down which three formulas travelled with RSA.

**How it’s checked:** a test file, with no real formula, is sent from the laptop, and the log has to say “version 2”. Then a test one is sent in version 1 and the laboratory has to reject it because of the version.

**What can’t be known:** whether someone copied the three formulas, or what happened with the ones sent before December 1, which the records don’t cover.

The most tempting mistake is 4. With the records of the finds, closing version 1 at the receiver was enough to stop a false one. Here what’s being protected is a secret, and the receiver comes too late.
