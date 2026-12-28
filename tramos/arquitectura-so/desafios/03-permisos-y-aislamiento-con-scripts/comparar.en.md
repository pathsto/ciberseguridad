---
original: 176b6957703d
---

Each part has the solution to that part: you can read one and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** parts 1, 2 and 4 are enough.
-->

## 1. Who can do what

| Access | Can they? | What decides it |
| --- | --- | --- |
| a. `zulma` adds to `route.txt` | **No** | The account is the owner: `r--` applies. Being in the group does not matter |
| b. `fede` adds to `route.txt` | **Yes** | The group applies, `rw-`. And the group's `x` lets the account through `/srv/murga` |
| c. `fede` deletes `route.txt` | **No** | Deleting changes the folder. In `/srv/murga` the group has `r-x`, without `w` |
| d. `fede` deletes `lyrics/finale.txt` | **Yes** | In `lyrics` the group has `rwx`, and there is no sticky bit. The file's permissions do not count |
| e. `nadia` lists `/srv/murga` | **No** | Others applies, `--x`. The `r` is missing |
| f. `nadia` reads `public/dates.txt` | **Yes** | The account gets through `/srv/murga` with `--x` and through `public` with `r-x`. The file gives `r--` |
| g. `nadia` reads `dues.txt` | **No** | The account gets through the folder, but the file gives `---` to others |
| h. 1011:1011 reads `dues.txt` | **No** | The program has `fede`'s number, but not group 1020. Others applies, `---`. With `--group-add 1020` it could |
| i. Root writes, with `:ro` | **No** | The read-only mount stops it, not the permissions |
| j. Root reads, with `:ro` | **Yes** | It is root on the server too, and Docker leaves it the capability that gets past read permissions. `:ro` only stops changes |

**Objective 1 is “achieved”** if the ten match and your rule is the one in the table, in your own words.

## 2. The Bash script

**The faults in the script as received.** Four are enough:

- `-w` asks whether **the account running it** can write, not whether the others can. That is why it reports `dues.txt`, which is 600.
- `*` looks at a single level. It does not see `low voices`.
- `*` does not include names with a dot. It does not see `.drafts` or what is inside.
- Without quotes, a name with spaces gets split. `rehearsals in march.txt` ends in an error from `[` and is not reported.
- It never checks the folder it receives.
- `-w` follows links: it reports `latest` as open, and says nothing about `outside` if the target does not exist.
- It does not check the argument. With none, it checks `/`.
- It always ends with 0, which is the code of the last `echo`, and says “Check finished” even if something failed.

**A version that does what is asked:**

```bash
#!/bin/bash
# check.sh: reports what other accounts can write and the symbolic links in a
# folder. It only reads: it changes nothing.
if [ "$#" -ne 1 ] || [ ! -d "$1" ]; then
  echo "Usage: $0 FOLDER (just one, and one that can be seen)" >&2
  exit 2
fi
folder="$1"
complete=yes
open=$(find "$folder" ! -type l -perm -o=w -exec echo "open:" {} \;) || complete=no
links=$(find "$folder" -type l -exec echo "link:" {} \;) || complete=no
if [ -n "$open" ]; then echo "$open"; fi
if [ -n "$links" ]; then echo "$links"; fi
if [ "$complete" = no ]; then
  echo "Could not check everything." >&2
  exit 2
fi
if [ -n "$open$links" ]; then exit 1; fi
exit 0
```

`find` goes through all the levels and ends with a code other than 0 if it could not get into one of them. `variable=$(command)` leaves that command's code in `$?`, and `||` looks at it right away.

**The five cases:**

| Case | What it writes | Code |
| --- | --- | --- |
| 1. `murga` | `open:` for `murga/lyrics/low voices`, `murga/rehearsals in march.txt` and `murga/.drafts/new.txt`. `link:` for `murga/outside` and `murga/latest` | 1 |
| 2. `clean` | No `open:` or `link:` lines | 0 |
| 3. No argument | A message on standard error | 2 |
| 4. `murga/dues.txt` | A message on standard error | 2 |
| 5. `lyrics` at 000 | `open:` for `rehearsals in march.txt` and `new.txt`, the two links, and the error from `find` | 2 |

`drum.txt` does not belong there: 664 gives the `w` to the group, not to the others.

**If your script is different,** it is fine if it gives this in the five cases and works in three more:

- **A folder that is 777 itself:** it also comes out in an `open:` line, and the code is 1.
- **A path with spaces:** it gives the same as that folder would with another name.
- **Two arguments:** a message on standard error, and the code is 2.

Look at two things that slip by. With `find … | while read …`, the code you see is the one from `while`, and the variables the loop changes are lost when it ends. With `-type f`, you do not see open folders. And on macOS, `find` gives no warning if a folder has the `r` but not the `x`: there, this script can give 0 without having looked inside.

**The limit.** A 0 says that at that moment no other account had the `w` through the third class. It says nothing about who is in the group, about root or about what changes later. And the other way around, an “open” file may be out of reach, if a folder in the path does not give the `x`. One is enough.

**Objective 2 is “achieved”** if your script works in the eight cases, you named four true faults and your limit is true.

## 3. The PowerShell script

**Why the script as received stays silent.** The only row for `Everyone` says `Write, Synchronize`, and `-eq 'Write'` asks for the text to be exactly that. The `BUILTIN\Users` row with `Modify` is left out because it only looks for `Everyone`. The `exit 0` is fixed. There is more: with `SilentlyContinue`, a listing that does not exist also comes out empty and with 0; it does not look at `Type`; and `Format-Table` hands over instructions for drawing, not objects.

**A version that does what is asked:**

```powershell
param ([Parameter(Mandatory)] [string]$Listing)
try {
    $rows = @(Get-Content -LiteralPath $Listing -ErrorAction Stop | ConvertFrom-Csv)
}
catch {
    Write-Warning "Could not read '$Listing': $($_.Exception.Message)"
    exit 2
}
if ($rows.Count -eq 0) {
    Write-Warning "'$Listing' has no rows."
    exit 2
}
$noData = @($rows | Where-Object { -not $_.Account -or -not $_.Rights -or -not $_.Type })
foreach ($row in $noData) {
    Write-Warning "No permission data: $($row.Path)"
}
$open = @($rows | Where-Object {
    $_.Type -eq 'Allow' -and
    $_.Account -in 'Everyone', 'BUILTIN\Users' -and
    $_.Rights -match 'Write|Modify|FullControl'
} | Select-Object -Property Path, Account, Rights)
$open
if ($noData.Count -gt 0) { exit 2 }
if ($open.Count -gt 0) { exit 1 }
exit 0
```

**The three cases:**

| Case | Objects | Warnings | Code |
| --- | --- | --- | --- |
| The whole listing | `rehearsals.txt`, for `BUILTIN\Users`, and `notices`, for `Everyone` | One, for `D:\Murga\private` | 2 |
| Without the row for `private` | The same two | None | 1 |
| A listing that does not exist | None | One, or an error | 2 |

The `dues.txt` row is a `Deny`: it denies, it does not open. The `MURGA\fede` one is for an account, not for a broad group.

**We did not run it.** This script was followed by hand with the documentation. If you ran it with `-File` and you see the warning and the code but no objects, that is not a fault in your script: the `exit` can cut off the table before it appears. Run it from an open PowerShell, as the challenge says. If it still gives something else, believe the run and look at which line they part ways.

**If your script is different,** try it or follow it by hand with three more listings, all with the line of column names:

- **With no rows:** no objects, and the code is 2.
- **Only with the first row,** the one for `MURGA\zulma`: no objects, and the code is 0.
- **That same row, with `Everyone` instead of `MURGA\zulma`:** one object, and the code is 1. `FullControl` includes everything.

**Objective 3 is “achieved”** if your script gives what is in the table and in those three listings, returns objects and you explained why no row comes out and why the code is 0.

## 4. Close and isolate

**Close.** There are three things, and only the `w` of the others:

```sh
chmod o-w 'murga/lyrics/low voices' 'murga/rehearsals in march.txt' murga/.drafts/new.txt
```

With numbers, they are 775, 644 and 664. A `chmod -R` over the whole folder with `755` or `644` touches too much: it changes the permissions of other files and can take the `x` away from folders.

Afterwards, `check.sh murga` no longer writes any `open:`, but it still writes the two `link:` lines. The code is **1**: there is something to look at.

**Isolate.** For example:

```sh
docker run -d --name dates --user 1012:1012 -v /srv/murga/public:/data/public:ro dates:1.0
```

- `-v /srv/murga/public:/data/public` mounts only the folder it uses. `dues.txt` is not inside. Mounting only the file works too.
- `:ro` prevents changing it, even if the program were root.
- `--user 1012:1012` removes root. Others applies, with `r-x` on `public` and `r--` on the file: that is enough. Any number other than 0 works.

Mounting the whole of `/srv/murga` with `:ro` and another account is not enough: the container receives `dues.txt` and `lyrics`, which it does not need, and only the permissions protect them.

**What it still shares.** The server's **kernel**: the program is one more process and the same kernel handles its system calls. A bug in that kernel can break the separation. It also shares the CPU and the memory, with no limit unless you set one, and the files you mounted. A virtual machine boots its own kernel, and the hypervisor separates it.

**Objective 4 is “achieved”** if you closed the three things without touching others, your `docker run` meets the three points with their reasons, and you said that it shares the kernel and that a virtual machine has its own.

## What to do next

- **<!-- con-niveles The objectives of your version--><!-- sin-niveles -->All four objectives<!-- /sin-niveles --> “achieved”:** the challenge is complete.<!-- con-niveles  That is all four in the full version, and 1, 2 and 4 in the essential one.--> Keep your scripts.
- **Any of them “not yet”:** fix it and repeat that part. If you had to copy a script, close it and write it again another day for what is open to the **group**.
- **If an assistant told you something else,** ask it for the exact case and try it in your test folder, or follow it with this page.

When you finish, you can delete the new folder you created for the test. First check that there is nothing else in it.

> **Source:** the case and the scripts are our own. The Bash one was run on macOS, with Bash 3.2 and that system's `find`; it was not tried on Debian. That a single class is used, from [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html); that deleting requires writing to the folder, from [unlink(2)](https://man7.org/linux/man-pages/man2/unlink.2.html); `-perm` and the exit code of `find`, from [find(1)](https://man7.org/linux/man-pages/man1/find.1.html); that root gets past permissions with `CAP_DAC_OVERRIDE`, from [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html). The PowerShell operators, from [about_Comparison_Operators](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_comparison_operators); [ConvertFrom-Csv](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.utility/convertfrom-csv), and the rights, from [FileSystemRights](https://learn.microsoft.com/en-us/dotnet/api/system.security.accesscontrol.filesystemrights); by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. What `exit` does with `-File` and from an open session, from the [PowerShell 7.7.1 source code](https://github.com/PowerShell/PowerShell/blob/v7.7.1/src/System.Management.Automation/engine/ScriptCommandProcessor.cs), under the MIT license, which is only linked. The read-only mount and `--user`, from [Bind mounts](https://docs.docker.com/engine/storage/bind-mounts/) and [Running containers](https://docs.docker.com/engine/containers/run/), by Docker. The manual pages and Docker's are only linked.
