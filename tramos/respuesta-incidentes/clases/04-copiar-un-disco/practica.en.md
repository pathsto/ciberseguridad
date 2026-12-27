---
original: 7f1120eaf8d6
---
# The schedule computer's disk (175 min)

The practice adds up to 175 minutes in seven parts. You can stop at the end of any of them: everything stays saved in `trabajo/`.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab's README, the manuals and the linked pages. It is for looking up how something is used, not for being given the result. In part 7, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With a virtual machine:** one of your own, with Debian 13 and an account that can use `sudo`. It is the better one. The whole practice runs **inside** the virtual machine. Mounting needs root, the account that can do everything: don't do it on a work machine or on one someone else uses.
- **With saved output:** on your own computer, with Python 3.9 or later. You work with the disk of an example run and its output, which is in `ejemplo/`. It is real, from an Ubuntu 26.04. **The four mounts come from another run**, with the same disk: they were done in GitHub's CI, the service that tests the labs, in a Debian 13 container and not in a full Debian 13.

**If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

The names of files, columns and fields are in Spanish, with their meaning next to them.

## The case

**Fictional case.** At Radio Comunitaria Totoral, a community radio station, the power was cut on the computer `grilla`, which puts together the schedule, while someone was investigating it. Marta Quiroga, who runs the station, wants to know what was left on the disk. Iván Sosa, who looks after the systems, gives you the disk and asks you for two things: a copy to work on, and being able to show that the original didn't change.

The disk is a 16 MB file, `original.img`. **Never mount it or open it.** At the end of the class its hash has to be the one from the beginning.

## 1. Reading in English what is protected (25 min)

1. In NIST [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), read §§4.2.1 and 4.2.2, from page 4-6 to page 4-9. Those are the numbers printed at the foot.
2. In [mount(8)](https://manpages.debian.org/trixie/mount/mount.8.en.html), read the `-r, --read-only` option.
3. Answer in your own words and copy the short sentence you rely on:
   - What does an image bring that a file-by-file copy doesn't?
   - At which three moments does NIST ask you to compute the hash?
   - What does a write-blocker do?
   - According to the manual, what may ext4 do even if you mount it with `-r`? Which two ways out does it propose?
   - Which two things in these NIST pages have aged? It is a guide from 2006.

If a page doesn't open, go on with the other one and note which was missing.

## 2. Receiving the disk (15 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. **With a virtual machine**, do it inside it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/04-copiar-un-disco
   ```

2. Create the disk. **With a virtual machine:**

   ```sh
   python3 disco.py crear en
   ```

   **With saved output**, instead of that:

   ```sh
   python3 disco.py ejemplo en
   ```

   On Windows, the command may be `py` instead of `python3`; we didn't try it there.
3. Look at what there is with `ls -l trabajo`. The original has read-only permission. Who does that protect it from, and who doesn't it? Note your answer: you'll review it in part 4.

## 3. Copying and showing that nothing changed (30 min)

1. **Before running anything**, write down which of the three hashes you expect to be the same, and what each difference would mean.
2. **With a virtual machine**, run them one at a time and look at each output:

   ```sh
   date -u +%FT%TZ
   sha256sum trabajo/original.img
   dd if=trabajo/original.img of=trabajo/copia.img bs=1M
   date -u +%FT%TZ
   sha256sum trabajo/copia.img
   cmp trabajo/original.img trabajo/copia.img
   sha256sum trabajo/original.img
   dd --version | head -n 1
   ```

   - `date -u +%FT%TZ` gives the time in UTC.
   - `sha256sum` computes the SHA-256 hash.
   - `dd` copies byte by byte: `if=` is where it reads from, `of=` is where it writes and `bs=1M` makes it go 1 MB at a time. **Read the command twice before pressing Enter.**
   - `cmp` compares the two files byte by byte. If they are the same, it shows nothing.

   **With saved output:** read `ejemplo/copia.txt`. The copy is already in `trabajo/copia.img`. Compute the hashes of the two files yourself, with `python3 disco.py hash trabajo/copia.img` and the same with the original.
3. Complete `trabajo/ficha.txt` (the record) with a text editor. Each piece of data goes after the colon: `original`, `copia` (copy), `programa` (program), `hora_inicio` (start time), `hora_fin` (end time), `hash_original_antes` (hash of the original before), `hash_copia` (hash of the copy), `hash_original_despues` (hash of the original after) and `quien` (who). The times, in UTC, like `2027-03-02T13:05:00Z`. The hashes, whole. In `quien` goes whoever made the copy; with saved output, put “example run”.
4. **Predict** what the checker is going to say, and check:

   ```sh
   python3 revisar.py ficha
   ```

5. Write on paper or in a file the log entry for this copy, with the nine columns from the third reading.

## 4. Four ways of mounting (45 min)

You are going to mount four throwaway copies. **Never `copia.img` or `original.img`.**

| Copy | The device | How it is mounted |
| --- | --- | --- |
| `escribir.img` (write) | Allows writing | For writing |
| `ro.img` | Allows writing | With `ro` |
| `noload.img` | Read-only | With `ro,noload` |
| `directo.img` (direct) | Set up by `mount` | With `ro`, giving it the file |

1. **Predict.** Open `trabajo/montajes.csv` (mounts) and, in each line, complete `predigo_cambio` (I predict a change) with `yes` or `no`: does that copy's hash change? In `motivo` goes the reason; if it has a comma, it goes in double quotes. Leave `cambio` (change) empty. Then:

   ```sh
   python3 revisar.py predicciones
   ```

   It keeps a copy of your predictions. It doesn't tell you whether you were right.
2. **With a virtual machine**, create the folder where the files are going to be seen:

   ```sh
   mkdir trabajo/montaje
   ```

3. **For writing.** Run one line at a time:

   ```sh
   cp trabajo/copia.img trabajo/escribir.img
   disp=$(sudo losetup --find --show trabajo/escribir.img)
   echo "$disp"
   sudo mount "$disp" trabajo/montaje
   ls trabajo/montaje/programacion
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   sha256sum trabajo/escribir.img
   ```

   - `losetup --find --show` sets up a free loop device and shows its name. `disp=$(…)` keeps it for later use.
   - `mount` shows what is on the device inside `trabajo/montaje`, and `umount` unmounts it.
   - `losetup --detach` releases the device. Always do it, also if something failed in between.
4. **With `ro`.** Apart from the name of the copy, only the `mount` option changes:

   ```sh
   cp trabajo/copia.img trabajo/ro.img
   disp=$(sudo losetup --find --show trabajo/ro.img)
   echo "$disp"
   sudo mount -o ro "$disp" trabajo/montaje
   ls trabajo/montaje/programacion
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   sha256sum trabajo/ro.img
   ```

5. **With `ro,noload`, on a read-only device.** `--read-only` is the same as `-r`:

   ```sh
   cp trabajo/copia.img trabajo/noload.img
   disp=$(sudo losetup --read-only --find --show trabajo/noload.img)
   echo "$disp"
   sudo mount -o ro,noload "$disp" trabajo/montaje
   ls trabajo/montaje/programacion
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   sha256sum trabajo/noload.img
   ```

6. **The file directly, with `ro`.** Here `mount` sets up the device on its own and, since you asked for `ro`, it sets it up as read-only. **In the saved run it failed.** See what happens in yours:

   ```sh
   cp trabajo/copia.img trabajo/directo.img
   sudo mount -o ro trabajo/directo.img trabajo/montaje
   sudo dmesg | tail -n 5
   sha256sum trabajo/directo.img
   ```

   `dmesg` shows the messages from the kernel, the part of Linux that handles the disks. Copy the line that explains why it didn't mount. If it did mount, unmount it with `sudo umount trabajo/montaje` and look at the README.

   **With saved output**, instead of steps 2 to 6: read `ejemplo/montajes.txt` and `ejemplo/completar.txt`. Both are real runs. The first mounts the four copies; the `/dev/loop` number and the seconds that `dmesg` shows in square brackets change on every machine. The second completes the journal of a copy without mounting it.
7. Complete the `cambio` column with `yes` or `no`, and check:

   ```sh
   python3 revisar.py montajes
   ```

   `FAIL` has to be fixed. `look` marks a prediction that differs from what happened: it isn't an error in your work. Write what explains it.
8. Answer:
   - Which file shows up in some ways and not in others? Why?
   - Which way would you choose to look at `copia.img`, and what would you miss with it?
   - Go back to your answer from part 2 about the permissions. Would you change it?

## 5. What a copy of files doesn't bring (20 min)

1. **Predict.** You are going to copy the two folders you can see. Write three things that are going to be in the image and not in that copy.
2. **With a virtual machine:**

   ```sh
   mkdir trabajo/archivos
   disp=$(sudo losetup --read-only --find --show trabajo/noload.img)
   sudo mount -o ro,noload "$disp" trabajo/montaje
   cp -a trabajo/montaje/programacion trabajo/montaje/notas trabajo/archivos/
   sudo umount trabajo/montaje
   sudo losetup --detach "$disp"
   ls -R trabajo/archivos
   ```

   `cp -a` copies whole folders and keeps permissions and content dates.
3. Each text on this disk begins with a mark, `TOTORAL-` and a word. Count them on both sides:

   ```sh
   grep -a -o 'TOTORAL-[A-Z]*' trabajo/copia.img | sort | uniq -c
   grep -r -h -o 'TOTORAL-[A-Z]*' trabajo/archivos | sort | uniq -c
   ```

   `grep -a` searches the image as if it were text and `-o` shows only the mark. `sort | uniq -c` counts how many there are of each.

   **With saved output**, instead of steps 2 and 3: read `ejemplo/archivos.txt`. There the files were taken out with another tool, without mounting the image.
4. Answer:
   - Which two marks are missing from the second list? Why is each one missing?
   - The image takes up 16 MB and the files, a few KB. What is in the rest that could matter?
   - What does finding a mark in the image **not** let you state?

## 6. A copy that doesn't match (25 min)

1. Someone brings `otra.img` (another) and says it is another copy of the same disk. **With a virtual machine**, create it:

   ```sh
   python3 disco.py otra
   ```

   **With saved output**, it is already in `trabajo/`, and what follows has been run in `ejemplo/diferencias.txt`. That run is in Spanish: `posición` is the position, `bloque` is the block, `lo usa` is “used by”, `el byte vale` is “the byte is” and `ningún archivo: el bloque está libre` is “no file: the block is free”.
2. Compare:

   ```sh
   sha256sum trabajo/otra.img
   cmp -l trabajo/copia.img trabajo/otra.img
   cmp -l trabajo/copia.img trabajo/otra.img | wc -l
   ```

   `wc -l` counts lines. There is one for each different byte.
3. **Predict:** are the different bytes in a file, or in space that nobody uses? Then ask, for the first position and for the last. The number from the first column of `cmp -l` goes instead of `POSICION`; `donde` means “where”:

   ```text
   python3 disco.py donde POSICION
   ```

4. Complete `trabajo/diferencias.txt` (differences): how many bytes differ (`bytes_distintos`), the first position (`primera_posicion`) and the last (`ultima_posicion`), **as `cmp -l` shows them**, counting from 1. In `se_puede_afirmar` (can be stated) and `no_se_puede_afirmar` (can't be stated) goes one sentence of yours each. Check:

   ```sh
   python3 revisar.py diferencias
   ```

5. Compute the hash of the original one last time and compare it with the one in your record. Then run everything together:

   ```sh
   python3 revisar.py
   ```

## 7. Three images in a drawer (15 min)

On paper and with **no help**. Fictional case.

At an electricity cooperative there are three images of one same disk. The original disk was lost in a move. The record is left, written on the day of the copy: the hash of the original, before and after copying it, ends in `…9d3b`, and the first image gave the same. The hashes are cut short; they were compared whole. Today the hashes of the three are computed:

| Image | Today's hash | What is said |
| --- | --- | --- |
| A | `…9d3b` | Nobody knows who stored it or when |
| B | `…40ce` | Rosaura mounted it once with `ro` and didn't open anything |
| C | `…e172` | It differs from A in a single byte, in free space |

The machine's power had been cut.

1. Which one can you work with, and why? Does it matter that nobody knows who stored it?
2. Write a possible explanation for B that doesn't assume bad intentions, and how you would test it without touching B.
3. Someone proposes using C, “because that byte isn't in any file”. What do you answer?
4. What can't be stated about the original disk, even with the three images?

Save the four answers before opening the solution.
