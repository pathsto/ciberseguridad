---
original: 33a8f1bd3b84
---
# It opens, but who sent it?

## A file that opens fine

The fictional case continues. The backup of `visitas.txt` (visits) appears in the shared folder. The workshop opens it with its private key, without any error, and reads: “Tuesday, San Roque: leave the door open for the delivery”.

Did Odilia write it? There’s no way to know. The backup is made with the public key, and **anyone can have the public key**. Someone who saw it and can write to that folder makes a fake file, and the fake one opens just as well as the real one.

With a single shared key, a message opening says that it was encrypted by someone who has the key. Here the key for encrypting isn’t secret, so that fact doesn’t single anyone out.

## What a backup that opens says

| Statement | Does it say so? |
| --- | --- |
| It was encrypted for this key of the workshop’s | Yes |
| It hasn’t changed since it was encrypted | Yes |
| Odilia’s laptop encrypted it | No |
| It’s the last one that was made | No |

The specification says so in its §9.1. HPKE has four modes. In three, the sender also uses a secret: a private key of their own or a key they share with the recipient. The one left is **Base** mode, and it doesn’t prove who sent it. It’s the one this class’s library uses: its encryption function doesn’t ask for any key from the sender, and its manual warns that the sender is anonymous.

## The info field

HPKE accepts one more piece of data, the **info** field: a text that says what the backup is for. It’s passed when encrypting and **the same bytes** have to be passed when opening. If they don’t match, it doesn’t open. The workshop’s program uses the purpose and the file name:

```text
taller/respaldo/v1/visitas.txt
```

With that, if someone puts the backup of `medidas.txt` (measurements) in the place of `visitas.txt`, the workshop rejects it: it’s looking for the visits, it passes the info for the visits, and that backup was made with another.

Three things to keep straight:

- **It doesn’t travel inside the backup.** Whoever opens it builds it on their own, from what they’re looking for.
- **It isn’t a secret or a signature.** Whoever makes a fake file writes the correct info.
- **It protects what it says and nothing more.** If it has no date, it doesn’t tell today’s backup from last month’s.

## The old backup

Someone keeps today’s backup and in a month puts it in the place of the new one. It’s genuine, it has the right name and it **opens**. HPKE doesn’t notice, and its §9.7.3 warns about it.

To notice, the workshop has to know what it expects: for example, a backup number inside the info, compared with the next one according to its own record.

## What’s missing to know who it was

It takes something only the sender can do. The most common is a **digital signature**: the laptop has another key pair, signs each backup with its private key and the workshop verifies it with the public one, which it saved in a list of its own. A signature says which key it was made with. If the laptop is stolen, that signing key goes with it, and it has to be taken off the list.

The doubt exists on the other side too. If someone replaces the public key on the laptop with one of theirs, the backups come out encrypted for that person. That’s why, when it’s installed, its full fingerprint is compared with the one the workshop gives over another channel, for example in person.

## To complete

Copy the table. The first row is solved. Complete the others before the check questions:

| What someone without the private key did | Does it open in the workshop? Why? |
| --- | --- |
| Changed one byte of the backup of `visitas.txt` | No: it’s authenticated encryption and the check doesn’t match |
| Put the backup of `presupuesto.txt` (quote) in the place of `visitas.txt` | … |
| Encrypted a `visitas.txt` of their own, with the correct info | … |
| Put back last month’s backup of `visitas.txt` | … |

> **Source:** the modes that prove who sent it, from §9.1 of [RFC 9180](https://www.rfc-editor.org/rfc/rfc9180.html); the use of the info field, from §8.1; replays, from §9.7.3, and that Base mode doesn’t authenticate the other party, from §9.8. That the sender is anonymous and what info is for, from [HPKE](https://cryptography.io/en/stable/hazmat/primitives/hpke/), from the cryptography library. Both are only linked. The case and the tables are our own.
