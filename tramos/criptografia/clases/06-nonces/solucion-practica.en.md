---
original: e911ef77eae8
---
# A reference solution

The outputs are from the lab, run on 23 December 2026 on macOS with Python 3.12.8 and cryptography 51.0.1. Those of `contar.py` are random: yours will be different.

## 1. Read the standards (optional)

1. Distinct for a given key: “*for any fixed value of the key*”. With another key, a nonce can be used again.
2. A format with a field that differs for each machine: “*a field that is distinct for each one of the devices*”.
3. The next nonce is saved, and confirmation that it was stored is awaited before encrypting. To avoid waiting each time, the RFC proposes storing a number several places ahead.
4. The confidentiality of the two messages that share a nonce, and all the authenticity and integrity that key provides. The second kind of damage is wider.
5. No: “*it is acceptable to input the same nonce value multiple times to the decryption operation*”. What can't be repeated is encrypting.
6. 2^32 uses of the encryption function with a key. They're counted among all the machines: “*all instances of the authenticated encryption function with the given key*”.

## 2. Read a message without the key

The ten `00`s at the start mean that both messages begin with the same ten letters. The known one begins with `puesto 3: `, so the secret one does too. You know that without completing anything.

**By hand:** `0001 1110` with `0111 0000` gives `0110 1110`, which is **n**.

**The function:**

```python
return combinar(combinar(cifrado_1, cifrado_2), conocido)
```

The order doesn't matter. It's also fine to take out the sequence first, with `combinar(cifrado_1, conocido)`, and combine it with the second ciphertext.

```text
aviso conocido:      puesto 3: prueba de la tarde, todo en orden, sigo
aviso recuperado:    puesto 3: nido en la pared norte, hay 4 huevos
```

The secret message says “station 3: nest on the north wall, there are 4 eggs”. The checker ends with “Todo pasa”.

| Capture | What can be read | Why |
| --- | --- | --- |
| `corto.txt` | `puesto 8: vi a dos person` (“station 8: I saw two peop…”) | The known one has 25 letters. After that there's nothing to take the sequence out with |
| `nuevo.txt` | Nothing: loose signs | The sequences are different and don't cancel out. There are no `00`s at the start either |
| `gcm.txt` | `puesto 6: cambio el nido, ahora esta en el p` (“station 6: the nest changed, now it's on the b…”) | AES-GCM encrypts with a variant of CTR. The tag hides nothing |

**With your messages (optional),** the whole secret can be read if the known one is the same length or longer. A letter with an accent takes up two bytes. With `avisos.py gcm`, if the known one is longer, loose signs may appear at the end: they're the tags, which have no text to recover.

The office gets no error. It could find out if it keeps the nonces it receives and looks for repeats. That warns late: the messages have already gone out.

**What this doesn't prove:** that a message with a nonce that wasn't repeated can be read, or that AES is broken. Nor did we see forgery in AES-GCM: we know that from the standards.

## 3. Count until the first repeat (optional)

The calculation is 1.25 x 256 = 320. If your first prediction was half of 65,536, that's the most common one: it's thinking of **a given one** repeating, not of any pair.

```text
nonces posibles: 65536
corrida  1: se repitió en el mensaje 209
corrida  2: se repitió en el mensaje 232
corrida  3: se repitió en el mensaje 152
corrida  4: se repitió en el mensaje 395
corrida  5: se repitió en el mensaje 828
corrida  6: se repitió en el mensaje 303
corrida  7: se repitió en el mensaje 414
corrida  8: se repitió en el mensaje 258
corrida  9: se repitió en el mensaje 160
corrida 10: se repitió en el mensaje 169
en 10 corridas: la más corta, 152; la más larga, 828
promedio: 312
```

With a single run you could conclude 152 or 828. In a thousand runs, the average was 319; the shortest repeated at message 3 and the longest at 942.

With 24 bits, 1.25 x 4,096 = 5,120 is expected. Ten runs gave an average of 5,559. It's multiplied by 16, the root of 256, because pairs grow much faster than messages. With ten runs, an average between 3,500 and 7,000 is normal.

**The NIST limit:** 4,294,967,296 / 500 is about 8.6 million days, more than 23,000 years. It isn't the moment when a repeat is to be expected, which would be near 1.25 x 2^48 messages. It's a ceiling set much earlier so that it hardly exists.

**What this doesn't prove:** that the system's generator is good. The average matching is compatible with that, and nothing more.

## 4. Three designs on paper

| Design | Running normally | After a restart | After restoring the copy |
| --- | --- | --- | --- |
| A | Doesn't repeat: 12 bytes and very far from 2^32 | Doesn't repeat: there's nothing to remember | Doesn't repeat: there's no counter in the files |
| B | Doesn't repeat: it's a single machine and it moves forward | **Repeats** if the cut falls between sending and saving | **Repeats:** the file went back |
| C | **Repeats** from the first day: both send with 1, with 2, with 3 | **Repeats** just as before; the restart adds nothing, because it saves beforehand | **Repeats**, and each station also repeats its own numbers |

“Doesn't repeat” in A means that it's so unlikely it's ruled out. If in C, after a restart, you put “doesn't repeat because of the restart” and made clear that it was already repeating, it's the same answer.

**Examples.** In B, message 41 goes out, the battery cuts and the file stays at 41: the next one also goes out with 41. With the copy that says 30, 30 to 41 go out again. In C, the first message of each station carries 1.

**B, saving beforehand:** only the restart box changes. The copy box is still “repeats”.

**C, with the station number:** the first column changes to “doesn't repeat”, and so does the restart one. The copy one is still “repeats”: each station goes back over its own numbers.

**After restoring:** in B and in C, put a new key in the station and in the office before sending. In C both stations change it, and the station number from step 4 is needed too: without it, the new key repeats from the first message. In A it isn't needed because of the nonces. In B, and in C if it already had the station number, it also works to move the counter forward to a number greater than all those used, on two conditions: that there's a way to know it and that no nonce has repeated yet with that key. The last one the office received may not be the last one that went out, so it's best to leave a wide margin. In C as it stands, moving it forward doesn't work: both stations go on repeating, and that key is already damaged.

**What this doesn't prove:** that A is always better. It needs a good random generator and keeping an eye on the limit across all the machines. A copy of the memory of a running machine, which wasn't included here, could repeat random numbers too.

## 5. The cable car

**Assessment:**

1. **Correct.** The first 4 bytes are different (A, D).
2. **Wrong.** It's the one most people believe. The world's time moves forward; that of the station's clock goes back to the year 2000 every time it's switched on (C). Row E shows it. Besides, an alarm can go out in the same second as the message sent every ten (B): two different texts with one nonce, without any power cut.
3. **Wrong.** AES-GCM doesn't keep track of nonces. Each message opens fine on its own, and that's why both opened.
4. **Correct.** What exposes messages is repeating it, not seeing it.
5. **Wrong.** Fixing the nonce is necessary and isn't enough. There has already been a repeat with different texts, and that damages the authenticity of everything that uses that key (§5.1.1 of the RFC). It has to be changed.

**Two changes to start with:**

| Change | Why first | Test that fails today |
| --- | --- | --- |
| Put in a new key | With the current one, someone who recorded those two messages could make others that open | Send the control room a message encrypted with the old key: today it opens and it has to be rejected |
| Build the nonce without the clock: 12 random bytes, or the station number and a counter that is saved before being used | Otherwise, the new key is ruined the next time a station is switched on | Switch a station off and on twice, and press the alarm several times in the same second: today there are equal nonces and there must be none |

They go together. If the key is changed and the clock stays, it happens again. If the nonce is fixed and the key stays, the damage remains. It's also fine to start with the nonce if the key is changed right after and you explain why.

If you chose random, all four stations add up towards the limit of 2^32. If you chose a counter, a restored copy calls for another key.

**What can be stated about row E:** that those two messages open with the same key and the same nonce, and that their contents are different. Whoever recorded them and knows one can read the other. It can't be stated that someone recorded them, or that there was a false message. Nor that it's the only repeat: it's the one that was found. Nor that both are genuine: if there was an earlier repeat, someone could have made one of them, and the fact that it opens no longer rules that out.
