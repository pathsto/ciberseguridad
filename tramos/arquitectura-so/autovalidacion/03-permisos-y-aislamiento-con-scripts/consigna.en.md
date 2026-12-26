---
original: a5de2fd5e0ab
---

# Challenge 3 · Control file permissions and isolation with Bash and PowerShell scripts

It covers classes 8 to 12 and can be solved with what you have seen up to class 12.

**If you did only the essential classes, there is a shorter version.** Part 3, the PowerShell one, uses class 12, to go deeper: you can skip it. Do the other three. Validate with “essential”.

Two scripts say everything is fine and they checked almost nothing. First you decide on paper what each account can do. Then you fix the scripts, close what was left open and give a container only what it needs. At the end you validate your work with an agent or with the solution for comparison. You do not have to wait for anyone.

- **Allowed help: documentation.** Classes 8 to 12, `man` and the pages they link to are fine. The assistant only comes in to validate.
- **Where to do it.** Parts 1 and 4, on paper. Parts 2 and 3 are scripts. **One system is enough, and so is having neither:** everything needed to follow them by hand is here.
- **How long it takes.** Between two hours and two and a half. This is an estimate: we have not measured it yet. You can stop after any part and there is no limit on attempts.
- **It does not block anything.** You can go on to class 13 or to another stage even if you have not finished it.

## The case

Fictional case. A *murga*, a carnival troupe, keeps its things in `/srv/murga`, on a Linux server. There are three accounts:

| Account | uid | Primary group | Other groups |
| --- | --- | --- | --- |
| `zulma` | 1010 | `zulma` (1010) | `murga` (1020) |
| `fede` | 1011 | `fede` (1011) | `murga` (1020) |
| `nadia` | 1012 | `nadia` (1012) | none |

`/` and `/srv` belong to root, with permissions `drwxr-xr-x`. This is what is in `/srv/murga`:

| Path | Permissions | Owner | Group |
| --- | --- | --- | --- |
| `/srv/murga` | `drwxr-x--x` | `zulma` | `murga` |
| `/srv/murga/public` | `drwxr-xr-x` | `zulma` | `murga` |
| `/srv/murga/public/dates.txt` | `-rw-r--r--` | `zulma` | `murga` |
| `/srv/murga/lyrics` | `drwxrwx---` | `zulma` | `murga` |
| `/srv/murga/lyrics/finale.txt` | `-rw-------` | `zulma` | `zulma` |
| `/srv/murga/route.txt` | `-r--rw-r--` | `zulma` | `murga` |
| `/srv/murga/dues.txt` | `-rw-r-----` | `zulma` | `murga` |

## What to do

### 1. Who can do what

For each row decide **yes or no** and write **what decides it**: the class that applies to the account and the letter, the folder that stops it or another rule. Each row starts from the table above, without what the others did.

- a. `zulma` adds a line to `route.txt`.
- b. `fede` adds a line to `route.txt`.
- c. `fede` deletes `route.txt` with `rm -f`.
- d. `fede` deletes `lyrics/finale.txt` with `rm -f`.
- e. `nadia` lists `/srv/murga` with `ls`.
- f. `nadia` reads `public/dates.txt` with the full path.
- g. `nadia` reads `dues.txt`.

The last three are programs in a container. Docker is as it comes when installed: it does not remap accounts or change the capabilities.

- h. With `--user 1011:1011 -v /srv/murga:/data`, the program reads `/data/dues.txt`.
- i. With `-v /srv/murga:/data:ro` and as root, the program writes to `/data/dues.txt`.
- j. With the same command as in i, the program reads `/data/dues.txt`.

### 2. A Bash script that tells the truth

Someone left this `check.sh` to find what was left open:

```bash
#!/bin/bash
folder=$1
for f in $folder/*; do
  if [ -w $f ]; then
    echo "open: $f"
  fi
done
echo "Check finished"
```

**What it has to do**, as `check.sh FOLDER`:

- It writes a line `open: PATH` for each file or folder that has the `w` for **the other accounts** (*others*), the last of the three classes. It checks the folder it receives and everything inside it, at any level. That includes names that start with a dot or contain spaces.
- It writes a line `link: PATH` for each symbolic link, so that someone looks at where it goes. It does not report it as open: on Linux, the permissions of a symbolic link are shown as `lrwxrwxrwx` and are not used.
- **It only reads.** It changes nothing.
- It ends with one of three codes:

| Code | What it means |
| --- | --- |
| 0 | It checked everything and found nothing open and no links |
| 1 | It checked everything and found something |
| 2 | It could not check everything: it did not receive exactly one argument, it is not a folder or there is a subfolder it could not read. If it did find something, it still shows it |

Errors go to standard error. The order of the lines does not matter. Names with line breaks, names that start with a hyphen and the case where the folder it receives is a link are left out.

**The test folder.** On Linux, macOS or WSL, run this with your account, without `sudo`, inside a new and empty folder in your home folder. If you do not have Bash, these lines tell you what is there and with which permissions.

```sh
mkdir -p 'murga/lyrics/low voices' murga/.drafts clean
echo finale > murga/lyrics/finale.txt
echo drum > 'murga/lyrics/low voices/drum.txt'
echo new > murga/.drafts/new.txt
echo monday > 'murga/rehearsals in march.txt'
echo 4500 > murga/dues.txt
echo nothing > clean/notes.txt
ln -s lyrics/finale.txt murga/latest
ln -s /srv/murga/route.txt murga/outside
chmod 755 murga murga/lyrics murga/.drafts clean
chmod 777 'murga/lyrics/low voices'
chmod 644 murga/lyrics/finale.txt clean/notes.txt
chmod 664 'murga/lyrics/low voices/drum.txt'
chmod 666 murga/.drafts/new.txt
chmod 646 'murga/rehearsals in march.txt'
chmod 600 murga/dues.txt
```

The script as received, with that folder, shows this. It is a run of our own on macOS, with Bash 3.2 and the account that owns everything:

```text
$ bash check.sh murga; echo "exit: $?"
open: murga/dues.txt
open: murga/latest
open: murga/lyrics
check.sh: line 4: [: too many arguments
Check finished
exit: 0
```

Hand in:

- **The faults** in the script as received: at least four, each one with what it causes to be missed or reported wrongly.
- **Your script**, fixed.
- **What it writes and which code it ends with** in these five cases. If you have Bash, copy the output. If not, follow it by hand and say so:
  1. `bash check.sh murga`
  2. `bash check.sh clean`
  3. `bash check.sh`, with no argument
  4. `bash check.sh murga/dues.txt`
  5. `bash check.sh murga` after `chmod 000 murga/lyrics`. When you finish, set it back with `chmod 755 murga/lyrics`.
- **A limit:** the script ends with 0. What can you not claim about who can change those files?

### 3. The same check in PowerShell

The murga has another folder on a Windows computer. There, each file has a list of permissions: each row says an account or a group, which rights, and whether they are allowed (`Allow`) or denied (`Deny`). The `Get-Acl` command reads it. **You do not need Windows for this part:** someone already saved it in `access.csv`. We put it together by hand for the case, with the names Windows uses in English.

```text
Path,Account,Rights,Type
D:\Murga\route.txt,MURGA\zulma,FullControl,Allow
D:\Murga\route.txt,BUILTIN\Users,"ReadAndExecute, Synchronize",Allow
D:\Murga\route.txt,MURGA\fede,"Modify, Synchronize",Allow
D:\Murga\rehearsals.txt,BUILTIN\Users,"Modify, Synchronize",Allow
D:\Murga\notices,Everyone,"Write, Synchronize",Allow
D:\Murga\dues.txt,BUILTIN\Users,Write,Deny
D:\Murga\dues.txt,MURGA\zulma,FullControl,Allow
D:\Murga\private,,,
```

The row for `private` is empty because the session that made the listing could not read its permissions.

What you need to know to read it:

- `Everyone` and `BUILTIN\Users` are **broad groups**: they cover almost all the accounts on the computer. `MURGA\zulma` and `MURGA\fede` are accounts.
- `Write` allows changes. `Modify` includes `Write`, and `FullControl` includes everything. `ReadAndExecute` and `Synchronize` do not. No others appear in this listing.

This is the `check.ps1` as received:

```powershell
param ([string]$Listing)
Get-Content $Listing -ErrorAction SilentlyContinue |
    ConvertFrom-Csv |
    Where-Object { $_.Account -eq 'Everyone' -and $_.Rights -eq 'Write' } |
    Format-Table Path, Account, Rights
exit 0
```

`Get-Content` reads the lines of a file. `ConvertFrom-Csv` turns each row into an object, with one text property per column. Two more operators, in case they help: `'b' -in 'a', 'b'` is true if the value is in the list, and `'abc' -match 'b|x'` is true if the text contains either of the two parts.

**What it has to do**, as `check.ps1 -Listing PATH`:

- It returns **one object for each row** that allows a broad group to change something, with the properties `Path`, `Account` and `Rights`. Whoever calls it has to be able to filter them.
- It writes a **warning** for each row without data, with its path. Nobody knows whether that path is open.
- It ends with the same three codes: 0, it checked everything and found nothing; 1, it checked everything and found something; 2, it could not check everything. A listing that does not exist, has no rows or has rows without data is a 2.
- It only reads.

Hand in:

- **Why the script as received shows nothing** with this listing and ends with 0.
- **Your script**, fixed.
- **What it returns, what it warns about and which code it ends with** in three cases: the listing above; the same one without the row for `private`; and a listing that does not exist. If you have PowerShell, save the listing and the script in a folder, open PowerShell there and run `.\check.ps1 -Listing access.csv` (on Linux or macOS, `./check.ps1 -Listing access.csv`). Then type `$LASTEXITCODE`, which shows the code. Do not run it with `-File` to look at the objects: the `exit` can cut off the table before it appears. If Windows does not let you run it, or you do not have it, follow it by hand and say so.

### 4. Close and isolate

- **Close.** Write the commands that remove what is open in the test folder `murga`, without changing the permissions of the owner or the group. Say what your `check.sh` reports afterwards and which code it ends with.
- **Isolate.** The image `dates:1.0` has a program that only reads `/data/public/dates.txt` and shows it on a screen. Today it runs like this:

  ```sh
  docker run -d --name dates -v /srv/murga:/data dates:1.0
  ```

  The image does not say which account it runs as. Write a command that lets the program work and does three things: it does not run as root, it cannot change anything in `/srv/murga`, and it **receives nothing it does not need**, not even to look at. Justify each option.
- **What is not isolated.** Someone answers: “With that command it is like having it on another machine”. What does that container still share with the server, and what would change with a virtual machine?

## What you have to achieve

1. **You decide each access with its rule.** The ten cases are right and each one names what decides it.
2. **Your Bash script does what is asked.** It finds everything, does not get confused by names and never says it checked everything if it could not.
3. **Your PowerShell script does what is asked.** It returns objects, warns about what it does not know and its codes tell the truth.
4. **What you close and what you mount is just enough.** Your commands do not touch too much, the container receives only what it needs and you know what it still shares.

## What you hand in

A single text with the four parts numbered and the two full scripts, each in its own block.

## Validate your work

### With an agent

1. Open [`validador.en.md`](validador.en.md) and copy the whole text. On GitHub, use the *Copy raw file* button, which keeps the scripts as they are. If the copy starts with a line that says `original`, you can leave it. **Do this once your work is finished.**
2. Paste it into the assistant you use. Fill in the line “Version I did” near the top. A free one will do. When it asks for your work, paste your four parts, without personal data. If your output shows your user name, change it.
3. For each objective it answers **“achieved”** or **“not yet”** (or **“not applicable”**, if you did the essential version), with a specific detail from your work. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**The agent can be wrong**, even when it sounds sure: it can misread a permission, say a script works without having run it or approve too much. Do not believe it without looking:

- **A permission:** check it by counting the ten characters and choosing a single class.
- **If it says your script fails,** ask for the exact case and try it in your test folder, or follow it line by line. If it says it works, look at whether it ran it or read it.
- **Do not run a command it gives you without reading it first.** This challenge does not need any with `sudo` or outside your test folder.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or validate without an agent.

### Without an agent

Use [`comparar.en.md`](comparar.en.md). It has the ten accesses with their rule, a version of each script that does what is asked, what all the cases have to give and how to check a different script. That is enough to complete the challenge. It contains the solution, so open it once your work is finished.

## When it is complete

You decide. It is complete when **all four objectives are “achieved”** and, for each one, you have the specific detail that shows it and that you checked. There is no averaging: if one is “not yet”, fix it and validate again. In the essential version, whatever is “not applicable” does not count.

## If you get stuck

- **An access does not make sense.** First ask yourself whether the operation changes the file or the folder's list of names. Go back to [reading 2 of class 9](../../clases/09-permisos-de-archivos/lectura-2.en.md).
- **You do not know which account the container's program is.** The kernel compares numbers. Go back to [reading 3 of class 10](../../clases/10-maquina-virtual-y-contenedor/lectura-3.en.md).
- **Your script does not see all the levels.** In the practice of class 11 you used a command that goes through a whole folder and picks by permissions. Look too at which code it ends with if it could not get in somewhere.
- **The code is always 0.** Which command does the `$?` you are saving belong to? Go back to [reading 2 of class 11](../../clases/11-administracion-con-bash/lectura-2.en.md).
- **PowerShell returns nothing and gives no warning.** Follow one row through the pipeline, command by command. Go back to [reading 2 of class 12](../../clases/12-administracion-con-powershell/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open `comparar.en.md` and read only the part where you got stuck.

> **Source:** the case, the scripts, the test folder and the listing are our own. That the permissions of a symbolic link are not used on Linux comes from [symlink(7)](https://man7.org/linux/man-pages/man7/symlink.7.html), which is only linked. The names of the rights and what each one includes, from [FileSystemRights](https://learn.microsoft.com/en-us/dotnet/api/system.security.accesscontrol.filesystemrights), and the list of permissions, from [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl); the operators, from [about_Comparison_Operators](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comparison_operators), and [ConvertFrom-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/convertfrom-csv); by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The Docker options, from [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) and [Running containers](https://docs.docker.com/engine/containers/run/), which are only linked. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
