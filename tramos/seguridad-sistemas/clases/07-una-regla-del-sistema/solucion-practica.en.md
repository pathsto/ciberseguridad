---
original: f298dbac15d6
---
# Solution: a profile for the report program

## Parts 1 and 2

- **Which profile applies** depends on the program’s path. It does not depend on the account, although ordinary permissions still hold.
- **The modes:** enforce applies the rules and writes down the attempts; complain only writes them down.
- **Using it in every way:** the log shows what ran. What nobody did during the test is missing from the profile.
- **The nests:** `cat` with your account fails because the folder is root’s and nobody else can enter. With `sudo` it works: root is the owner, and besides it skips those permissions.

A first profile that comes from the note has two rules: `/srv/anillado/planillas/*.csv r,` and `/srv/anillado/informes/resumen.txt w,`. The program works, because in complain nothing is stopped.

## Part 3

| Path | `denied_mask` | Needed? | Rule |
| --- | --- | --- | --- |
| `/srv/anillado/planillas/` | `r` | Yes: the program asks for the list of files | `/srv/anillado/planillas/ r,` |
| `/etc/anillado/especies.csv` | `r` | Yes: the species names | `/etc/anillado/especies.csv r,` |
| `/srv/anillado/informes/resumen.txt.nuevo` | `c`, and then `r` | Yes: it builds the report there | `… rw,` |
| `/srv/anillado/nidos/ubicaciones.csv` | `r` | No | None |

- **Ten lines, three for each file read.** You cannot be sure they are all there: ten is exactly the most the kernel writes in one go. And one was missing. In the second round `rename_src` appears, which was lost in the first.
- **The nests** are read in `mirar_nidos`. The comment says it was left over from an earlier version, and the report does not use that data: it only shows how many locations it read.
- **Where writing is not enough:** `resumen.txt.nuevo`. At the end, `os.replace` renames it to `resumen.txt`. For that AppArmor also asks to read the source file.
- **The probe in complain** gives `sí` for all twelve. The profile does not protect from anything yet.

If you added `rw` in one go, you got there in two rounds. That is fine too.

## Part 4

A profile that is enough:

```text
abi <abi/4.0>,
include <tunables/global>

profile anillado-resumen /opt/anillado/resumen.py {
  include <abstractions/base>
  include <abstractions/python>

  /opt/anillado/resumen.py r,
  /srv/anillado/planillas/ r,
  /srv/anillado/planillas/*.csv r,
  /etc/anillado/especies.csv r,
  /srv/anillado/informes/resumen.txt.nuevo rw,
  /srv/anillado/informes/resumen.txt w,
}
```

There are other valid forms. For example, `/srv/anillado/informes/resumen.txt* rw,` instead of the last two, or adding `deny /srv/anillado/nidos/** r,`. With that last one, the attempt stops appearing in the log: it is quieter, and you also find out less.

- **The program does not stop:** `mirar_nidos` catches the error. It shows `nidos: no se pudo leer (Permission denied)` and the report comes out all the same.
- **The comparison:** both commands run as root and the file is the same. The program changes. `cat` does not have this profile.
- **`/etc/shadow` and the network** fail because nobody allowed them. You did not have to think of them.
- **`leer-usr-lib`** comes from `abstractions/base`, which lets the libraries in `/usr/lib` be read. An abstraction is permission too: it is worth opening it and looking at what it brings.
- **With the `chmod`** the program still does not read the nests. The owner now allows it; the profile does not. On the other hand, any account can now read them with another program: that is why you had to go back.

**What `check.sh` proves:** that the profile is loaded in enforce, that the report comes out and that those tests fail. **What it does not:** that the profile is enough for what the program does another day, or that it is the smallest possible.

## Part 5

| Command | Does it read the nests? |
| --- | --- |
| `resumen.py` | No |
| `atajo.py` | No |
| `copia.py` | **Yes** |
| `python3 -I resumen.py` | **Yes** |

- **The copy:** the profile is tied to `/opt/anillado/resumen.py`, and `/opt/anillado/copia.py` was executed. The content is the same, but the kernel compares the path. The link, in contrast, leads to the original file, and that is the path that counts.
- **What they have in common:** in both, a file that no profile names was executed. In the last one, `python3`.
- **`/opt/anillado/*.py`** reaches the copies in that folder. The rule that lets the program be read would have to change too. A copy in `/tmp` is left outside all the same. But whoever can make it and run it as root is already root without a profile: they don’t need the copy. The confined program cannot, because it has no permission to write it or to execute it.
- **In `cron`** the path has to go: `/opt/anillado/resumen.py`, not `python3 /opt/anillado/resumen.py`.

## Part 6

**Who stopped it:** `muelle.png`, the profile. `prestado.tif`, the owner. `donantes.csv`, the profile.

1. **False.** `prestado.tif` has no line, and the profile allows it through `*.tif`. In B it is Delia’s `rw-------`, and the program runs as `mapoteca`. The same message serves for both brakes.
2. **False.** It does not fix `prestado.tif`, because the profile does not give permissions. And it opens too much: it lets `donantes.csv` be read and removes the profile’s brake on writing to the originals.
3. **Correct.** `*` does not cross a slash, so `miniaturas/*.png` does not reach `siglo-xix/muelle.png`. The folder is `mapoteca`’s: the owner already allows it.
4. **It does not hold up.** The log says the program tried to read it, not that it needs it. Making thumbnails of maps does not need a list of donors. You have to find out why it opens it.
5. **False, with two true parts.** It could read `prestado.tif`, and the profile would still limit her, because it goes with the program. But `miniaturas` belongs to the `mapoteca` account and nobody else can write there: no thumbnail would come out.

**What to change:** the rule for `siglo-xix`. `/srv/mapoteca/miniaturas/*/*.png w,` also works if there are going to be more periods. I would ask Delia whether she wants it digitised; if she says yes, she should give the `mapoteca` account read permission. I would not add `donantes.csv`.

**The tests:** run the program with a map from that period, and `muelle.png` appears. Then, that it still cannot read `donantes.csv`, with its `DENIED` line.

**What is not known:** why it opens `donantes.csv`; whether there were other failures that night that did not reach the log; whether there are more folders or tasks that did not run last night.

We ran this case in the lab: with the rule from point 3, `muelle.png` is created and the other two failures remain. With Delia’s account no thumbnail is created and `donantes.csv` leaves the same line.
