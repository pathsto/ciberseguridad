---
original: 1a27e5105d30
---
# Solution: decide by hand and with a function

## Part 1

- **AccessCheck:** the first entry denies access to Thread A’s account. The system stops there and doesn’t look at the other two.
- **UAC:** `explorer.exe`, the desktop, starts with the standard token. The programs a person opens descend from it and inherit that token, unless an elevated one is approved.

| Name | End of the SID | Belongs to the machine? | Tokens |
| --- | --- | --- | --- |
| `FUELLE\nelida` | 1001 | Yes | Both of Nélida’s |
| `FUELLE\ramiro` | 1002 | Yes | Ramiro |
| `FUELLE\celeste` | 1003 | Yes | Celeste |
| `FUELLE\Taller` | 1004 | Yes | Ramiro and both of Nélida’s |
| `FUELLE\Aprendices` | 1005 | Yes | Ramiro |
| `Everyone` | `S-1-1-0` | No, the same on all | All |
| `BUILTIN\Users` | 545 | No, the same on all | All |
| `BUILTIN\Administrators` | 544 | No, the same on all | Nélida: in the standard one, only for denying; in the elevated one, for allowing and denying |

## Part 2

| Request | Walk | Result | Entry |
| --- | --- | --- | --- |
| 1 | Entry 1 denies `WD` and `AD`, which nobody asked for. Entry 2 gives `RD`: nothing is missing. | allowed | 2 |
| 2 | Entry 1 denies what is asked for. | denied | 1 |
| 3 | Entry 1 isn’t for Celeste. Entry 2 gives `RD`; `WD` and `AD` are missing. Entry 3 isn’t for Celeste. The list runs out. | denied | none |
| 4 | Entry 1 isn’t for Nélida. Entry 2 gives `RD`. Entry 3 gives `WD` and `AD`. | allowed | 3 |
| 5 | Entry 1 gives `RD`. Entry 2 denies `RD`, which is no longer missing. Entry 3 gives `WD` and `AD`. | allowed | 3 |
| 6 | Entry 1 isn’t for Nélida. Entry 2 is for `Administrators`, which with this token counts for allowing. | allowed | 2 |

**Request 3** tempts you with entry 2, because it’s for Celeste and gives something. That one didn’t settle it: it granted a part, and the request was denied for what never turned up.

**Request 5** is the oddest. Someone put a denial of reading for `Aprendices` on the folder, and Ramiro reads all the same because of the permission set in their name on the file. If the intention was that they shouldn’t read, entry 1 is one too many.

## Part 3

| Nélida’s token | Read `caja.txt` | Change `agenda.txt` |
| --- | --- | --- |
| Standard | denied, none | denied, 1 |
| As administrator | allowed, 2 | denied, 1 |
| Imaginary, without the group | denied, none | allowed, 2 |

- **Where it shows:** in `caja.txt`, removing the SID or leaving it only for denying makes no difference, because the entry allows. In `agenda.txt` the entry denies: with the SID present it cuts and without it, it doesn’t.
- **Elevating doesn’t help** in `agenda.txt`: with the elevated token entry 1 is valid too. It would have to be taken out with `icacls agenda.txt /remove:d BUILTIN\Administrators`. That one is enough, because entry 2 already gives `M` to `Taller`, where Nélida is.
- **With sudo** the editor runs as root, another account. Elevated with UAC in the classic mode, it runs as Nélida, with the same SID and more uses enabled.

## Part 4

`caso.py` stores SIDs; the names stayed only as variables, so you can read it. The comparison doesn’t use them, just as in Windows.

A function that follows the rule:

```python
def decidir(token, lista, pedido):
    if lista is None:
        return "permitido", None
    faltan = set(pedido)
    for numero, entrada in enumerate(lista, start=1):
        uso = token.get(entrada["sid"])
        if uso is None:
            continue
        if entrada["tipo"] == "niega":
            if faltan & entrada["permisos"]:
                return "negado", numero
        elif uso == "habilitado":
            faltan = faltan - entrada["permisos"]
            if not faltan:
                return "permitido", numero
    return "negado", None
```

`continue` moves on to the next entry. The empty list doesn’t need a separate case: the loop doesn’t go round even once and reaches the last `return`. If you wrote it another way and `check.sh` accepts it, that’s fine too.

Common slips:

- Comparing the denial with `pedido` (the request) and not with `faltan` (what is missing): it fails on request 5.
- Looking at all the denials first: it also fails on 5, because it ignores the order.
- Treating `"solo-negar"` as if the SID weren’t there: it changes `agenda.txt`.
- Writing `if not lista` for the file with no list: it also catches the empty list, which is the opposite.

**What it shows:** that your function gives the same as the reference one in those cases. **What it doesn’t:** that a real program works on a real Windows. The function doesn’t look at integrity levels, privileges, the owner account or the permissions a program asks for besides reading and writing.

## Part 5

**The points of the report**

1. **False.** Entry 2 is for the SID ending in 1006, the deleted account (fact E). The current one ends in 1009 (fact B). Entry 2 doesn’t reach Fabián, and on top of that entry 1 denies `WD` and `AD` through `Becas`.
2. **False.** No entry denies `Administrators`: entry 3 allows it everything. In Dora’s standard token that group is only for denying, so entry 3 is skipped (fact C). Entry 4 gives `RD`, and `WD` and `AD` are still missing. It’s denied by no entry.
3. **Correct.** Entry 4 gives `RD` to `Estudio`.
4. **Not advisable.** Dora could save, and entry 1 would stop whoever is in `Becas`, because denials set on the file go first. But any other account on the machine could also change and delete the catalogue.

**The walks**

| Request | Walk | Result |
| --- | --- | --- |
| Fabián reads: `RD` | 1, denies something not asked for. 2, another SID. 3, not in the token. 4 gives `RD`. | allowed, 4 |
| Dora saves, standard: `RD`, `WD`, `AD` | 1 and 2, not Dora’s. 3, only for denying: skipped. 4 gives `RD`. `WD` and `AD` are missing. | denied, none |
| Dora saves, as administrator | 1 and 2, not Dora’s. 3 gives `F`. | allowed, 3 |

**The smallest change:** an entry in Dora’s name with what is missing, such as `icacls catalogo.txt /grant "CARRETE\dora:(WD,AD)"`. Also reasonable are `(W)`, which adds the attributes that many programs ask for when writing, `(M)`, which adds deleting, or a group of its own if there are going to be more people. Entry 2 is no use to the new account and is worth taking out with `/remove:g` and the full SID, with a `*` in front, but it isn’t what stops Dora: it’s another task.

**The tests:** Dora saves with the editor without elevating, and it has to work. Fabián, with their account, tries to save, and it has to fail. Testing only the first doesn’t show whether you opened too much.

**What isn’t known:** whether the real editor asks for something more than those three permissions; which account is the owner, which can change the list; whether anyone used the deleted account before March; who else is in `Estudio`, and why `Becas` can’t write.
