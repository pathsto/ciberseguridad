---
original: 1910de017e36
---
# A copy that can be checked

Fictional case. At Radio Comunitaria Totoral, a community radio station, the power was cut on the computer `grilla`, which puts together the schedule. Its disk is copied, the copy is mounted in four ways to see which ones change it, and it is compared with another copy that doesn't match.

**With a virtual machine** you need Debian 13, Python 3.9 or later and an account that can use `sudo`. Everything runs inside the virtual machine. `sudo` is needed only for mounting, unmounting and reading the kernel's messages. **Without a virtual machine**, Python on your own computer is enough: there is a saved run in `ejemplo/`.

It takes up about 120 MB. It doesn't use the network.

## The files

| File | What it does |
| --- | --- |
| `disco.py` | Creates the disk, unpacks the example, creates the copy that doesn't match and says what is in a position. |
| `revisar.py` | Checks the record, the predictions, the mounts and the differences. It always computes the hash of the original again. |
| `comun.py` | How each file is read. |
| `ejemplo/` | The saved output. Don't open `montajes.txt` or `completar.txt` before predicting. |

`probar.py`, `probar.sh` and `prueba-debian/` are for whoever maintains the class.

## What the disk has

`python3 disco.py crear en` builds `trabajo/original.img`, a 16 MB ext4 image, without being root:

1. Seven texts in `programacion/` (schedule) and two in `notas/` (notes). Each one begins with a mark, such as `TOTORAL-GRILLA`.
2. It deletes one from `notas/`. Its text stays in free space.
3. It adds `programacion/ultimo-cambio.txt` (last change), but leaves the change to the folder **only in the journal**, without moving it to its place. That is how an ext4 disk is left when the power is cut at that moment.

They are harmless texts. It isn't a real disk that was switched off suddenly: the program builds it, with ext4's own tools (`mke2fs` and `debugfs`), so that something is always left pending. In Debian they come with the system.

It also creates `montajes.csv` (mounts), `ficha.txt` (the record) and `diferencias.txt` (differences), to be completed, and `inicio.json`, with the hash of the original for checking you.

## Using it

```sh
python3 disco.py crear en
python3 revisar.py ficha
python3 revisar.py predicciones
python3 revisar.py montajes
python3 disco.py otra
python3 disco.py donde POSICION
python3 revisar.py diferencias
python3 revisar.py
```

`python3 disco.py ejemplo en` replaces `crear` and `otra` for whoever works with the saved output. `python3 disco.py hash FILE` computes a SHA-256 if you don't have `sha256sum`. Without `en`, the messages come out in Spanish. With Bash, `bash preparar.sh en` and `bash check.sh` also work.

## What `revisar.py` checks

- **The original:** that its hash is the one from the beginning. It looks at it every time.
- **`ficha`:** that `copia.img` is the same as the original; that the three hashes are the ones the files give, whole, on their own or as `sha256sum` shows them; that the program with its version, who made it and the two times are there, with their time zone and in order.
- **`predicciones`:** that all four are there, with their reason. It doesn't say whether you were right. The first time, it keeps a copy.
- **`montajes`:** that `cambio` says the same as the hash of each copy, and that nothing is pending any more in `escribir.img` and `ro.img`. With the example, it compares it with `ejemplo/montajes.txt`.
- **`diferencias`:** that the number and the positions are those of `cmp -l`, which counts from 1. You compare the two sentences with the solution yourself.

`FAIL` has to be fixed. `look` is a question and doesn't stop you from finishing.

## The example run

It is from 27 December 2026, on an Ubuntu 26.04 and with an ordinary account. The output is real, and in Spanish where `disco.py` writes it, with two clarifications:

- **The four mounts come from another run, with the same disk.** `ejemplo/montajes.txt` was made in GitHub's CI, in a Debian 13 container with the server's kernel, 7.0.0-1018-aws, and not in a full Debian 13. That `directo.img` doesn't mount is what happened there; with another kernel it may be different. Everything there runs as root, without `sudo`, and the lab's folder is `/copia/lab`. The `/dev/loop` number and the seconds that `dmesg` shows in square brackets change on every machine.
- **The files in `archivos.txt` were taken out with `debugfs`**, which reads the image without mounting it and without completing the journal, and not with `cp`.

That Ubuntu brings `dd` and `sha256sum` from another project, uutils, and not the GNU ones that Debian 13 brings. The hashes don't depend on that.

## If something fails

- **“I can't find mke2fs” or “debugfs”**: you aren't on Linux or the `e2fsprogs` package is missing. Use the saved output.
- **“trabajo/ already exists”**: to start again, rename that folder.
- **“Permission denied” in `dd`**: you swapped `if=` and `of=`. The original was saved. Correct the command.
- **“a password is required” or “is not in the sudoers file”**: your account can't use `sudo`. Use one that can, or the saved output.
- **A step failed with something mounted**: run `sudo umount trabajo/montaje`. Then `losetup --list`, look for your copy's line and release that device with `sudo losetup --detach /dev/loopN`, with its number.
- **“target is busy” when unmounting**: there is a terminal or a window open in `trabajo/montaje`. Close it or leave the folder.
- **`mount` says “mount point does not exist”**: `mkdir trabajo/montaje` is missing.
- **`directo.img` mounted**: look at it with `losetup --list`. If that copy was already in `BACK-FILE`, a device was left over from before, and it allowed writing. Release it, delete `directo.img` and repeat the step.
- **“its journal is still pending”**: that copy wasn't mounted, or it was mounted on a read-only device. Delete it and repeat the step.
- **The original changed**: that can't be fixed. Note what you did, rename `trabajo/` and start again. In a real case it is noted too.
- **The messages from `cmp` or `mount` come out in another language**: your system is in that language. They say the same.

To finish, check with `losetup --list` that no device is left with files from `trabajo/`. Then you can delete that folder.

## Maintenance

`bash probar.sh` runs with an ordinary user, without `sudo`, in less than a minute. It creates disks, tests different valid submissions and rejects those with foreseeable errors. There the mounts are imitated with `e2fsck`.

In CI it also runs the practice's command blocks, exactly as published, in a Debian 13 container where things do get mounted. It does so twice: with a new disk and with the one in `ejemplo/`. For the latter it shows the complete output, with the kernel version. A container uses the kernel of the machine it runs on: there it is the GitHub server's, not Debian 13's. Whoever publishes has to check that this part passed. The practice in a virtual machine with Debian 13 wasn't tested end to end. Windows and macOS weren't tested either.
