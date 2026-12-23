---
original: 8c634803c7e0
---
# Which account the script runs with

## “I can read it,” who?

Fictional case. Marta asks the nephew for something more: that the report say which files can be read. He adds this script, `legibles.sh`:

```bash
#!/bin/bash
carpeta="$1"
for f in "$carpeta"/*; do
  if [ -r "$f" ]; then
    echo "puedo leer:    $f"
  else
    echo "no puedo leer: $f"
  fi
done
```

`for f in "$carpeta"/*` repeats the block once for each name the expansion gives, with that name in `f`. `-r` asks whether the file can be read. But read **by whom**? `test` doesn’t look at the permissions on its own: Bash asks the kernel, with a system call from the `access` family, whether **the process asking** can read that file. The answer depends on the account the script runs with, with the same rules as in class 9.

In the test, run with the only account in the copy, unprivileged and owner of the whole tree, which is Marta’s place (shown with the class 9 path; “puedo leer” means “I can read”):

```text
$ ./legibles.sh /srv/ferreteria
puedo leer:    /srv/ferreteria/pedidos
puedo leer:    /srv/ferreteria/precios
puedo leer:    /srv/ferreteria/stock.txt
puedo leer:    /srv/ferreteria/sueldos.txt
```

That output is the observed one. That Marta would see the same is a deduction: she also owns everything. The report says nothing about Tomás or Lucía.

## The same question, three accounts

With what you know from class 9 you can foresee what the script would say with other accounts. These three are deductions, not observed outputs: the practice asks you to check them.

- **With `sudo`, as root.** The kernel skips the owner, group and other permission checks for root (those from class 9): for root, `-r` is true on a file even if it is `---------`. The report would say “puedo leer” for everything, `sueldos.txt` included, and that doesn’t prove anyone else can read it. That bypass has limits: it doesn’t work against a read-only mount (class 10), and to execute, root needs the file to have at least one `x`.
- **As Tomás**, with `sudo -u tomas`, who is in the `ferreteria` group. On `sueldos.txt`, `-rw-------`, he gets the group class, `---`: it would say “no puedo leer.” But before that, Tomás has to be able to run the script: he needs the file’s `r` if he launches it with `bash`, its `x` and its `r` if he launches it with `./` (the kernel asks for the `x` and Bash then reads it), and the `x` on every folder on the path to it. If the script is in the nephew’s home folder and that folder doesn’t give Tomás the `x`, it never gets to run; and if the script only got `chmod u+x`, the `x` belongs to the owner and Tomás lacks the file’s.
- **As Lucía**, who isn’t in the group. On `/srv/ferreteria`, `drwxr-x--x`, she gets `--x`: she can pass through, but not list. And expanding `*` needs to read the folder’s list. In our own test, with a folder that gave `x` and not `r` to the account running the script, the result was a single line, with the asterisk not replaced:

  ```text
  no puedo leer: prueba-x/*
  ```

  When `*` finds nothing, Bash leaves it as it is, and the script asks the kernel about a file literally called `*`. The same line would come out if the folder were empty or only had names that start with a dot. The report doesn’t say what’s inside or why.

In all three cases the script is the same; what changes is the process’s account. That’s why `estado.sh` writes in its header which account it ran with: a report without that fact can’t be interpreted.

## Reading the permissions or testing them

There are two ways to know what an account can do with a file:

| Way | What it does | What it needs | What it doesn’t show |
| --- | --- | --- | --- |
| **Test** with that account (`sudo -u tomas ./legibles.sh`) | The kernel answers for Tomás, with all the rules | That Tomás can reach the script and execute it | Nothing about the other accounts |
| **Read** the permissions with `stat` and deduce, as in class 9 | You apply the rules to owner, group and the permissions of every folder on the path | Being able to see every component of the path | What isn’t in the permissions, such as a read-only mount |

Neither one needs to change anything. A report script **only reads**: it doesn’t fix permissions on its own. If it finds something odd, it reports it, and the decision to change it is made by a person.

## To decide without help

Fictional case. The nephew proposes three ways to build the daily report of “what each account can read” in `/srv/ferreteria`:

1. Run `legibles.sh` with `sudo` once a day and send the output to Marta.
2. Copy the scripts to `/usr/local/bin` with `sudo install -m 755` and run `legibles.sh` once per account, with `sudo -u marta`, `sudo -u tomas` and `sudo -u lucia`.
3. Run `estado.sh` with `sudo` and have Marta deduce what each account can do from owner, group and permissions.

Before the check, decide which one you would sign off on, which one you would discard and what the third one lacks to be complete. The reading doesn’t settle it.

## To take away

- A script is a file of commands: to launch it with `./` you need the `x`, which the kernel asks for, and the `r`, so Bash can read it; with `bash script`, the `r` is enough.
- Every variable with a path goes inside double quotes: without them, a space splits the path and the script can look at another folder without warning.
- An administration script checks its arguments, sends errors to standard error and returns an exit status that tells the truth.
- What `-r`, `-w` or `-d` reports is for the account running the script; with `sudo`, for root, which passes the owner, group and other permission checks, but not a read-only mount.

> **Source:** that `-r` is true if the file exists and is readable, and that a `*` with no matches stays as it is, from “CONDITIONAL EXPRESSIONS” and “Pathname Expansion” of [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), which we only link to. That `access` answers for the account of the process asking, from [access(2)](https://man7.org/linux/man-pages/man2/access.2.html), and that root passes the file permission checks and needs at least one `x` to execute, from “Bypassing permission checks” in [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html); the man pages are only linked. The case, the scripts, the table and the output (from our own tests, with the path and the account changed to those of class 9) are our own.
