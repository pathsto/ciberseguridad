---
original: df956f5fcd35
---
# What can be stated (8 min)

A hash answers a single question: **are these two contents the same?** Everything else comes from somewhere else.

## If they match

You can write that the copy has the same contents as the original **at the moment you computed each hash**. You can't write:

- that the disk was intact before it was copied;
- that nobody got into that machine;
- that what its files say is true.

A disk altered on Monday and copied on Tuesday gives two matching hashes. The copy is good, and it is a good copy of an altered disk.

## If they don't match

You can write that **they aren't the same**, and nothing more. The hash doesn't say how much changed: one byte and a million both give a number that looks nothing alike.

To know how much and where, you compare the bytes. `cmp -l` goes through the two files and shows one line for each difference:

```text
$ cmp -l copia.img otra.img
 5000  60  61
 9001   0 131
```

- The first column is the **position**, counted from 1.
- The other two are the value of the byte in each file, written in base 8. `60` is the character `0` and `61` is `1`.

This output is made up, for reading. It says that there are two different bytes and where they are. **It doesn't say** who changed them, when, or whether on purpose or by mistake. Nor does it say which of the two files is the good one: that comes from comparing each one with the hash of the original.

**Few bytes doesn't mean unimportant.** The one that goes from `0` to `1` may be the time of an appointment or a permission. And a thousand different bytes may fall in free space.

## The record

What you did is noted while you do it:

| What | What for |
| --- | --- |
| What was copied and where to | Knowing which disk it is about |
| The program and its version | So that someone else can repeat it |
| When it started and ended, in UTC | Placing it among everything else that happened |
| The three hashes, whole | Being able to check it later |
| Who made it | Knowing who to ask |

For a real disk you also note the make, the model, the serial number and the capacity.

The record and the hashes are kept **somewhere other** than the image. If they are together, whoever can change the image can change the hash as well, and everything matches again.

In the **incident log** (the list of what became known, was decided and was done), the copy is an action. The column names are in Spanish, as in the whole stage:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
9,2027-03-02T15:55:00Z,2027-03-02T15:58:00Z,amalia,accion,Copied the front desk disk,The copy is studied and not the original,"record 1, sha256 7c1e…",
```

The columns are the number, when it happened, when it was noted, who, the type (`accion` is an action), what, the reason, the evidence and which entry it corrects.

## With a real disk

In the practice, the original is a file. With a disk you add a **write-blocker**: a device that goes between the disk and the computer and lets no write through. It is needed because many desktops mount on their own whatever gets plugged in.

And two precautions with `dd`, the program that copies byte by byte:

- `if=` is where it reads from and `of=` is where it writes. **If you swap them, it overwrites the original.** Read the command twice.
- Copying someone else's disk requires authorisation. NIST asks for it to be written down who can decide it and who can do it.

## To take away

- File by file, you lose what was deleted and the free space. The whole disk brings them.
- There are three hashes: the original before, the copy and the original after.
- `ro` doesn't stop ext4 from completing what is pending. A read-only device does.
- A matching hash says that two contents are the same. It doesn't say that the disk was intact before.

> **Source:** the write-blocker, what gets documented, keeping the hashes apart and who may copy, from §§4.2.1 and 4.2.2 of NIST [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), public domain in the United States. Changes: translation and paraphrase. **Link only:** `if=` and `of=`, from [dd(1)](https://manpages.debian.org/trixie/coreutils/dd.1.en.html); `cmp -l`, from [cmp(1)](https://manpages.debian.org/trixie/diffutils/cmp.1.en.html), and that it counts from 1 and shows the values in base 8, from the [diffutils manual](https://www.gnu.org/software/diffutils/manual/html_node/cmp-Options.html). The examples are our own.
