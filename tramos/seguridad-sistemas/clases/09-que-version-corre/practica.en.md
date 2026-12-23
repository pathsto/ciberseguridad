---
original: b817dbffbad7
---
# Three questions with evidence

The practice adds up to 185 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README, `man` and the linked pages. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and write it down:

- **With a virtual machine:** your own, with Debian 13. You do everything with your user, without changing system files. `sudo` appears only for updating.
- **Without a virtual machine:** you write the same commands and the same predictions, and use the saved outputs at the end. Next to each result write “read”, not “ran”.

Don’t open the saved outputs before writing your prediction. **If a step fails**, don’t go on to the next: write down the command and the message, and look at “If something fails” in the lab README. If it doesn’t work out in 15 minutes, use the saved output for that step and carry on.

The lab’s programs and messages are in Spanish. `salida` means “exit code”, `bien` means “right”, `REVISAR` means “look again” and `NO PUDE` means “I couldn’t check”.

## 1. Set up and read (25 min)

1. Get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) on the virtual machine, unzip it and use `cd` to go into `tramos/seguridad-sistemas/labs/09-que-version-corre`. Stay in that folder until the end.
2. Run `bash preparar.sh`. It creates `trabajo/`, with eight cases for part 4.
3. Bring the machine up to date with `sudo apt update` and `sudo apt upgrade`. If your account can’t use `sudo`, open a separate root terminal with `su -` for those two. If you don’t want to upgrade now, run only the first: the practice works just as well, and your answers may be different.
4. Read [§6.6 of The Debian Administrator’s Handbook](https://debian-handbook.info/browse/en-US/stable/sect.package-authentication.html), up to the box about trusted keys. Answer:
   - Which file is signed, and what does it have inside?
   - What does the handbook say about signatures on binary packages?
   - It’s the edition for Debian 11. In Debian 13, Debian’s keys are also in `/usr/share/keyrings/`, which is the folder you’ll use: look for `debian-archive-keyring.gpg` there with `ls /usr/share/keyrings/`.
5. In [Debian’s security FAQ](https://www.debian.org/security/faq), read “Why are you fiddling with an old version of that package?” and the next one, about the version number. Which two ways does it give to find out whether your version is secure?

**To pick up later:** save your five answers.

## 2. Where does it come from? (35 min)

You’re going to work with `sudo`, the program. If you don’t have it installed, use `bash` instead in this part.

1. Look at which version you have and who offers it:

   ```sh
   apt-cache policy sudo
   ```

   `Candidate` is the version `apt` would download now. Find that number in the list below it. On the line that follows it, after the address, is the **branch**: `trixie-security/main` or `trixie/main`. Save it in a variable, without the `/main`. If it’s the other one, change it. The installed version is the one marked with `***`: if you didn’t upgrade, it may be a different one, and it’s the one you’ll use in part 3.

   ```sh
   rama=trixie-security
   ```

2. `apt` keeps the indexes it downloaded in `/var/lib/apt/lists`. Copy the one for that branch. The `*` stands for the start of the name, which is the mirror’s address:

   ```sh
   cp /var/lib/apt/lists/*_dists_${rama}_InRelease trabajo/indice/InRelease
   head -n 12 trabajo/indice/InRelease
   ```

3. **The prediction.** You’re going to check the signature of three files. For each one, write down whether it will verify and why:

   | File | What it has | Does it verify? Why? |
   | --- | --- | --- |
   | `InRelease` | The index, untouched | |
   | `alterado` | One letter changed in a signed line | |
   | `agregado` | A new line before the first marker | |

4. Check the first one:

   ```sh
   sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado --cleartext trabajo/indice/InRelease; echo "salida: $?"
   ```

   | Part | What it does |
   | --- | --- |
   | `--keyring` | Which public keys to compare with: Debian’s |
   | `--output` | Where to leave the signed text, without the markers or anything outside them |
   | `--cleartext` | The file to check, with the text and the signature together |
   | `echo "salida: $?"` | Shows the exit code: 0 means it verified |

   The long lines are the fingerprints of the keys that signed.
5. Build the other two. `sed` copies the file changing one letter, and `diff` shows the difference:

   ```sh
   sed 's/^Label: Debian/Label: Debiam/' trabajo/indice/InRelease > trabajo/indice/alterado
   diff trabajo/indice/InRelease trabajo/indice/alterado
   { echo 'Label: Otra cosa'; cat trabajo/indice/InRelease; } > trabajo/indice/agregado
   ```

6. Repeat the command from step 4 with each one. Change both names: `alterado` with `--output trabajo/indice/firmado-2`, and `agregado` with `--output trabajo/indice/firmado-3`. Compare with your table.
7. Look at what was left in the output files. One of the two answers is a surprise:

   ```sh
   grep '^Label' trabajo/indice/firmado-2
   grep '^Label' trabajo/indice/firmado-3
   ```

   Is it enough for the output file to exist for you to use it? What do you have to look at first?
8. Run `bash check.sh firma`.
9. **Follow the chain to the package.** You still have to go from the index to the `Packages` list and from there to the `.deb`. `arq` holds your machine’s architecture, for example `amd64`:

   ```sh
   arq=$(dpkg --print-architecture)
   sha256sum /var/lib/apt/lists/*_dists_${rama}_main_binary-${arq}_Packages
   grep " main/binary-${arq}/Packages$" trabajo/indice/firmado
   apt-get download sudo
   sha256sum sudo_*.deb
   apt-cache show --no-all-versions sudo | grep -E '^(Version|Filename|SHA256):'
   ```

   `apt-get download` downloads the package to this folder and doesn’t install it. Which two pairs of hashes have to match? Which of the commands uses a file that already passed the signature check? If `grep` shows two lines for the list, the one with the short hash is from an old algorithm: compare the long one.
10. Delete the downloaded package with `rm sudo_*.deb`.

Without a virtual machine: **outputs A**, for steps 1 to 7, and **outputs B**, for step 9.

**To pick up later:** save the table and the two pairs of hashes. The variables `rama` and `arq` are lost when you close the terminal; after this part you don’t need them.

## 3. Does it have the fix? (40 min)

1. Look at the version of the package and of its source:

   ```sh
   dpkg-query -W -f '${Package} ${Version} | ${source:Package} ${source:Version}\n' sudo login sqv
   ```

   `-W` queries what’s installed and `-f` says what to show. They go in single quotes so that the terminal doesn’t touch the `$`. In which of the three does the package’s version not work for comparing with the tracker?
2. **Three flaws and four machines.** Use the dated copy below. Fill in the table by hand, with yes or no: does the flaw reach that machine? Write down which row you used.

   | Machine | `sudo` installed | CVE-2025-32463 | CVE-2026-155918 | CVE-2026-96512 |
   | --- | --- | --- | --- | --- |
   | A, Debian 13 (`trixie`) | `1.9.16p2-3+deb13u5` | | | |
   | B, Debian 13 (`trixie`) | `1.9.16p2-3+deb13u9` | | | |
   | C, Debian testing (`forky`) | `1.9.17p2-13` | | | |
   | D, Debian 12 (`bookworm`) | `1.9.13p3-1+deb12u4` | | | |

   **Dated copy: the tracker’s table of fixes, 23 December 2026.** These are the data from the pages for [CVE-2025-32463](https://security-tracker.debian.org/tracker/CVE-2025-32463), [CVE-2026-155918](https://security-tracker.debian.org/tracker/CVE-2026-155918) and [CVE-2026-96512](https://security-tracker.debian.org/tracker/CVE-2026-96512), with only the Debian releases needed here:

   | CVE | What it’s about | `bookworm` | `trixie` | `(unstable)` |
   | --- | --- | --- | --- | --- |
   | CVE-2025-32463 | The option to change the root folder made it possible to become administrator. “Before 1.9.17p1” | `(not affected)` | no row | `1.9.16p2-3` |
   | CVE-2026-155918 | Settings that `sudo` reads from a service called SSSD could be lost. “1.8.6 through 1.9.17p2” | no row | `1.9.16p2-3+deb13u8` | `(unfixed)` |
   | CVE-2026-96512 | A rule with an expiry could stay valid for some extra hours | no row | `1.9.16p2-3+deb13u5` | `1.9.17p2-9` |

3. Use `dpkg` to check the cells where you compared two numbers. For example, machine A with CVE-2026-155918:

   ```sh
   dpkg --compare-versions 1.9.16p2-3+deb13u5 lt 1.9.16p2-3+deb13u8; echo "salida: $?"
   ```

   Before each one, write the question in words and which code you expect.
4. Which machine has the highest number? Is it the one in the best shape?
5. **Your machine.** Compare your version of `sudo` with the right row for CVE-2026-155918. Write the conclusion in one sentence, with the evidence. If you don’t have `sudo` installed, do it with machine B.
6. **A package you choose.** Pick one you have installed, for example `openssl`, `libc6` or `curl`, and find its source with the command from step 1. Open `https://security-tracker.debian.org/tracker/source-package/` followed by that name. Pick a CVE from the list, open its page and decide whether it reaches your version. Write down the date, the row you used and the comparison. If the list has none, pick another package.

   Without a connection or without a virtual machine, do it with this copy for `xz-utils` from 23 December 2026. The installed version is `5.8.1-1+deb13u2`, on `trixie`:

   | CVE | `bookworm` | `trixie` | `(unstable)` |
   | --- | --- | --- | --- |
   | [CVE-2026-34743](https://security-tracker.debian.org/tracker/CVE-2026-34743), “prior to version 5.8.3” | `5.4.1-1+deb12u1` | `5.8.1-1+deb13u1` | `5.8.3-1` |
   | [CVE-2024-3094](https://security-tracker.debian.org/tracker/CVE-2024-3094), the malicious code from reading 1 | `(not affected)` | no row | `5.6.1+really5.4.5-1` |

   In the second one, what does it mean that the fix is called `5.6.1+really5.4.5`?

Without a virtual machine: **outputs C**, for steps 1 and 3. For step 5, use the version in that output.

**To pick up later:** save the completed table and your two conclusions.

## 4. Eight machines (25 min)

Fictional case. The cooperative has eight machines. The programs and the flaws are invented; the rules are the real ones.

1. Open `trabajo/casos.txt`. For each case write on paper which row counts, which two numbers you compare and your answer: does the flaw reach the installed version? In the file, `versión del paquete` is the package’s version, `versión del paquete fuente` is the source package’s, and `aviso del proyecto original` is the original project’s notice: `anterior a` means “before” and `hasta … inclusive`, “up to and including”.
2. Write `si` or `no` (`yes` works too) after the colon in `trabajo/respuestas.txt`, for example with `nano trabajo/respuestas.txt`.
3. **The prediction.** Write down which ones you have doubts about. Only now use `dpkg --compare-versions` on those.
4. Run `bash check.sh versiones`. If it names a case, don’t just flip the answer: find which step failed, the row or the comparison.

Without a virtual machine: use the eight cases in **outputs F** and answer them on paper. The solution has them worked out.

**To pick up later:** save the cases you got wrong, with the reason.

## 5. Is it what’s running? (35 min)

`balanza` (“scale”) stands in for the cooperative’s service: a program that stays running. It’s a copy of `sleep`, which does nothing for the number of seconds you give it.

1. Copy it and start it. The `&` leaves it running and gives you the terminal back, and `$!` is the number of the last process you started that way:

   ```sh
   cp /usr/bin/sleep trabajo/programa/balanza
   trabajo/programa/balanza 100000 &
   pid=$!
   ls -l /proc/$pid/exe
   sha256sum /proc/$pid/exe trabajo/programa/balanza
   ```

2. Prepare the “new version”: it’s the same program with a line added at the end. It doesn’t change what it does; it’s enough for its hash to be different.

   ```sh
   cp /usr/bin/sleep trabajo/programa/balanza.nueva
   echo 'version 2' >> trabajo/programa/balanza.nueva
   ```

3. **The prediction.** You’re going to put the new one in the old one’s place with `mv`. Write down what `ls -l /proc/$pid/exe` and the two hashes will show afterwards. Will they be the same?
4. Check it:

   ```sh
   mv trabajo/programa/balanza.nueva trabajo/programa/balanza
   ls -l /proc/$pid/exe
   sha256sum /proc/$pid/exe trabajo/programa/balanza
   ```

   Which of the two hashes is the version doing the work?
5. Restart it and look again. What changed besides the hash?

   ```sh
   kill $pid
   trabajo/programa/balanza 100000 &
   pid=$!
   ls -l /proc/$pid/exe
   sha256sum /proc/$pid/exe trabajo/programa/balanza
   ```

6. Run `bash check.sh proceso`.
7. **Now, a library.** `balanza` uses `libc`, like nearly every program. You’re going to give it a copy of its own. `ldd` says where the system’s one is, `awk` keeps the path, and `LD_LIBRARY_PATH` asks the program to look in your folder first:

   ```sh
   cp "$(ldd /usr/bin/sleep | awk '/libc\.so/ {print $3}')" trabajo/programa/libc.so.6
   kill $pid
   LD_LIBRARY_PATH=$PWD/trabajo/programa trabajo/programa/balanza 100000 &
   pid=$!
   grep -m1 'libc\.so' /proc/$pid/maps
   ```

8. **The prediction.** You replace the library and don’t touch the program. What will `exe` say? And `maps`?

   ```sh
   cp trabajo/programa/libc.so.6 trabajo/programa/libc.nueva
   mv trabajo/programa/libc.nueva trabajo/programa/libc.so.6
   ls -l /proc/$pid/exe
   grep -m1 'libc\.so' /proc/$pid/maps
   ```

   Run `bash check.sh proceso`. Then restart it with the commands from step 7, without the `cp`, and run it again.
9. **Does it happen with the real `apt`?** Look at **outputs E**, on both routes. They were obtained by leaving `sleep` running while `apt` reinstalled two packages. Which two old files are still in use? What would have to be done if it were a service?
10. Close the balanza with `kill $pid`.

Without a virtual machine: **outputs D**.

**To pick up later:** save the outputs from before and after. With this you have the three answers: write each one with its evidence. When you finish the class, delete the `trabajo` folder.

## 6. The gliding club’s bookings (25 min)

On paper and **without help**. Fictional case.

A gliding club takes the bookings for its gliders on a machine with Debian 13. Two services, `reservas` and `meteo`, use the library `libplaneo` and load it when they start. On Wednesday 2 December a CVE comes out for that library. On Thursday 3, at 10:00, someone gathers these records:

| | Record |
| --- | --- |
| A | The tracker’s table of fixes: `bookworm 1.2.9-1+deb12u4`, `trixie 1.4.2-2+deb13u10`, `(unstable) 1.6.0-1`. The original project says “fixed in 1.6.0” |
| B | `dpkg-query`: source `libplaneo 1.4.2-2+deb13u10` |
| C | `apt` log: on Wednesday, from 22:10:05 to 22:10:25, it went from `1.4.2-2+deb13u9` to `1.4.2-2+deb13u10`, without errors |
| D | `reservas` started on Monday 30 November at 8:00 and wasn’t restarted. Its `exe` shows `/usr/bin/reservas`. Nobody saved its `maps` |
| E | `meteo` started on Wednesday at 22:10:40. Neither its `exe` nor its `maps` shows `(deleted)` |
| F | The machine hasn’t been rebooted since October |

This is the report going round:

1. “1.4.2 is earlier than 1.6.0: the installed library still has the flaw.”
2. “`reservas` is covered: its program doesn’t say `(deleted)`.”
3. “`meteo` already uses the library with the fix.”
4. “Nobody took advantage of the flaw against `reservas`.”
5. “The fix doesn’t count in any service until the machine is rebooted.”

Hand in:

- a verdict on each point and which record it rests on: **correct** if the records show it, **wrong** if one contradicts it, **unsupported** if none shows it or contradicts it;
- the three answers, for `reservas`: where it comes from, whether it has the fix and whether it’s what’s running. If evidence is missing for any of them, say which;
- what you’d do, with the command, and what output you expect afterwards;
- what you can’t know from these records.

**To pick up later:** save your verdict before opening the solution.

## Saved outputs

These are real outputs from the lab, run by its `probar.sh` on 23 December 2026 inside a Debian 13 container, with its own `apt`, `sqv` and keys. In the paths, the temporary folder was replaced with `/home/vos/09-que-version-corre`. The `check.sh` lines come without the command.

**Outputs A.** The signature:

```text
$ apt-cache policy sudo
sudo:
  Installed: 1.9.16p2-3+deb13u9
  Candidate: 1.9.16p2-3+deb13u9
  Version table:
 *** 1.9.16p2-3+deb13u9 500
        500 http://deb.debian.org/debian-security trixie-security/main amd64 Packages
        100 /var/lib/dpkg/status
     1.9.16p2-3+deb13u5 500
        500 http://deb.debian.org/debian trixie/main amd64 Packages
$ head -n 12 trabajo/indice/InRelease
-----BEGIN PGP SIGNED MESSAGE-----
Hash: SHA256

Origin: Debian
Label: Debian-Security
Suite: stable-security
Version: 13
Codename: trixie-security
Date: Wed, 23 Dec 2026 17:04:23 UTC
Valid-Until: Wed, 30 Dec 2026 17:04:23 UTC
Acquire-By-Hash: yes
Architectures: amd64 arm64 armel armhf i386 ppc64el riscv64 s390x
$ sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado --cleartext trabajo/indice/InRelease; echo "salida: $?"
05AB90340C0C5E797F44A8C8254CF3B5AEC0A8F0
5E04A1E3223A19A20706E20F9904613D4CCE68C6
salida: 0
$ sed 's/^Label: Debian/Label: Debiam/' trabajo/indice/InRelease > trabajo/indice/alterado
$ diff trabajo/indice/InRelease trabajo/indice/alterado
5c5
< Label: Debian-Security
---
> Label: Debiam-Security
$ sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado-2 --cleartext trabajo/indice/alterado; echo "salida: $?"
Verifying signature:
           Message has been manipulated
Verifying signature:
           Message has been manipulated
salida: 1
$ { echo 'Label: Otra cosa'; cat trabajo/indice/InRelease; } > trabajo/indice/agregado
$ sqv --keyring /usr/share/keyrings/debian-archive-keyring.gpg --output trabajo/indice/firmado-3 --cleartext trabajo/indice/agregado; echo "salida: $?"
05AB90340C0C5E797F44A8C8254CF3B5AEC0A8F0
5E04A1E3223A19A20706E20F9904613D4CCE68C6
salida: 0
$ grep '^Label' trabajo/indice/firmado-2
Label: Debiam-Security
$ grep '^Label' trabajo/indice/firmado-3
Label: Debian-Security
```

**Outputs B.** The chain of hashes. The package had already been downloaded:

```text
$ dpkg --print-architecture
amd64
$ sha256sum /var/lib/apt/lists/deb.debian.org_debian-security_dists_trixie-security_main_binary-amd64_Packages
f38618451b33f2e51cae52412a7bfda2766f15fbedff79ff635813ca84c7075e  /var/lib/apt/lists/deb.debian.org_debian-security_dists_trixie-security_main_binary-amd64_Packages
$ grep ' main/binary-amd64/Packages$' trabajo/indice/firmado
 f38618451b33f2e51cae52412a7bfda2766f15fbedff79ff635813ca84c7075e  2265152 main/binary-amd64/Packages
$ ls sudo_*.deb
sudo_1.9.16p2-3+deb13u9_amd64.deb
$ sha256sum sudo_*.deb
890f4df01c8d753988a4a11a950a34f7e8537e5406605b5451f6293efa4f94af  sudo_1.9.16p2-3+deb13u9_amd64.deb
$ apt-cache show --no-all-versions sudo | grep -E '^(Version|Filename|SHA256):'
Version: 1.9.16p2-3+deb13u9
Filename: pool/updates/main/s/sudo/sudo_1.9.16p2-3+deb13u9_amd64.deb
SHA256: 890f4df01c8d753988a4a11a950a34f7e8537e5406605b5451f6293efa4f94af
```

**Outputs C.** The version:

```text
$ dpkg-query -W -f '${Package} ${Version} | ${source:Package} ${source:Version}\n' sudo login sqv
login 1:4.16.0-2+really2.41.5-0+deb13u1 | util-linux 2.41.5-0+deb13u1
sqv 1.3.0-3+b2 | rust-sequoia-sqv 1.3.0-3
sudo 1.9.16p2-3+deb13u9 | sudo 1.9.16p2-3+deb13u9
$ dpkg --compare-versions "$(dpkg-query -W -f '${source:Version}' sudo)" ge 1.9.16p2-3+deb13u8; echo "salida: $?"
salida: 0
```

**Outputs D.** `balanza`, in the order of part 5. `$pid` becomes the number in the answer:

```text
$ cp /usr/bin/sleep trabajo/programa/balanza
$ trabajo/programa/balanza 100000 &   (pid=612)
$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/612/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza
$ sha256sum /proc/$pid/exe trabajo/programa/balanza
0637e6d47579929cb72efa46f361861b319d62c62fe8a9d10731fd7655eb5936  /proc/612/exe
0637e6d47579929cb72efa46f361861b319d62c62fe8a9d10731fd7655eb5936  trabajo/programa/balanza
$ mv trabajo/programa/balanza.nueva trabajo/programa/balanza
$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/612/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza (deleted)
$ sha256sum /proc/$pid/exe trabajo/programa/balanza
0637e6d47579929cb72efa46f361861b319d62c62fe8a9d10731fd7655eb5936  /proc/612/exe
9057aa65f2dbfaf081ed106d2a25eae867de60a6f35bfee12d82e1164abd6db2  trabajo/programa/balanza
REVISAR  proceso: hay archivos viejos en uso en 612 (el programa)

$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/645/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza
$ sha256sum /proc/$pid/exe trabajo/programa/balanza
9057aa65f2dbfaf081ed106d2a25eae867de60a6f35bfee12d82e1164abd6db2  /proc/645/exe
9057aa65f2dbfaf081ed106d2a25eae867de60a6f35bfee12d82e1164abd6db2  trabajo/programa/balanza
bien     proceso: 645 usa los archivos que están ahora en la carpeta

$ ldd /usr/bin/sleep | awk '/libc\.so/ {print $3}'
/lib/x86_64-linux-gnu/libc.so.6
$ grep -m1 "libc\.so" /proc/$pid/maps
7f2fb1433000-7f2fb145b000 r--p 00000000 00:32 4734408                    /home/vos/09-que-version-corre/trabajo/programa/libc.so.6
bien     proceso: 683 usa los archivos que están ahora en la carpeta
$ mv trabajo/programa/libc.nueva trabajo/programa/libc.so.6
$ ls -l /proc/$pid/exe
lrwxrwxrwx 1 1001 1001 0 Dec 23 19:03 /proc/683/exe -> /home/vos/09-que-version-corre/trabajo/programa/balanza
$ grep -m1 "libc\.so" /proc/$pid/maps
7f2fb1433000-7f2fb145b000 r--p 00000000 00:32 4734408                    /home/vos/09-que-version-corre/trabajo/programa/libc.so.6 (deleted)
REVISAR  proceso: hay archivos viejos en uso en 683 (una biblioteca)
bien     proceso: 709 usa los archivos que están ahora en la carpeta
```

**Outputs E.** `apt` reinstalls `coreutils`, which includes `sleep`, and `libc6`, with a `sleep` running. First before, then once it finished:

```text
$ cat /evidencia/antes.txt
lrwxrwxrwx 1 root root 0 Dec 23 19:16 /proc/8/exe -> /usr/bin/sleep
7fb4b3515000-7fb4b353d000 r--p 00000000 00:34 4729690                    /usr/lib/x86_64-linux-gnu/libc.so.6
$ cat /evidencia/despues.txt
lrwxrwxrwx 1 root root 0 Dec 23 19:16 /proc/8/exe -> /usr/bin/sleep (deleted)
7fb4b3515000-7fb4b353d000 r--p 00000000 00:34 4729690                    /usr/lib/x86_64-linux-gnu/libc.so.6 (deleted)
```

**Outputs F.** The eight cases of round 8:

```text
CASO 1. Equipo con Debian trixie, paquete zumbido
  versión del paquete          13.4-1
  versión del paquete fuente   13.4-1
  aviso del proyecto original  corregido en el paquete 1:4.0-2
  el rastreador dice           Release      Fixed Version
                               (unstable)   1:4.0-2

CASO 2. Equipo con Debian trixie, paquete melario
  versión del paquete          4.2-1+deb13u9
  versión del paquete fuente   4.2-1+deb13u9
  aviso del proyecto original  anterior a 4.3
  el rastreador dice           Release      Fixed Version
                               trixie       4.2-1+deb13u10
                               (unstable)   4.3-1

CASO 3. Equipo con Debian forky, paquete propoleo
  versión del paquete          2.6.0-4
  versión del paquete fuente   2.6.0-4
  aviso del proyecto original  hasta 2.6.0 inclusive
  el rastreador dice           Release      Fixed Version
                               trixie       2.4.4-2+deb13u1
                               (unstable)   (unfixed)

CASO 4. Equipo con Debian trixie, paquete colmenar
  versión del paquete          2.8.4-2+deb13u2
  versión del paquete fuente   2.8.4-2+deb13u2
  aviso del proyecto original  anterior a 2.9.0
  el rastreador dice           Release      Fixed Version
                               bookworm     2.4.1-1+deb12u3
                               trixie       2.8.4-2+deb13u2
                               (unstable)   2.9.0-1

CASO 5. Equipo con Debian trixie, paquete ahumador
  versión del paquete          2.5.4-1~deb13u1
  versión del paquete fuente   2.5.4-1~deb13u1
  aviso del proyecto original  anterior a 2.5.4
  el rastreador dice           Release      Fixed Version
                               trixie       2.5.4-1~deb13u1
                               (unstable)   2.5.4-1

CASO 6. Equipo con Debian trixie, paquete panalsync
  versión del paquete          2.4.1-3+deb13u3
  versión del paquete fuente   2.4.1-3+deb13u3
  aviso del proyecto original  anterior a 2.5.0
  el rastreador dice           Release      Fixed Version
                               trixie       2.4.1-3+deb13u3
                               (unstable)   2.5.0-1

CASO 7. Equipo con Debian bookworm, paquete piquera
  versión del paquete          2.4.2-5
  versión del paquete fuente   2.4.2-5
  aviso del proyecto original  anterior a 2.7.1
  el rastreador dice           Release      Fixed Version
                               bookworm     (not affected)
                               (unstable)   2.7.1-1

CASO 8. Equipo con Debian trixie, paquete trashumar
  versión del paquete          1:4.2.0-7+really2.14.5-1
  versión del paquete fuente   2.14.5-1
  aviso del proyecto original  anterior a 2.14.6
  el rastreador dice           Release      Fixed Version
                               (unstable)   2.14.5-2
```

> **Source:** the readings in part 1 are [The Debian Administrator’s Handbook, §6.6](https://debian-handbook.info/browse/en-US/stable/sect.package-authentication.html), by Raphaël Hertzog and Roland Mas, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/), and [Debian’s security FAQ](https://www.debian.org/security/faq), which is only linked. The versions in the dated copies are data from [Debian’s security tracker](https://security-tracker.debian.org/tracker/), read on 23 December 2026; the descriptions are our own, except for what’s in quotation marks. The programs’ options, from [sqv(1)](https://manpages.debian.org/trixie/sqv/sqv.1.en.html) and [dpkg-query(1)](https://manpages.debian.org/trixie/dpkg/dpkg-query.1.en.html). The lab and the cases are our own.
