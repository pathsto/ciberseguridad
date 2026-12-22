---
original: ce3a14e02a9e
---
# Solution: the nephew’s quick guide

The wrong ones are **4**, **7** and **9**.

## The three wrong ones

**4. `for f in $(ls /srv/ferreteria)` isn’t safe.** It’s true that `ls`, when its output goes to another program, writes one name per line. But `$(...)` without quotes goes through word splitting, and Bash splits on spaces, tabs and newlines, not only on newlines. In our own test, with a folder `lista de precios` in the tree:

```text
$ for f in $(ls /srv/ferreteria); do echo "[$f]"; done
[lista]
[de]
[precios]
[pedidos]
[precios]
[stock.txt]
[sueldos.txt]
```

Besides, `ls` gives the names without the path: `f` is `pedidos`, not `/srv/ferreteria/pedidos`, and the script would look for them in the folder it was launched from. **Minimal test:** create `~/prueba-estado/"precios viejos"` and compare `for f in $(ls ~/prueba-estado); do echo "[$f]"; done` with `for f in ~/prueba-estado/*; do echo "[$f]"; done`. The second gives each name whole and with its path, because filename expansion doesn’t go through word splitting. **What you needed to notice:** the fact is true, the conclusion isn’t; word splitting doesn’t look only at newlines.

**7. A false `-d` doesn’t prove the folder doesn’t exist.** `-d` is false if the path doesn’t exist, if it exists and isn’t a folder, and also if the kernel didn’t let the account reach it because it lacks the `x` on some folder on the path. **Minimal test**, with your account and without `sudo`: `[ -d /srv/ferreteria/pedidos/prueba.txt ]; echo $?` gives 1, the same as with a name that doesn’t exist, but `stat /srv/ferreteria/pedidos/prueba.txt` says `Permission denied`, not `No such file or directory` (if you created another name in `pedidos` in class 9, use that one). That’s why `estado.sh`’s message says “no es una carpeta o no la puedo ver.” **What you needed:** to remember that `EACCES` and `ENOENT` are different answers from the kernel, and that `test` lumps them into a single “false.”

**9. With `sudo`, `-r` answers for root, not for whoever typed `sudo`.** `SUDO_USER` exists and stores the name of whoever asked, but it’s just an environment variable: the kernel doesn’t look at it. The test is answered by the kernel for the process, and the process belongs to root, for which the read checks are skipped. **Minimal test:** `sudo bash -c '[ -r /srv/ferreteria/sueldos.txt ] && echo "puedo leer"; echo "$SUDO_USER"'` writes “puedo leer” and your name, even though your account can’t read `sueldos.txt`: check it with `cat /srv/ferreteria/sueldos.txt` without `sudo`. **What you needed:** to separate what the process *knows* (a variable) from what the process *is* (its account, which is what the kernel looks at).

## The correct ones that look like them

- **1 and 2** are both correct, even though they form a pair. Executing a file and reading it are different operations: `./estado.sh` asks the kernel to execute it, and the kernel requires the `x` (afterwards Bash reads it, so the `r` is needed too); `bash estado.sh` executes `/bin/bash`, which has it, and Bash only reads the script. That’s why removing the `x` from a script doesn’t stop someone who can read it from running it.
- **5** is correct and looks like 4’s partner, but it’s the other side: filename expansion does give each name whole, though it leaves out the ones that start with a dot. 4 fails because of word splitting; 5 describes a real limit of `*` that the report has to take into account.
- **6** is correct: without `exit`, the script leaves the status of the last command, the `echo`. Unlike 9, it isn’t about who runs it, but about which number remains in `$?`.
- **8** is correct: `>` redirects the normal output, and what goes with `>&2` still goes to the screen. It doesn’t have 9’s flaw because it describes something the shell does, not something the kernel decides according to the account.
- **3** is correct: `$#` counts the arguments, without the script’s name.

Shortcuts that don’t work here: both in the first pair are correct, 4 and 5 talk about the same thing and only one is wrong, and the wrong ones 7 and 9 have no partner. Nor does length: the two longest statements are correct; the wrong ones are spread between the short ones and the middle ones.
