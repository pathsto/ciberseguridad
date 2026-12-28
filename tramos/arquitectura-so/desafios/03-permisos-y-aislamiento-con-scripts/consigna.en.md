---
original: 5022397e9188
---

Two scripts say everything is fine and they checked almost nothing. First you decide on paper what each account can do. Then you fix the scripts, close what was left open and give a container only what it needs.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 3, the PowerShell one, uses class 12, to go deeper: you can skip it. Do the other three.
-->

- **Allowed help: documentation.** Classes 8 to 12, `man` and the pages they link to are fine. The assistant is optional and only comes in once you have finished.
- **Where to do it.** Parts 1 and 4, on paper. Parts 2 and 3 are scripts. **One system is enough, and so is having neither:** everything needed to follow them by hand is here.
- **At your own pace.** You can stop between one part and the next, and there is no limit on attempts.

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

## What you hand in

A single text with the four parts numbered and the two full scripts, each in its own block.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the ten accesses with their rule, a version of each script that does what is asked, what all the cases have to give and how to check a different script.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It follows the same order as the assignment, and each part says what its objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A permission:** count the ten characters and choose a single class.
   - **A script:** run the case in your test folder, or follow it line by line.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact for each.<!-- con-niveles  In the essential version, objectives 1, 2 and 4 count.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all four parts in a single message, without personal data.<!-- con-niveles  In the essential version, 1, 2 and 4.--> If your output shows your user name, change it.
- **For each objective it answers** “achieved” or “not yet”<!-- con-niveles  (or “not applicable”, if you did the essential version)-->, with a specific fact. If something is missing, it names everything that is missing and gives you hints, not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can misread a permission, say a script works without having run it or call something achieved when it is not. Do not believe it without looking:

- Ask it for the row, the case or the line of your work it used to decide. Do that when it says “achieved” too.
- **If it says your script fails,** ask for the exact case. If it says it works, look at whether it ran it or read it.
- **Do not run a command it gives you without reading it first.** This challenge does not need any with `sudo` or outside your test folder.
- Check that fact yourself, as in step 3 above.
- If it does not match what it said, what you checked is what counts. Show it and ask it to review its answer.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **An access does not make sense.** First ask yourself whether the operation changes the file or the folder's list of names. Go back to [reading 2 of class 9](../../clases/09-permisos-de-archivos/lectura-2.en.md).
- **You do not know which account the container's program is.** The kernel compares numbers. Go back to [reading 3 of class 10](../../clases/10-maquina-virtual-y-contenedor/lectura-3.en.md).
- **Your script does not see all the levels.** In the practice of class 11 you used a command that goes through a whole folder and picks by permissions. Look too at which code it ends with if it could not get in somewhere.
- **The code is always 0.** Which command does the `$?` you are saving belong to? Go back to [reading 2 of class 11](../../clases/11-administracion-con-bash/lectura-2.en.md).
- **PowerShell returns nothing and gives no warning.** Follow one row through the pipeline, command by command. Go back to [reading 2 of class 12](../../clases/12-administracion-con-powershell/lectura-2.en.md).
- **Twenty minutes have gone by and you are not moving forward.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case, the scripts, the test folder and the listing are our own. That the permissions of a symbolic link are not used on Linux comes from [symlink(7)](https://man7.org/linux/man-pages/man7/symlink.7.html), which is only linked. The names of the rights and what each one includes, from [FileSystemRights](https://learn.microsoft.com/en-us/dotnet/api/system.security.accesscontrol.filesystemrights), and the list of permissions, from [Get-Acl](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.security/get-acl); the operators, from [about_Comparison_Operators](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comparison_operators), and [ConvertFrom-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/convertfrom-csv); by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The Docker options, from [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) and [Running containers](https://docs.docker.com/engine/containers/run/), which are only linked. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
