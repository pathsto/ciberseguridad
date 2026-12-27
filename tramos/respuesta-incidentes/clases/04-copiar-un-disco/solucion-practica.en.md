---
original: a1cab1c5c51e
---
# Solution: the schedule computer's disk

Your sentences may be different. The output on this page comes from the lab's example run, from 27 December 2026, on an Ubuntu 26.04. **The four mounts come from another run**, with the same disk: they were done in GitHub's CI, the service that tests the labs, in a Debian 13 container with the server's kernel, 7.0.0-1018-aws. It isn't a full Debian 13, which brings another kernel. On your machine the hashes, the times and the positions will be different, because each disk is created anew.

## 1. Reading in English what is protected

- **What else an image brings:** free space and what is left over at the end of each file, “including free space and slack space”. There may be remains of what was deleted there.
- **The three moments:** of the original before copying, of the copy afterwards, and of the original again.
- **The write-blocker:** it is a device or a program that prevents the computer from writing to the connected disk.
- **ext4 with `-r`:** it may write all the same, because it completes the journal: “ext3 and ext4 will replay the journal if the filesystem is dirty”. It proposes mounting with `ro,noload` or setting the device to read-only.
- **What has aged:** any two of these will do: recommending SHA-1; saying that software write-blockers exist only for MS-DOS and Windows; the IDE and SCSI connectors, the diskettes and several of the products it names.

## 2. The read-only permission

It protects from a slip **with your account**: if you swap `if=` and `of=`, `dd` answers “Permission denied” and doesn't overwrite the original. It doesn't protect from root, which can write all the same, or from you if you change the permission. That is why the original doesn't appear in any command with `sudo`.

## 3. Copying and showing that nothing changed

All three have to be the same. From `ejemplo/copia.txt`:

```text
$ sha256sum trabajo/original.img
7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa  trabajo/original.img
$ dd if=trabajo/original.img of=trabajo/copia.img bs=1M
16+0 records in
16+0 records out
16777216 bytes (17 MB, 16 MiB) copied, 0.011793 s, 1.5 GB/s
```

They are 16 pieces of 1 MB. `dd` shows 17 and 16 because it counts in two ways: in thousands and in multiples of 1024.

- If the copy didn't match the first, it wouldn't be faithful.
- If the third didn't match the first, something changed the original between the two.

The record of that run:

```text
original: trabajo/original.img
copia: trabajo/copia.img
programa: dd (uutils coreutils) 0.10.0
hora_inicio: 2026-12-27T04:12:49Z
hora_fin: 2026-12-27T04:12:49Z
hash_original_antes: 7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa
hash_copia: 7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa
hash_original_despues: 7f36a27e478a7e9725d3250c4aa7089095a5b8261bc13fd3db4349b930c104aa
quien: example run
```

The two times are the same because the disk is very small. **Look at the program:** that Ubuntu brings a `dd` from another project. In Debian 13 you will see `dd (coreutils)` and another number. That is why you note what the program answers, and not only “dd”.

`python3 revisar.py ficha` answers:

```text
fine   the original has the same hash as at the start
fine   copia.img is equal to the original
fine   record: “hash_original_antes” matches
fine   record: “hash_copia” matches
fine   record: “hash_original_despues” matches
fine   record: the times are in order
```

A possible log entry:

```text
numero,hora_hecho,hora_anotado,quien,tipo,que,motivo,evidencia,corrige
1,2026-12-27T04:12:49Z,2026-12-27T04:20:00Z,ivan,accion,Copied the disk of grilla with dd,The copy is studied and not the original,"ficha.txt, sha256 7f36a27e…",
```

Yours has your name, or that of whoever made the copy.

## 4. Four ways of mounting

| Copy | Does it change? | Why |
| --- | --- | --- |
| `escribir` | Yes | ext4 completes what is pending, and mounting for writing also changes the filesystem's own data |
| `ro` | Yes | `ro` stops the programs. ext4 completes what is pending, because the device lets it |
| `noload` | No | The device lets nobody write, and with `noload` ext4 doesn't try to complete |
| `directo` | No | It never got mounted: ext4 needed to write and couldn't |

It is what happened in `ejemplo/montajes.txt`, and it matches the [ext4 guide](https://docs.kernel.org/admin-guide/ext4.html) and the code of ext4 and `mount`. That `directo` didn't mount is what happened with that kernel: it isn't enough to state it about all of them. The `/dev/loop` number and the seconds that `dmesg` shows in square brackets change on every machine. If your Debian 13 showed something else, note the versions, with `uname -r` and `mount --version`: what you saw counts.

**The error in `directo`.** `mount` says that it can't mount the device read-only (`cannot mount … read-only`). The line that explains why is written by the kernel:

```text
write access unavailable, cannot proceed (try mounting with noload)
```

It means: I can't write, I can't go on, try `noload`. It is the protection working.

**Completing without mounting.** `ejemplo/completar.txt` completes the journal of a copy with `e2fsck`, the program that checks ext4 disks, without mounting it:

```text
$ e2fsck -y -E journal_only trabajo/completa.img
e2fsck 1.47.2 (1-Jan-2025)
grilla: recovering journal
```

Before, `ultimo-cambio.txt` (last change) wasn't there, and afterwards it was. The hash changed, and there are 90 different bytes. It shows that completing is writing. What `mount` does can be seen in `ejemplo/montajes.txt`.

- **The file that appears and disappears** is `programacion/ultimo-cambio.txt`. When the power was cut, its text was already on the disk, but the change in the folder was still only in the journal.
- **To look at `copia.img`**, a read-only device with `ro,noload` is best. That last change is missed. To see it, you complete the journal in a throwaway copy, and note that this one is no longer the same as the original.

## 5. What a copy of files doesn't bring

```text
$ grep -a -o 'TOTORAL-[A-Z]*' trabajo/copia.img | sort | uniq -c
      1 TOTORAL-BORRADA
      1 TOTORAL-EQUIPO
      7 TOTORAL-GRILLA
      1 TOTORAL-PENDIENTE
$ grep -r -h -o 'TOTORAL-[A-Z]*' trabajo/archivos | sort | uniq -c
      1 TOTORAL-EQUIPO
      7 TOTORAL-GRILLA
```

- **`TOTORAL-BORRADA`** (deleted) belongs to a file that was deleted. Its text is still in free space, without a name in any folder.
- **`TOTORAL-PENDIENTE`** (pending) belongs to `ultimo-cambio.txt`. It is missing for another reason: its place in the folder hadn't been completed.
- **In the rest** there may be other deleted texts, the journal and the filesystem's own data, such as the date on which each entry changed. There is also a lot of space full of zeros.
- **The mark being there doesn't say** who deleted that file, when or why. Nor that it can be recovered whole.

## 6. A copy that doesn't match

```text
$ cmp -l trabajo/copia.img trabajo/otra.img
 5435437  60  61
14553238   0 227
14555914   0 123
14556316   0  47
14556472   0   4
```

`ejemplo/diferencias.txt` shows what is in the first and in the last. The run was done in Spanish: `bloque` is the block, `lo usa` is what uses it, and the last one says that no file does, because the block is free.

```text
posición 5435437: bloque 1327
lo usa      /programacion/domingo.txt
copia.img   «20:00 Tangos del domingo»
otra.img    «21:00 Tangos del domingo»
posición 14556472: bloque 3553
lo usa      ningún archivo: el bloque está libre
copia.img   el byte vale 0
otra.img    el byte vale 4
```

ext4 organises this disk in **blocks** of 4096 bytes. `cmp` shows the values in base 8 and `disco.py`, in base 10: with small numbers, like 4, they coincide.

`trabajo/diferencias.txt` may end up like this:

```text
bytes_distintos: 5
primera_posicion: 5435437
ultima_posicion: 14556472
se_puede_afirmar: otra.img isn't a faithful copy. It differs in five bytes, and one changes Sunday's time.
no_se_puede_afirmar: who changed those bytes, when, or whether it was on purpose.
```

We know that the unfaithful one is `otra.img`, and not `copia.img`, because the hash of `copia.img` is that of the original. With the two copies alone and without that reference, there would be no knowing.

The hash of the original gives `7f36a27e…` at the end too.

## 7. Three images in a drawer

1. **With A.** Its hash today is the one the record noted on the day of the copy, so it has the same contents as the original on that day. Not knowing who stored it matters for custody, and it has to be noted, but it doesn't change the bytes. What does have to be looked at is that the record wasn't within reach of whoever had the images: if someone was able to change both things, matching isn't enough. First, another copy of A is made.
2. **It may be the journal.** The machine's power was cut; when B was mounted with `ro` on a device that allows writing, ext4 may have completed what was pending. To test it: make a copy of A, mount it in the same way and compare it with A, using `cmp -l`. Then compare B with A. If the differences fall in almost the same places, the explanation holds up. **Don't expect that copy to give B's hash:** when completing, the system may also note the time.
3. **No.** C isn't a faithful copy. The byte being in free space doesn't fix it: there may be remains of something deleted there, and nobody knows why it changed. Besides, it isn't needed: there is A.
4. Any two or three like these: that it was intact before it was copied; what it is like today; who used it; that what its files say is true.

## The row that was missing in the second reading

**Because the device lets nobody write.** On the screen there is an error, as in `ejemplo/montajes.txt`: ext4 needs to complete what is pending, can't and refuses to mount. No file can be seen until you add `noload`.
