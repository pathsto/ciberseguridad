---
original: 053e9fbd701b
---
# A reference solution

The output is from the lab, run by its `probar.sh` on macOS with Python 3.12.16 and cryptography 51.0.1. If yours says something else, yours counts: note it down and look for the cause.

## 1. A backup

- The two backups are different and both open. Each carries a new secret.
- The backup is always **1136 bytes longer** than the text. With 49, it’s 1185; with 2, it’s 1138.
- Whoever sees it without a key knows how long the text is. They also see the file’s name and when it was saved, if those are in view.

**What this doesn’t prove:** that nobody can open it without the key. That rests on the public analysis of the algorithms, not on this program.

## 2. The standard

1. In PSK, Auth and AuthPSK: “Proof of sender origin for PSK, Auth, and AuthPSK modes”. **Base** is missing.
2. No: anyone chooses the text, anyone can see the public key and the info isn’t a secret. It matches Base.
3. That the recipient’s private key is never exposed: “not compromised at any point in time”. It isn’t enough for it to be safe on the day of encrypting.
4. It protects within a series of messages that share the same start, because they have to be opened in order: “HPKE provides no other replay protection”. Here each file starts from scratch, so it doesn’t help.

## 3. The two parts

```python
def armar_privada(bytes_mlkem, bytes_x25519):
    parte_mlkem = MLKEM768PrivateKey.from_seed_bytes(bytes_mlkem)
    parte_x25519 = X25519PrivateKey.from_private_bytes(bytes_x25519)
    return MLKEM768X25519PrivateKey(parte_mlkem, parte_x25519)


def armar_publica(bytes_mlkem, bytes_x25519):
    parte_mlkem = MLKEM768PublicKey.from_public_bytes(bytes_mlkem)
    parte_x25519 = X25519PublicKey.from_public_bytes(bytes_x25519)
    return MLKEM768X25519PublicKey(parte_mlkem, parte_x25519)
```

The marks go from four to two to none. Doing it all on a single line is fine too.

**If you were left with a mark:**

- “la función devuelve None” (the function returns `None`): `return` is missing, or the earlier `return None` is still there.
- “Expected MLKEM768PublicKey for mlkem_key”: you passed the parts the wrong way round, or loaded a private one instead of a public one.
- “no abre (InvalidTag)” (doesn’t open): the key was built, but not with what was stored.
- “IndentationError”: some line doesn’t have the four spaces.

**Your workmate’s idea** gives `InvalidTag` in `armar_privada`. A new part is the same length and is another key.

## 4. The seven tests

`respaldar.py` reads only the two public parts.

| Test | Do they open? | Why |
| --- | --- | --- |
| 1. The workshop | All three | It’s the private key that belongs, with the same info |
| 2. The laptop | None (`TypeError`) | It has the public one, and opening asks for a private one |
| 3. Another organization | None (`InvalidTag`) | It’s a private key, but from another pair |
| 4. Another purpose in the info | None (`InvalidTag`) | The info’s bytes aren’t the ones used when encrypting |
| 5. Two backups swapped | Only `presupuesto.txt` | The info carries the name of the file being looked for |
| 6. Made-up `visitas.txt` | **All three** | The public key and the info are enough to make it, and they aren’t secret |
| 7. Old backup put back | **All three** | It’s genuine, and the info doesn’t say when it’s from |

**Number 2.** The library gives the `TypeError` when it sees that the key isn’t private. On its own it doesn’t show that it’s impossible: that rests on the private key not being obtainable from the public one. What you do see is that the laptop made all three backups and has nothing to open them with.

**Number 6.** According to §9.1, proving who sent it is a goal of the other three modes. In Base, opening says “it was encrypted for me and it didn’t change”. The fingerprint of `visitas.txt` isn’t the one on paper, and that’s how the change is noticed. It helped because the paper was out of reach of whoever writes to the folder: in the same folder, they’d have changed both. A signature from the laptop does that job without paper.

**Number 7.** The info is missing a backup number or a date. The workshop has to get it from **its own** record, for example “the last one was 12, I expect 13”. If it reads it from the name of the file in the folder, whoever puts the backup back also chooses that name.

**What this doesn’t prove:** that whoever put in the fake file meant harm. Nor who it was.

## 5. The recovery

**Without the X25519 half**, `abrir.py` stops: the file is missing. With someone else’s half, none open. It takes the two parts that were created.

**If `caja` didn’t exist**, what was backed up can’t be recovered. The workshop is left with whatever is still unencrypted somewhere: here, the three originals on the laptop. With them it can make new keys and new backups. A file already deleted from the laptop is lost, even though its backup is intact.

**With `caja`** all three open and the fingerprints match the ones you noted. `ABRE` only says that the backup was encrypted for that key. The comparison adds that the content is what you wanted to back up: the made-up file in part 4 also said `ABRE`.

**With the new keys**, the workshop can’t open the backups from before and `caja` can. If someone else has that key, they still open everything from before. The change protects the backups made from now on with the new public key. That’s why it’s worth keeping the old key while the old backups need opening, and treating as read whatever that person could download.

**What this doesn’t prove:** that the second copy will work in three years’ time. The test is repeated.

## 6. The cave reports

**Verdict:**

1. **Wrong.** Tablet 2 was out of battery from the 1st to the 10th (F). And the reason doesn’t hold: any report made with the public key opens, and that key is on the web page (B, E).
2. **Correct.** The computer has a copy of the private key, unencrypted (G). It’s the same key that opened the 40 from Bruno’s copy (H), and anyone who has the link can read the folder (D).
3. **Wrong.** Bruno’s copy solved the loss. It didn’t solve someone else having the same key (G): they’ll also be able to read the reports made with it from now on.
4. **Unsupported.** It could have been a neighbour, because the key and the info are in view (B, C). It could also have been anyone else. Nothing says who.
5. **Wrong.** The info isn’t a secret. Whoever made the report would have written the date of the 5th, just as they wrote `cuevas/informe/v1`. A date in the info helps against an old report put back, and this one was new.

**Today, in order:**

1. Create a new key pair and put the public one on the three tablets and on the web page. On each tablet, the full fingerprint is compared with the head office’s, in person.
2. Close read access to the folder and check who got in, if there’s a record of it.
3. Keep the old key to open the 40 reports, and store the new one in two places and without leaving it loose in a file.
4. Treat the caves in those reports as known and look after them some other way.

The order of 1 and 2 can change. **What can no longer be fixed:** that the 40 reports can be read with the stolen key.

**To know which tablet sent it:** each tablet has its own signing key and signs the report. The head office verifies with a list of its own, which doesn’t come from the folder. The case that has to pass is a report signed by tablet 2 with its key. The one that doesn’t, one encrypted with the group’s public key and with no signature, or signed with another key, even though it opens fine. Neighbours’ reports will keep arriving unsigned: they’re kept apart, as what they are. It also works for each tablet to share a key of its own with the head office and add a MAC to each report.

**What can’t be known:** who sent the report on the 5th, whether the cave it names exists, whether whoever has the computer found the key, and whether someone read the reports before the 8th.

The most tempting mistake is 3: with Bruno’s copy everything opened again, and it looks as if the problem is over. Losing a key and someone copying it are two problems. The second copy solves only the first.
