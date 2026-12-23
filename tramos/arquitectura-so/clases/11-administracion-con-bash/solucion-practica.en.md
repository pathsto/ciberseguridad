---
original: d1a224b28216
---
# A reference solution: a report on the test server

The outputs shown come from our own tests, with Bash 5.3, GNU coreutils 9.7 and GNU findutils 4.10, on a copy of the class 9 tree made with **a single unprivileged account that owns the whole copy**; the path and the owner, group and account names were changed to those of class 9. The permissions weren’t changed: when the test needed a different mode, the real mode is shown and what the class 9 mode would give is stated separately. Each output says how it was obtained. Debian 13 ships Bash 5.2, with the same messages for these cases. What depends on root or on other accounts (Marta as a separate account, Tomás, Lucía) wasn’t observed and isn’t shown as output: it’s deduced with the rules from class 9 and reading 3, and you have to compare it with what you got. If something of yours doesn’t match, first look for what changed: a name created in another class, a different account number or a group that wasn’t added.

## 1. What the texts say

- `$0` is the name the script was launched with; `$1` to `$9`, the arguments; `$@`, all of them; `$#`, how many, not counting `$0`; `$?`, the status of the last command; `$$`, the PID of the script’s process.
- The Missing Semester example goes through its arguments, looks for `foobar` in each file and, if `grep` doesn’t exit with 0, **appends** `# foobar` at the end with `>>`. It modifies the files it receives, and, since it treats the error from a nonexistent file the same as “not found,” it can also create new files.
- “EXIT STATUS”: 127 if it doesn’t find the program, 126 if it finds it and can’t execute it. `exit` without a number leaves the status of the last command.
- “Pathname Expansion”: if a pattern matches nothing and `nullglob` is off, the word stays as it is, with the asterisk.

What this doesn’t prove: that your Bash behaves this way. The following parts show that.

## 2. The script by hand

Just created, the script is `-rw-r--r--` (with the mask `0022`; with `0002`, `-rw-rw-r--`). With the path alone it gives `Permission denied` and status 126; with `bash ~/scripts/estado.sh` it runs, because Bash only needs to read it. After `chmod u+x`, both ways give the same.

**Without `sudo`.** Your account isn’t Marta nor in the `ferreteria` group: on `/srv/ferreteria`, `drwxr-x--x`, it gets `--x`. It can pass through, so `stat` on the folder itself works, but it can’t read its list, and the `*` isn’t replaced. Observed in a test with a folder that gave `x` and not `r` to the account running the script. Since that account was the owner, the folder had mode 100, `d--x------`, which leaves the owner only the `x`; it’s shown with the class 9 path and owner, and with the real mode:

```text
Estado de /srv/ferreteria
d--x------ 100 marta ferreteria /srv/ferreteria
stat: cannot statx '/srv/ferreteria/*': No such file or directory
```

The error says “No such file or directory” because `stat` looked for a file literally called `*`. It doesn’t say the folder is empty. On your machine, the second line will say `drwxr-x--x 751 marta ferreteria /srv/ferreteria` (deduced): the mode shown changes, but not what your account gets, `--x`, nor the error.

**With `sudo`** (deduced, not observed), root reads the list and the four entries appear, like the ones seen in reading 1 with the owner account.

**Quotes.** In the version without quotes, the line `stat -c '%A %a %U %G %n' $carpeta $carpeta/*` passes **four** operands to `stat`: `$carpeta` is split into `.../prueba-estado/precios` and `viejos`, and `$carpeta/*` into `.../prueba-estado/precios` and `viejos/*`, which matches nothing and keeps the asterisk. Observed with a copy in a test folder (`bash -x` showed `+ stat -c '%A %a %U %G %n' pe/precios viejos pe/precios 'viejos/*'`):

```text
Estado de pe/precios viejos
stat: cannot statx 'pe/precios': No such file or directory
stat: cannot statx 'viejos': No such file or directory
stat: cannot statx 'pe/precios': No such file or directory
stat: cannot statx 'viejos/*': No such file or directory
```

If there were a `precios` folder next to it, the report would show its permissions without any warning, as in reading 1. The version with quotes shows the requested folder and its `lista.txt`.

What it doesn’t prove: that the script is right for any name. A name that starts with `-` or has a newline needs more care, and it wasn’t tested.

## 3. Arguments and exit statuses

| Case | Screen | `informe.txt` | Status |
| --- | --- | --- | --- |
| No argument | `Uso: ... CARPETA` | empty | 2 |
| Two arguments | `Uso: ... CARPETA` | empty | 2 |
| `stock.txt` | `... no es una carpeta o no la puedo ver` | empty | 1 |
| `/srv/ferretería` | `... no es una carpeta o no la puedo ver` | empty | 1 |
| `precios viejos` | nothing | header, folder, `lista.txt`, end | 0 |
| Empty folder | `stat: cannot statx '.../vacia/*': No such file or directory` | header, folder, end | 1 |
| `pedidos`, without `sudo` | `stat: cannot statx '/srv/ferreteria/pedidos/*': Permission denied` | header, folder, end | 1 |

`informe.txt` stays empty in the rows where the script exits before the header: the `>` creates it, or empties it, before the script starts.

**The empty folder and `pedidos`.** In both, the `*` found no names and stayed as it was. In the empty one, the kernel looked for a file called `*` and didn’t find it. In `pedidos`, `drwxrwx---`, your account gets `---`: it can’t read the list nor pass through, and the kernel stops the lookup with `EACCES` before knowing whether `*` exists. The status is 1 because it’s `stat`’s, saved in `resultado`. The script doesn’t tell you whether `pedidos` is empty: `sudo ls -A /srv/ferreteria/pedidos` would, or the same query with `sudo -u tomas`, who is in the group.

**`nullglob`.** With `shopt -s nullglob`, a pattern with no matches disappears instead of staying with the asterisk. In the empty folder, the report shows only the folder and exits with 0, which is right. But in `pedidos` it also disappears, and the report exits with 0 without warning that it couldn’t look inside: you lose exactly the signal you wanted. A reasonable answer is to use it and add a separate check of whether the account can read the list, for example `[ -r "$carpeta" ] && [ -x "$carpeta" ] || echo "$0: no puedo listar $carpeta" >&2`, or not to use it and document what the asterisk in the error means. Both can be defended; what can’t be defended is using it without thinking about `pedidos`.

**Without `if`:** `~/scripts/estado.sh /srv/ferreteria > informe.txt || echo "revisar el informe"`. With `/srv/ferreteria` and `sudo` it writes nothing; with `pedidos` without `sudo`, it writes “revisar el informe.”

## 4. Who runs it

**`sudo -u tomas ~/scripts/legibles.sh`** gives `Permission denied` (deduced, not observed), and there are two possible obstacles. The first is your home folder: in Debian 13, `adduser` creates it with 0700 unless `DIR_MODE` is changed in its configuration, according to [adduser.conf(5)](https://manpages.debian.org/trixie/adduser/adduser.conf.5.en.html), and Tomás gets the other-accounts class, without `x`. The second is the script itself, even if every folder let him through: `chmod u+x` only adds the `x` for the owner. Observed with the test account: from 0644 it becomes 0744, `-rwxr--r--`, and from 0664, 0764. In both cases Tomás gets `r--`, and to launch it by its path the kernel requires the `x`. In `namei -l` you have to look at every line, including the last one, the script’s. The copy in `/usr/local/bin`, owned by root with 755, solves both obstacles: the folder and the file give `r-x` to the others. It can be executed by every account and modified only by root: the others have `r-x`, without `w`, on the file and on the folder.

**The expected table**, deduced and not observed, with the class 9 tree unchanged:

| Name | Your account | `sudo` | `-u marta` | `-u tomas` | `-u lucia` |
| --- | --- | --- | --- | --- | --- |
| `pedidos` | — | puedo leer | puedo leer | puedo leer | — |
| `precios` | — | puedo leer | puedo leer | puedo leer | — |
| `stock.txt` | — | puedo leer | puedo leer | puedo leer | — |
| `sueldos.txt` | — | puedo leer | puedo leer | **no puedo leer** | — |

The dash means the script never gets to see that name: for your account and for Lucía, `/srv/ferreteria` gives `--x`, and the script writes a single line, `no puedo leer: /srv/ferreteria/*`. Tomás, in the group, has `r-x` on the folder and `---` on `sueldos.txt`. The `sudo` column says “puedo leer” for everything because root passes the read checks, as “Bypassing permission checks” says: it’s the same column as Marta’s, but for another reason.

**`find`.** With `sudo`, on the class 9 tree unchanged nothing appears and it exits with 0: nothing has the `w` for other accounts. With `sudo -u lucia`, nothing appears either, but it exits with 1 and writes `find: '/srv/ferreteria': Permission denied`, as in this test with a folder without `r` for the account:

```text
find: 'prueba-x': Permission denied
```

Lucía’s empty output proves nothing about what’s inside: `find` couldn’t get in. What says so is the status 1 and the message.

What it doesn’t prove: what happens with a read-only mount or with other rules that aren’t in the permissions; no column looks at that.

## 5. Today’s report

**The expected prediction:** `estado.sh` with `sudo` shows `fotos de productos` as 777 and doesn’t show `.sueldos.bak`, because `*` doesn’t include names that start with a dot. `find -perm -o=w` shows `fotos de productos` and doesn’t show `.sueldos.bak` either, since it doesn’t have the `w` for other accounts. In other words: the scripts from parts 3 and 4 warn about the less serious thing and not about the serious problem.

```text
Estado de /srv/ferreteria, con la cuenta marta
drwxr-x--x 751 marta ferreteria /srv/ferreteria
drwxrwxrwx 777 marta ferreteria /srv/ferreteria/fotos de productos
drwxrwx--- 770 marta ferreteria /srv/ferreteria/pedidos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios
-rw-rw-r-- 664 marta ferreteria /srv/ferreteria/stock.txt
-rw------- 600 marta ferreteria /srv/ferreteria/sueldos.txt
Fin del informe
```

That output is the one observed with the account that owns the copy, shown as `marta`. With `sudo`, the header will say `root`, and the list, by deduction, will be the same, because root can also read the folder.

**What you have to find.** `.sueldos.bak` is a copy of the salaries with `-rw-r--r--`. Lucía can’t list `/srv/ferreteria`, but she has the `x`: if she knows or guesses the name, `cat /srv/ferreteria/.sueldos.bak` works for her, because to open a file whose name you know, the `x` on each folder and the file’s `r` are enough. It’s the same information `sueldos.txt` protects with 600, now open to every account. `fotos de productos` at 777, without the `t`, lets any account create, delete or rename what’s inside, even if it isn’t theirs (class 9).

**The change in the scripts**, with its test. For names with a dot to be included, `shopt -s dotglob` before the `stat`; and to look for what can be read without being the owner or in the group, not only what can be written, one more `find`:

```sh
find "$carpeta" -type f -perm -o=r -exec stat -c '%A %a %U %G %n' {} +
```

In the test, that `find` showed `.sueldos.bak` along with `stock.txt` and `precios/lista.txt`, which should be readable. The script can’t know which one is a problem: the report has to show them and the person decides. One improvement is for the report to compare against a list of what’s expected and flag what’s new.

**The recommendation**, carried out by Marta or whoever administers the server, not by the script: delete `.sueldos.bak` (or, if a backup is needed, keep it at 600 outside the shared folder), and change `fotos de productos` to 770, or to 1770 if several accounts in the group are going to upload photos and shouldn’t be able to delete each other’s.

**What can’t be known.** Whether someone has already read `.sueldos.bak`: permissions don’t record who opened a file, and the last access date from `stat` isn’t reliable for that (Linux mounts with `relatime` by default, which doesn’t update it on every read, according to [mount(8)](https://man7.org/linux/man-pages/man8/mount.8.html)). Nor who created the two names: they say `marta` because `install -o marta` left them that way, and a file’s owner doesn’t prove who made it. To know that you’d need a log of what was run with `sudo`, which isn’t in the permissions.
