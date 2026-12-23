---
original: 778c0e5554a2
---
# Reference solution: the nursery, account by account

Compare criteria, not words. The output is from a run on Debian 13; on your machine the dates and account numbers may change.

## 1. Read and prepare

- **The handbook:** it says locking “only prevents password-based logins” and that someone may still get in with an SSH key. The account has to be expired as well, with `chage -E 1` or `usermod -e 1`.
- **ANSSI:** R30, remove the accounts that aren't used. R34, disable service accounts: they don't need to open a session. R35, an account of its own, just for itself, for each service. The command is `usermod -L -e 1`: `-L` locks the password and `-e 1` expires the account. It combines the two closings.

## 2. The table

| Account | Person responsible | Reason | Situation | Password | Expiry | Test |
| --- | --- | --- | --- | --- | --- | --- |
| `irupe` | Irupé Sosa | Reviews shifts and sheets | ok | usable | never expires | `passwd -S`: `P`; `chage -l`: `never` |
| `teo` | Teo Maidana | Posts the notices | missing | - | - | `getent passwd teo` shows nothing |
| `bruno` | - | - | extra | usable | expired | `chage -l`: `Jun 01, 2026` |
| `turnos` | Irupé Sosa | Runs the service | ok | locked | never expires | `passwd -S`: `L`; `nologin` shell, no key |
| `etiquetas` | - | Prints labels | no owner | locked | never expires | `lista.csv`, second column empty |
| `nahuel` | - | - | extra | locked | never expires | `passwd -S`: `L`; has `authorized_keys` |

The person responsible for `bruno` can stay as it appears on the list: the reason has run out, and that's why it's extra all the same. There's also a line for the system accounts and another for your own; the checker doesn't compare them.

- **`turnos` is `ok` even though it isn't expired:** R34 would also ask for it to be expired. The table describes what's there: it has a person responsible and a reason.
- **The two directions:** `teo` is only on the list and `nahuel`, only on the machine. A filter from 1000 up would have missed `turnos` and `etiquetas`.
- **Which one someone who shouldn't can get in with:** `nahuel`. Someone locked the password and took the removal as done, but the account didn't expire and has a key. Whoever holds the private part can get in.
- **Which looks open and is closed:** `bruno`. `passwd -S` shows `P`, and the account expired on 1 June, the day after the last one worked.

They're two opposite mistakes, and they come from looking at a single command.

## 3. The doors

| State of `prueba` | Password over SSH | Key over SSH | `su` |
| --- | --- | --- | --- |
| 1. Just created | gets in | gets in | gets in |
| 2. Password locked | no | **gets in** | no |
| 3. Locked and expired | no | no | no |
| 4. Expired, with the password unlocked | no | no | no |

- **The open session** answered `prueba` after the account expired. It was cut off only with `pkill`.
- **What row 4 is for:** in row 3 there are two closings at once, and you don't know which one stopped the password. In row 4 the password is good and it doesn't get in either: the expiry stopped it.
- **The log:** the rejection because of the password says `Failed password for prueba`. The one because of the account says `Access denied for user prueba by PAM account configuration`, and it also shows in row 4 with the right password, without any `Failed password`: it passed the first question and not the second.
- **What it doesn't prove:** that there are no other ways in. Three were tried. Root can still act as that account, and a program that doesn't go through PAM doesn't look at the expiry.

## 4. Before deleting

- **Outside its folder** there were two: `/srv/vivero-quintral/notas.txt` and `/var/tmp/prueba-copia.txt`. A reasonable choice: the notes go to Irupé, who keeps the sheets, and the old copy is deleted. Another is fine, if it says why.
- **After `userdel`**, `ls -l` shows the number instead of the name. `-nouser` finds the same files, including those in `/home/prueba`, because `userdel` without `-r` doesn't delete the folder. `-user prueba` doesn't work because that name no longer exists.
- **`teo` got the same number** `prueba` had, and became the owner of `notas.txt`, whose permissions were `rw-------`. Nobody decided it: `useradd` took the next number. What was done on purpose is deleting the account without settling its files; in a real removal, that comes first.

## 5. In order

1. `sudo usermod -L -e 1 nahuel`. The test: `chage -l nahuel` shows `Jan 02, 1970`. With `prueba` you saw that this state stops all three doors on this machine, with this SSH configuration. You didn't try Nahuel's key: it's a conclusion by similarity, and it's best to say so. If their key were in another account, expiring `nahuel` wouldn't stop it.
2. `macetas.txt`, an order from March. I'd ask Irupé, who is in charge.
3. Nothing changes in the table today: the list still names nobody. What changes is the decision, because the reason ended in August. The order: Irupé corrects the list, close the account, see that nothing uses it, look for its files and delete it. `etiquetas` has none.
4. `nahuel` becomes `expired` and stays `extra`, because it still exists. `teo` becomes `ok`, with the password `locked` and `never expires`: `useradd` creates it without a usable password, and nobody can get in until one is set.
5. `comm -13` shouldn't show anything.

## 6. The clock workshop

1. **Today:** `mirta`, with a password or with her key; `ramiro`, with a password, because the date is the first closed day and today is his last day; `copias`, with its key. `sergio` doesn't get in by either route. **The day after tomorrow:** the same except `ramiro`, which closed without anyone doing anything.
2. **The backup of the photos breaks.** `copias` has its password locked because it doesn't need one: it gets in with a key. Expiring it cuts off that way in. Two facts together show it: the reason says it receives something every night from another computer, and it has `authorized_keys`. The `L` is the same as `sergio`'s and means something different in each case.
3. Ask Mirta who it is and whether anything uses it; expire it, which takes away nothing that works today by those two routes and keeps a key added tomorrow from opening it; review the 340 files and give them an owner; delete it at the end.
4. For example: that `copias` hasn't received anything for months, that a program runs as `sergio`, or that the SSH server accepts sign-ins some other way. Any fact is fine if you say which answer it changes.
