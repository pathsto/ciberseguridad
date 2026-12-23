---
original: 98d2f0649536
---
# The walk goes on until something cuts it (8 min)

The walk ends in one of three ways:

1. **An entry denies** something that still has to be granted: denied.
2. **Nothing is missing any more**: allowed. What was asked for can come from one entry or be gathered from several.
3. **The list runs out** and something is still missing: denied, even if no entry says `(DENY)`.

The third ending is called **implicit denial**. No entry settled it: there was none that was enough.

Microsoft’s page says that what cuts is a denial of “any of the requested access rights”. The specification, more precise, keeps count of what is missing and compares each denial with that count. Denying something that an earlier entry already granted changes nothing.

## A worked case: counting what is missing

Same fictional workshop, another sample listing:

```text
C:\Taller> icacls tarifas.txt
1  tarifas.txt BUILTIN\Users:(R)
2              FUELLE\Taller:(M)
```

Nélida, the owner, is in `Users` and in `Taller`. Celeste keeps the accounts and is only in `Users`. Both open `tarifas.txt` with an editor that asks to read and change: `RD`, `WD` and `AD`.

| | Missing for Nélida | Missing for Celeste |
| --- | --- | --- |
| Before starting | `RD`, `WD`, `AD` | `RD`, `WD`, `AD` |
| After entry 1 | `WD`, `AD` | `WD`, `AD` |
| After entry 2 | nothing | `WD`, `AD` (not in `Taller`) |
| Result | allowed by entry 2 | denied, by no entry |

The file doesn’t “half open” for Celeste. It was a single request and the whole of it is denied. With a program that asked only for `RD`, entry 1 was enough.

Compare it with Linux, where **a single** class is chosen (owner, group or others) and it isn’t added to another. Here all the entries for your account and your groups count, in order.

## Why the order isn’t just any order

Windows tools arrange the list like this:

1. denials set on that file;
2. permissions set on that file;
3. denials inherited from the folder;
4. permissions inherited from the folder.

`icacls` marks the inherited ones with `(I)`. With this order, a denial set on the file always wins. An inherited one doesn’t: a permission set on the file comes before it.

The order is a convention, not a guarantee. A program can write the list another way, and the system goes through it as it is. `icacls <file> /verify` looks for badly ordered lists.

## Empty isn’t the same as missing

- An **empty** list grants nothing: every request is denied by the third ending.
- A file **with no list** has no rules to look at: anyone is allowed everything.

## Complete it yourself

On paper, without reading on. Ramiro is in `Taller` and in `Aprendices`:

```text
C:\Taller> icacls repuestos.txt
1  repuestos.txt FUELLE\ramiro:(R)
2                FUELLE\Aprendices:(I)(DENY)(RD,WD,AD)
3                FUELLE\Taller:(I)(M)
```

- If the request is to read: after entry 1, ______ is missing. Result: ______, by entry ______.
- If the request is to read and change: after entry 1, ______ is missing. Entry 2 ______. Result: ______.

You’ll use it in the check.

> **Source:** the three endings and the order, adapted from [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object) and [Order of ACEs in a DACL](https://learn.microsoft.com/en-us/windows/win32/secauthz/order-of-aces-in-a-dacl); the empty and the missing list, from [Null DACLs and Empty DACLs](https://learn.microsoft.com/en-us/windows/win32/secauthz/null-dacls-and-empty-dacls); `(I)` and `/verify`, from [icacls](https://learn.microsoft.com/en-us/windows-server/administration/windows-commands/icacls). They are by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary, our own cases and listings. The count of what is missing comes from §2.5.3.2 of [MS-DTYP](https://learn.microsoft.com/en-us/openspecs/windows_protocols/ms-dtyp/4f1bbcbb-814a-4c70-a11e-2a5b8779a6f9), for reference only.
