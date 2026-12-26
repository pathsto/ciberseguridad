---
original: fb5c5d623c9b
---
# A reference solution

The output is from the lab, run on macOS with Python 3.12.16 and cryptography 51.0.1. If yours says something else, yours counts: write it down and look for the cause.

## 1. Do the calculation by hand

**The reading (optional).**

1. p, g and the two public keys travel in view. The two kept numbers and the secret are never sent.
2. One of the two kept numbers. With either of them and the other party's public key, the secret can be calculated. Finding it is the discrete logarithm problem.
3. They can agree on a secret with each party and pass the messages from one side to the other, reading them. The exchange is missing a check of who each one is.
4. I wouldn't use 200. A 240-digit case has already been solved, which is harder than a 200-digit one of the same kind. The figure on the Spanish page is out of date. That nobody has published a 600-digit one doesn't prove it's impossible, but the recommendation leaves a wide margin.

**The calculation.**

- The base sends 2⁷ mod 37 = 128 mod 37 = **17**. The boat sends 2¹⁰ mod 37 = 1024 mod 37 = **25**.
- As the base, 25⁷ mod 37: 25² → 33; 25⁴ → 33² = 1089 → 16; 25⁶ → 16 · 33 = 528 → 10; 25⁷ → 10 · 25 = 250 → **28**.
- As the boat, 17¹⁰ mod 37: 17² = 289 → 30; 17⁴ → 900 → 12; 17⁸ → 144 → 33; 17¹⁰ → 33 · 30 = 990 → **28**.

**Listening.** The remainders of the powers of 2 are 2, 4, 8, 16, 32, 27, 17, 34, **31**. The base was keeping **9**. The secret is 23⁹ mod 37: 23² = 529 → 11; 23⁴ → 121 → 10; 23⁸ → 100 → 26; 23⁹ → 26 · 23 = 598 → **6**.

Nine values were enough. In the worst case it's 36, from 1 to 36. Looking for the boat's number, which turns up in place 15, is fine too: 31¹⁵ mod 37 gives the same 6.

**What this doesn't prove:** that there's a shortcut for large numbers. You found the number because the list was short.

## 2. Let the computer try (optional)

`numeros.py 37 2 9 15` shows 31, 23 and the secret 6 on both sides. The 15 comes from continuing the list up to 23.

`buscar` receives p, g and the base's public key: everything that's in view. The kept numbers aren't there. At most p − 1 values have to be tried: close to ten thousand, a million and a hundred million, or somewhat fewer depending on the prime.

The attempt changes because the kept number is chosen at random: it can turn up at the beginning or at the end. On average half of them have to be gone through.

**The speed.** In an 8-digit run, 26,482,805 attempts in 0.7384 seconds are about 36 million per second. For 10³⁰ values:

- 10³⁰ / 36,000,000 ≈ 2.8 · 10²² seconds;
- a year has about 31.5 million seconds: that's close to 9 · 10¹⁴ years, some 900 trillion.

Your number may be ten times smaller or larger, and the conclusion is the same.

**To whoever proposes 30 digits:** the calculation is right and the conclusion isn't. It measures how long **this** method takes, and there are much better ones: with one of them a 240-digit prime was solved. The size is chosen by the best known attack, not by the one I thought of trying.

## 3. A secret with ML-KEM-768

The base generates the two keys and publishes one. The boat creates the secret when it encapsulates. There's only one public key. `alterar` receives the encapsulated secret and what to change: no key.

Between two runs the secret changes, and the sizes don't: 1184 and 1088 bytes. In each one, both parties end up with the same secret.

**With one byte changed,** there's no error. The boat's secret had already been created, so the change doesn't touch it. The base gets another one. The first message is rejected with `InvalidTag`. It makes no difference whether the byte is the first or the last.

**With the last byte lost,** `decapsulate` gives a `ValueError`. The size is public and can be checked without looking at the content.

**The program that notes “secret agreed”** should wait until it opens a message encrypted with the key that comes from that secret. Only then does it know that the other side has the same one. It still doesn't know who is on the other side.

**What this doesn't prove:** that ML-KEM is secure. It shows how the library behaves. Confidence in the algorithm comes from the many people who analyzed it before it became a standard and who go on analyzing it.

## 4. The relay in the middle

The three lines:

```python
def acordar(mi_numero, recibida):
    return pow(recibida, mi_numero, P)

def camino(clave):
    return publica(NUMERO_REPETIDORA)

def misma_clave(dictada, recibida):
    return dictada == huella(recibida)
```

`recibida ** mi_numero % P` is fine too: it gives the same and takes longer.

| | Same secret? | Does the relay have the base's? | And the boat's? | Same key? |
| --- | --- | --- | --- | --- |
| Without replacement | True | False | False | True both times |
| With replacement | False | True | True | False both times |

**Whom each party agreed with:** both, with the relay. Neither notices by looking at its secret: it's a number like any other. They'd know they're different if they compared them, but for that they'd have to say them.

**Why it answered `True`:** the function wasn't looking at anything. A check that has never been seen to fail may not be checking.

**The fingerprint over the same radio (point 7).** The relay replaces the dictated fingerprint with that of its own key. `misma_clave` compares two things that came from the relay and answers `True`. The function is fine; what fails is the channel.

**With ML-KEM (point 8).** The boat compares the fingerprint of the base's key. There's no public key from the boat to compare. The base is left not knowing who encapsulated: it would take something else, such as a signature from the boat.

**What this doesn't prove:** that a 16-character fingerprint is enough. Here it's short so that it can be read. In a real system you use the one the program shows, in full.

### If the checker says “REVISAR”

- **acordar:** check what you raise to what. The key that arrived is what gets raised, not `G`.
- **camino:** it has to return a public key, not the kept number, and in both directions.
- **misma_clave:** the two things you compare have to be fingerprints. If it passes one test and not the other, it probably always answers the same or looks at only one part.

## 5. The oyster farm

**Verdict:**

1. **Wrong.** The fingerprints end differently (B), so the buoy used another key. The sheet says “the beginning matches” (E): only one part was looked at.
2. **Wrong.** It's the most tempting one. The buoy didn't encapsulate for the main office's key (B), so the main office couldn't open what the buoy sent. Yet 40 readings opened for it, and the 4 that were compared carry the same data (D). For that, someone had to open them in the middle and encrypt them again with another secret. Their opening wasn't enough to know it: 40 made-up readings would open too. What shows it is that the data matches.
3. **Unsupported.** It could have been that company, someone who got into its equipment or another signal that arrived before the main office's. The records show that there was someone in the middle, not who.
4. **Wrong.** The buoy uses the first key it receives (A). An ML-KEM-1024 key gets replaced just the same.
5. **Correct.** The full fingerprints differ (B): the comparison would have failed.

**The 40 readings** have to be treated as read. The 36 nobody compared, also as possibly changed: whoever opened them could have written something else before encrypting them again. Changing the key now doesn't fix them.

**Two changes to start with:**

| Change | Test that fails today |
| --- | --- |
| Have the buoy carry the main office's full fingerprint, loaded on land, and not encapsulate if it doesn't match | Offer it another public key: it has to refuse, and today it accepts it |
| Have the check compare the whole fingerprint, and have the program do it, not a person by eye | Give it a fingerprint that changes only in the second-to-last character: it has to reject it, and today the sheet passes it |

It's also fine to start by switching off or reinstalling buoy 6, if you explain that the first thing is to stop what's happening. Another alternative to the first change is loading the whole public key. To test either change, also check that with the true key the buoy does work.

**What the main office would still not know:** who encapsulated. Anyone can do it with its public key. To know it was buoy 6, the buoy has to prove who it is, for example by signing.
