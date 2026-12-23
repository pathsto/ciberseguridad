---
original: 52c3221d7ea5
---
# One person, two tokens (9 min)

Nélida is in the `Administrators` group. They open `caja.txt`, the cash file, and Windows answers “Access is denied”. Sample listing:

```text
C:\Taller> icacls caja.txt
1  caja.txt FUELLE\celeste:(M)
2           BUILTIN\Administrators:(F)
```

Entry 2 looks made for Nélida. What’s left is to see which token the request came with.

## The standard token and the elevated one

With **UAC** (User Account Control), when an administrator account signs in, Windows builds two tokens. Everything the person opens runs with the **standard** one: the desktop, the browser, the editor. The **elevated** one is used only when they choose “Run as administrator” and accept the prompt.

`whoami /all` shows the token of the console where you run it. These are two sample listings for Nélida, trimmed to what matters:

```text
Standard console
FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
BUILTIN\Administrators   S-1-5-32-544   Group used for deny only

Console opened as administrator
FUELLE\nelida            S-1-5-21-1111111111-2222222222-3333333333-1001
BUILTIN\Administrators   S-1-5-32-544   Mandatory group, Enabled by default, Enabled group, Group owner
```

The account is the same. What changes is how the group is used:

- **`Enabled group`:** it counts for allowing and for denying.
- **`Group used for deny only`:** it counts **only for denying**. Entries that allow something to that group are skipped; those that deny something to it are valid.

With the standard token, entry 2 of `caja.txt` is skipped. The list runs out and the request is denied. With the elevated one, the same entry allows it.

Microsoft’s page about UAC sums up that the administrative SIDs “are removed” from the standard token. Mark Minasi’s article, cited below, is more precise: the SID is still there, only for denying. That’s how the sample listing writes it. In the practice you’ll look for a file where that difference changes the answer.

## It looks like sudo, but it isn’t the same

| | `sudo` in Linux, as it’s almost always used | Elevating with UAC, in the classic mode |
| --- | --- | --- |
| Who runs the program | Another account: root | The same account |
| What changes | The process’s user number | How the groups are used and the token’s privileges |
| What is authorised | Whatever the rule says: it can be a single command | The program that is opened, with the full elevated token |

Both serve the same purpose: everyday work runs with less permission.

There’s a new exception. Windows 11 offers another mode, **Administrator protection**. It’s off by default, but an organization can turn it on. There, the elevated program runs with a different, hidden account, so an entry in Nélida’s name doesn’t reach it. This class uses the classic mode.

## What the list doesn’t say

That the list allows a request doesn’t guarantee that the program works:

- Before the list, Windows compares **integrity levels**: a low-level program can’t write to an ordinary file, whatever the list says.
- A token can have **privileges** that bypass the list, such as the one used by backup programs.
- The file’s **owner** account can, by default, read and change its list even if it can’t read the file.
- The program decides **what it asks for**. If a viewer also asks to write, a list that only gives reading stops it.

It doesn’t say who used the file or when, either. That takes logs.

## Decide it yourself

Nélida needs to **read** `caja.txt` every day, never change it. Three fixes are proposed:

1. `icacls caja.txt /grant Everyone:(F)`
2. Always open the editor as administrator.
3. `icacls caja.txt /grant FUELLE\nelida:(R)`

On paper: what each one changes, for whom, and which two tests you’d do after the one you choose.

## To take away

- Windows compares SIDs, not names: those in the token with those in the list.
- The list is walked in order. The walk is cut by a denial of something still missing, or by nothing being missing any more. If the list runs out first, it’s denied.
- Permissions from several entries are gathered. In Linux a single class is used.
- Being an administrator isn’t enough: in the standard token that group only serves for denying.

> **Source:** the “deny only” use and integrity, adapted from [SID Attributes in an Access Token](https://learn.microsoft.com/en-us/windows/win32/secauthz/sid-attributes-in-an-access-token) and [Mandatory Integrity Control](https://learn.microsoft.com/en-us/windows/win32/secauthz/mandatory-integrity-control); the backup privilege, from [File security and access rights](https://learn.microsoft.com/en-us/windows/win32/fileio/file-security-and-access-rights). They are by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary, our own cases and listings. For reference only: [How User Account Control works](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/user-account-control/how-it-works); [Getting to Know User Account Control](https://learn.microsoft.com/en-us/previous-versions/tn-archive/cc512679(v=technet.10)), by Mark Minasi, which tells how the standard token is built; [Administrator protection](https://learn.microsoft.com/en-us/windows/security/application-security/application-control/administrator-protection/), and [MS-DTYP](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-dtyp/4f1bbcbb-814a-4c70-a11e-2a5b8779a6f9), §2.5.3.2, for the owner account.
