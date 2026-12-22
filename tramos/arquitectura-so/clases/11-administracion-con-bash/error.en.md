---
original: 57dd3e84fca4
---
# The nephew’s quick guide

Fictional case. The nephew left Tomás this guide for writing administration scripts on the hardware store’s server. It’s well organized and sounds confident. **Three of the nine statements are wrong.**

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the minimal test** that shows it on your virtual machine: a command, what you expect it to give and what it gave. For the correct ones, write what supports them.

> **Quick guide to Bash scripts**
>
> 1. `bash estado.sh` runs even if the file has no `x` for anyone: Bash opens it to read it, like any text, and for that the `r` is enough.
> 2. `./estado.sh` gives “Permission denied” if the file has no `x`, even if you have the `r`: to execute a file, the kernel requires the `x`.
> 3. `$#` doesn’t count `$0`: with `./estado.sh /srv/ferreteria` it’s 1, and with `./estado.sh` alone, 0.
> 4. To go through a folder, `for f in $(ls /srv/ferreteria)` works: `ls` writes one name per line, and each name reaches `f` whole.
> 5. `"$carpeta"/*` doesn’t include names that start with a dot: to see them you need `ls -a`, `find` or the `dotglob` option.
> 6. If the script ends with `echo "Listo"` and doesn’t call `exit`, it exits with 0 even if an earlier `stat` failed: the status of the last command is what remains.
> 7. If `[ -d "$1" ]` is false, the folder doesn’t exist: the script can write “doesn’t exist” with certainty and end with `exit 1`.
> 8. With the warnings written with `echo ... >&2`, `./estado.sh /srv/ferreteria > informe.txt` leaves them on the screen and not in the report.
> 9. With `sudo`, `[ -r "$archivo" ]` answers for the person who typed `sudo`, who is stored in `SUDO_USER`.

Tomás is going to use this guide for tomorrow’s report: whatever you don’t correct, he’ll believe.
