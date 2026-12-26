---
original: 4fcdbcb9be0a
---
# A reference solution

The output is from the lab, run on macOS with Python 3.12.8 and cryptography 51.0.1. If yours says something else, yours stands: write it down and look for the cause.

## 1. Read the standard (optional)

1. The key K, the nonce N, the text P and the associated data A. The secret one is K, and the text is what you want to keep secret. A is authenticated and not encrypted: *“authenticated, but not encrypted”*. The nonce isn't encrypted either: it can be in plain view. If you marked it, that's fine.
2. The text P or FAIL: *“either a plaintext value P or a special symbol FAIL”*. There's no third one.
3. No. §2.1 says that the nonce is already authenticated inside the algorithm. It may be included if that's useful to the application.
4. Addresses, ports, sequence numbers and protocol versions: what has to be read to carry or process the message.

## 2. Change an amount without the key

`cambiar` receives the bytes, the place and the mask. The key isn't there. The digits take up places 6, 7, 8 and 9. With `6 8` a single byte changes and there's no error.

| Place | Mask | Working | Appears |
| --- | --- | --- | --- |
| 7 | 8 | `0001` → `1001` | 0900 |
| 7 | 1 | `0001` → `0000` | 0000 |
| 7 | 4 | `0001` → `0101` | 0500 |
| 6 | 10 | `0000` → `1010` | `:100` |

The last one doesn't leave a number: `1010` is 10, and there's no digit for 10. That byte is the `:` sign.

**The other masks (optional):**

- From `0100` to `0200`: place 7. From `0001` to `0010` the last two bits change, worth 2 and 1: mask **3**.
- From `0100` to `9100`: place 6. From `0000` to `1001`, mask **9**.

**What they needed.** The place of the digit and what it said. They didn't need the key, or the nonce, or to read the rest.

**What this doesn't prove:** that AES is broken or that the text can be read. It shows that CTR on its own doesn't detect changes.

## 3. The same change with AES-GCM

It's 41 bytes: 25 of text and 16 of tag. Byte 40 is the last one of the tag. It's rejected both times, and an amount never appears. The message doesn't say what changed.

You can't say there was an attack. A truncated copy, another key, another nonce or other associated data give the same `InvalidTag`.

**What this doesn't prove:** that making up a tag is impossible. With 16 bytes and without the key it's so unlikely that it's ruled out in practice, as long as the nonce isn't repeated.

## 4. Two swapped records

`guardar` and `abrir` receive `persona` and don't use it. That's why both records open when swapped: each one is genuine, nobody touched a byte and the key is the same. AES-GCM checked that each record is the one that was stored. Nobody told it whose it was.

The fix is two lines:

```python
cifrado = AESGCM(clave).encrypt(nonce, texto.encode(), persona.encode())
```

```python
texto = AESGCM(clave).decrypt(registro["nonce"], registro["cifrado"], persona.encode())
```

`("persona=" + persona).encode()` is also fine, if it's the same in both.

With only `guardar` changed, the untouched ledger gives “RECHAZADO” in both rows: the records were encrypted with the name and are opened without it. With both functions changed:

```text
Después de intercambiar los dos registros, sin usar la clave:
  Ilda: RECHAZADO (InvalidTag)
  Tomasa: RECHAZADO (InvalidTag)
```

The checker ends with “Todo pasa.”

**The proposal to store the name in the record.** With `registro["persona"]`, `intercambiar` shows the crossed amounts again. Tomasa's record arrives with her name, is opened with her name and the check comes out fine. The question was about Ilda, and nobody asked it. The name can be stored alongside, but to open you have to use the name of the person you're looking for, or compare the two.

**Another solution that protects:** writing the name inside the text and comparing it after decrypting. It works if nobody forgets to compare. The checker accepts it with a notice, because the task asked for associated data. By contrast, comparing a name stored alongside that didn't go into the associated data doesn't protect: whoever writes to the folder can change that name too.

**What this doesn't prove:** that the amount is right. Whoever has the key can encrypt anything for Ilda.

## 5. The October record

It opens and shows 0900. It's Ilda's, with her associated data and the right key: to AES-GCM nothing is odd. The word “octubre” is protected, but it stops nothing if nobody compares it. An attentive person might see it; a program that only takes the amount won't.

The month has to be added, for example `persona=Ilda;mes=2026-11` (person, month). When opening, the month comes from what's about to be paid, not from the record.

With that, someone can still:

- **delete** a record: AES-GCM doesn't warn that something is missing;
- **go back to an earlier version from the same month**, if there was a correction. That would take a version number that whoever opens knows from somewhere else.

“Break a record” is also a valid answer: it gets noticed, but that payment can't be read.

## 6. The seed bank

**Verdict:**

1. **Correct.** The room is part of the associated data (B), and the receiver uses the one that comes in the message (C). With `camara=3` the tag doesn't match.
2. **Wrong.** It's the most tempting one, because it resembles the proposal in part 4. The difference is that the receiver wasn't looking for a particular room: messages from all three arrive in any order and it uses the label to know where to write. A message from room 2 with its label goes to room 2's row (C), and with another label it's rejected.
3. **Wrong.** The time travels in plain view (A) and isn't in the associated data (B). It can be changed and the message still opens, written down at another time.
4. **Unsupported.** The three devices have the same key (E). Any of them can encrypt with `camara=2`. What's known is that someone with the key did it. “Wrong” is fine too, if you cite E: as a rule it's false, because another device can make a message that opens just the same. What isn't known is whether that happened with a particular message.
5. **Wrong.** Corrupted messages are discarded without warning (D), and the last good number stays in view.

**Two changes to start with:**

| Change | Why first | Test that fails today |
| --- | --- | --- |
| Have the board warn when a room has gone more than twenty minutes without a valid reading, and have rejections recorded | A room can warm up while the board shows −18 | Corrupt one byte of every message from room 2: the warning has to appear |
| Add the time to the associated data, and reject times that aren't later than the last one for that room | Without that, an old reading passes for a new one | Change the time of a message: it has to be rejected. Repeat an old one untouched: that too |

The second one needs both halves. With the time in the associated data and nobody checking whether it's new, an old message repeated whole still opens.

Starting with a key for each device is also defensible, if you explain which problem is dealt with first. The test would be to encrypt with device 3's key and `camara=2`, and see it rejected.

**What a number on that board says:** that at some point someone with the key encrypted that temperature for that room. It doesn't say it's from now, or which device sent it, or that the sensor measures correctly.
