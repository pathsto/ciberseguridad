---
original: 6ba1e97819af
---
# An account is a number and a list decides (8 min)

In Linux, a file has an owner account, a group and nine permission letters. Windows stores something else: a **list** of entries, which can be short or long. To know whether a program can open a file you need two things: who is asking and what that list says.

## Who is asking: the token

When someone signs in, Windows builds an access **token**: an object that says which account and which groups they act with. Every program that person opens gets a copy. If they’re added to a group later, the token already built doesn’t change: the group appears when they sign in again.

There are no names inside. There are **SIDs** (security identifiers), an identifier that Windows gives to each account and each group:

| Account or group | SID |
| --- | --- |
| `FUELLE\ramiro` | `S-1-5-21-1111111111-2222222222-3333333333-1002` |
| `BUILTIN\Users` | `S-1-5-32-545` |
| `BUILTIN\Administrators` | `S-1-5-32-544` |
| `Everyone` | `S-1-1-0` |

In the first row, `FUELLE` is the name of the computer, the three long numbers belong to that machine and the last one, 1002, belongs to the account. The other three are the same on every Windows machine. One in Spanish calls them Usuarios, Administradores and Todos, with the same SID.

A file’s list also stores SIDs. That’s why renaming an account doesn’t take anything away from it. If it’s deleted and another one is created with the same name, though, the new one gets a new SID: to Windows it’s a different account.

> **Source:** adapted from [Access tokens](https://learn.microsoft.com/en-us/windows/win32/secauthz/access-tokens) and [Security identifiers](https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/understand-security-identifiers), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary and our own examples. The `FUELLE` SIDs are made up.

## What the list says

The list is called a **DACL** (discretionary access control list) and each line is an **entry** (ACE, access control entry). An entry says three things: whether it allows or denies, to which SID and which permissions.

The `icacls` command shows it. Fictional case: a workshop that restores bandoneons, the squeezeboxes used in tango. This is a sample listing, written for the class in the form the tool uses. We added the numbers on the left:

```text
C:\Taller> icacls afinaciones.txt
1  afinaciones.txt FUELLE\Aprendices:(DENY)(WD,AD)
2                  FUELLE\Taller:(M)
3                  BUILTIN\Administrators:(F)
```

`Taller` is the workshop’s group and `Aprendices`, the apprentices’. Without `(DENY)`, the entry allows. The letters are the permissions:

| Letters | What they allow in a file |
| --- | --- |
| `RD` | Read the content |
| `WD`, `AD` | Write and append at the end: together, change the content |
| `R` | Read. Includes `RD` |
| `M` | Read, execute, change and delete. Includes `RD`, `WD` and `AD` |
| `F` | Everything, including changing the list |

`R`, `M` and `F` also bring permissions that the class doesn’t count, such as reading the file’s date.

## A worked case

Ramiro is an apprentice. Ramiro’s token has their own SID and those of `Everyone`, `Users`, `Taller` and `Aprendices`. The system goes through the list **from the first entry**.

**Ramiro wants to read.** The program asks for `RD`.

1. Entry 1 is for `Aprendices`, which is in the token. It denies `WD` and `AD`. Nobody asked for that: carry on.
2. Entry 2 is for `Taller`, which is in the token. It gives `M`, which includes `RD`. Nothing is missing: **allowed by entry 2**. Entry 3 isn’t even looked at.

**Ramiro wants to change it.** The program asks for `WD` and `AD`.

1. Entry 1 denies exactly what it asks for: **denied by entry 1**. It doesn’t matter that entry 2 allows it, because the walk never gets there.

A denial doesn’t close the file. It closes what it names, to whom it names, if the walk reaches it.

> **Source:** the rule, adapted from [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object); the letters, from [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls). Both are by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary, our own case and listing.
