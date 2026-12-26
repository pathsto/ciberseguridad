---
original: 93a755adab7e
---
# A reference solution

Compare the reasons first and the tool's name afterwards. If you chose one that does more than was asked and wrote down what it adds, your answer works too: just check that it meets the whole request.

## 1. Reading NIST (optional)

1. They can know the algorithm, and have the ciphertext. They can't have the key (§4.1). It's the same idea as “the secret goes in the key”.
2. *Data integrity*: did this data change between two moments? *Identity authentication*: who is trying to get in? *Source authentication*: who does this data come from? The second is the one for a password or a code, and it doesn't appear in the ten requests (§4.2).
3. When the risk of someone changing it on purpose is very low: for example, the data comes from a trusted source and you only want to detect a transmission fault. In the others, an adversary changes the data and computes a new hash (§4.2.1).
4. All three can check that the data didn't change, but whoever receives it can't know which of the other two sent it. The sentence that doesn't fit: from B's point of view, the text says the source may be “A or B”. B knows they didn't send it: going by the example, it should say “A or C”. It looks like a slip in the wording and doesn't change the conclusion. That's our reading, not a correction published by NIST.
5. Only whoever has the private key signs. Anyone with the public one checks (§4.2.3).

## 2. Ten requests

| # | What has to happen | Against whom | Who may hold a key | Tool | What's left uncovered |
| --- | --- | --- | --- | --- | --- |
| 1 | It arrives whole through a text channel | Nobody | Not needed | **Encoding** | Anyone reads it and changes it, and here it doesn't matter |
| 2 | It isn't read | The disk company | Only Delia | **Authenticated encryption** | The backup being deleted or swapped for an old one, or Delia losing the key |
| 3 | It shows if it arrived wrong | A signal fault | Not needed | **Hash**, written on the board | The original table being wrong |
| 4 | It shows if it changed | Someone who writes to the folder | The scale and Delia | **MAC** | A day being deleted, or an old file being put back with its MAC |
| 5 | People can check who it comes from | A buyer or anyone else who makes a false one | The private one, only the office; the public one, everyone | **Signature** | The batch being what the certificate says |
| 6 | It isn't read | Other people at the firm | Delia and the accountant | **Authenticated encryption** | What they do with the document once it's open |
| 7 | It isn't read | Whoever uses that computer | Only Delia | **Authenticated encryption**, with a maintained library | Someone seeing them with the key already in place, or the key staying on that same computer |
| 8 | A false shift shows | Someone connected to the wifi | The office and the two screens | **MAC** | An old shift being repeated; fixed by putting the date inside |
| 9 | A third person knows which of the two wrote it | The other party, which also has the key | Each party, its own private one | **Signature**, each with its own | Someone's private key having been stolen. What counts as proof is up to the mediator |
| 10 | The measurement is right | Whoever rests a foot on it | It changes nothing | **None of the five** | The scale has to be looked after: two people at the weighing, or reviewing odd weights |

**Pairs that mislead:**

- **3 and 4** ask to notice if it changed. In 3 the trouble is the signal, and the reference is on a board nobody else writes on. In 4 the trouble is a person who can also change whatever is next to it. What separates them is *against whom*.
- **4 and 9**, or **8 and 5**: in all four you need to know who something comes from. In 4 and 8, those who check are trusted. In 5, those who check shouldn't be able to make one, and in 9 they distrust each other. What separates them is *who may hold the key*.
- **2 and 8** are asked for as “nobody should read” and “encrypt”. The shifts are in plain view: encrypting them hides nothing that needs hiding. If you chose authenticated encryption for 8, it also detects the false shift, with the same number of keys. It's valid, and adds a secret nobody asked for. If you chose it only because it said “encrypt”, the reason is missing.
- **4 and 10** talk about weights that aren't right. A MAC protects what was written down; if it was written down wrong, it protects the error.

There are others. For example, 1 and 6 both use Base64, and what separates them is whether the data is public.

**An answer for request 7:**

> Thank you for looking after the accounts: it's true that they need hiding. It's better not to use a method of our own, however clever. If someone finds it out we have to invent another, and we have no way of knowing whether it holds, because nobody has studied it. We're going to use a known authenticated encryption, with a maintained library. That way the only secret is the key, which Delia keeps and which can be changed.

You don't need to prove the method is broken in order not to use it. Don't claim that it is, either: you didn't look at it.

## 3. Running a program of yours

`prueba.py` shows `anda`. In `codificar.py` there's no key at all, either for going or for coming back. The output is in the saved outputs and doesn't change from one run to the next.

## 4. Three answers put to the test

**Request 6.** One possible `leer.py`:

```python
import base64

texto = "U29jaWEgMTQsIGRvY3VtZW50byAwMC4wMDAuMDE0"
print(base64.b64decode(texto).decode())
```

It says `Socia 14, documento 00.000.014`. Nothing was needed but the text: anyone who gets into the mailbox can do the same. That “you can't understand a thing” at a glance isn't protection.

**Request 4.** The missing line is `referencia = huella(cambiado)`. It gives `False` with the old reference and `True` with the new one. Delia pays too much in the second case: the weight and its hash match, and both are false. The hash works fine; what fails is where the reference is. With a reference out of those people's reach, like the board in request 3, the hash would be enough. Here there's nowhere to leave one before the end of the month, and that's why it takes a MAC.

**Request 8.** The two lines:

```python
return hmac.new(con_clave, texto.encode(), hashlib.sha256).hexdigest()
```

```python
print("falso, desde una pantalla:", acepta(falso, marca(falso, clave)))
```

The five lines give `True`, `False`, `False`, `False`, `True`.

- The second: the mark belongs to another text.
- The third: anyone computes the hash, and it isn't what the key gives.
- The fourth: with another key you get another mark.
- The fifth shows the limit. Whoever has the key makes a valid mark for whatever they like, and `acepta` doesn't tell which of the three devices made it. In request 8 that's fine, because all three are trusted. In **9** it's exactly the problem.

`revisar.py` has to say (in Spanish: it computes the SHA-256 of any text, it replaces the reference with that of the changed weight, it computes the HMAC-SHA-256 with the key it receives, programs checked):

```text
bien   huella.py calcula el SHA-256 de un texto cualquiera
bien   huella.py reemplaza la referencia por la del peso cambiado
bien   marca.py calcula el HMAC-SHA-256 con la clave que recibe
Programas comprobados.
```

**What they prove and what they don't.** They prove that that Base64 text can be read without a key and that a recomputed hash covers up the change: one case is enough. They don't prove that it's impossible to guess the MAC's key. You tried a single wrong key. What lets you trust it is that there are too many 32-byte keys to try them and that HMAC is public and has been studied, not this run.

## 5. The payment notice (optional)

- **What the evidence says.** That the notice was made with the correct key. That's what the program checks, and it checked it properly. It doesn't say the encryption is broken, or who sent the notice.
- **What may have happened.** The key is in 60 copies of the program. It could have been used by one of the booksellers, by someone who copied the program from one of those computers or by whoever maintains it. With that key, a false notice comes out just like one from the office.
- **The proposal.** “A stronger one” fixes nothing if the new key goes into the 60 copies again. “Nobody should know which one we use” doesn't either: whoever has the program has the method and the key together.
- **What I'd put in.** A **signature**. The private key stays only at the office and the program carries the public one, which can't be used to make notices. It also helps to put the date or a number inside what gets signed. The key already handed out is no longer used to decide whether a notice is genuine. If the notices also have to be private, the encryption stays, with a new key, on top of the signature.
- **Right now.** Tell the 60, by another route, not to pay into that account.
- **What's left uncovered.** The office's private key being stolen, or someone installing a changed program for the booksellers, with another public key.
- **What I can't know.** Who sent it. Everyone had the key, so the message alone doesn't say.

If you proposed giving each bookseller a different key, that also stops one from sending false notices to the others. The office has to keep 60 keys and make 60 marks per notice: it works, and it's more work than a signature.
