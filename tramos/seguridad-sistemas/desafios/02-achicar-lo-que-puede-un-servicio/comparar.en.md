---
original: 81e7496431d9
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** a and b in part 2 do not count, nor do the tests of the profile in part 5. Four tests are enough there: one that works and one that fails for the unit, and the same for the key. Each objective is “achieved” with the rest.
-->

## 1. The unit

**a. What is wrong or too much.** Four are enough, if one of them is the second:

- `AmbientCapabilities=CAP_DAC_READ_SEARCH` allows reading any file on the machine, including `/etc/shadow`. Someone added it so the service could read `prestadas`.
- **`ReadWritePaths=-/srv/atril/cuadernilos`** has a single “l” in `nilos`. With the hyphen in front, systemd skips a path that does not exist and gives no warning. It goes unnoticed today, because `full` leaves `/srv` writable. With `strict`, `partituras` cannot save anything.
- `Environment=AFINADOR_CLAVE=…` shows the key to any account on `atril` that uses `systemctl show`. `qpdf` inherits it too.
- `ProtectSystem=full` does not touch `/srv`, `/var` or `/home`.
- Nothing hides `contratos` or `/home`.
- `NoNewPrivileges=yes` is missing: a setuid program can give it new permissions.

**b. A unit that meets the requirements:**

```ini
[Service]
User=partituras
SupplementaryGroups=prestamos
LoadCredential=clave-afinador:/etc/partituras/clave-afinador
CapabilityBoundingSet=
NoNewPrivileges=yes
ProtectSystem=strict
ReadWritePaths=/srv/atril/cuadernillos
PrivateTmp=yes
ProtectHome=yes
InaccessiblePaths=/srv/atril/contratos
ExecStart=/usr/bin/python3 /opt/atril/partituras.py
```

| Line | What it is there for |
| --- | --- |
| `User` | It does not run as root |
| `SupplementaryGroups` | It reads `prestadas` through the group, without the capability |
| `LoadCredential` | It gets the key in a file that only the service's account and root can open. `qpdf` no longer inherits it |
| `CapabilityBoundingSet` | An empty ceiling: none |
| `NoNewPrivileges` | It gains no permissions by running another program |
| `ProtectSystem` and `ReadWritePaths` | It writes only in its folder |
| `PrivateTmp` | It has its own `/var/tmp` for temporary files |
| `ProtectHome` | It does not see the personal folders |
| `InaccessiblePaths` | It cannot enter `contratos`, even though it is open |

`qpdf` runs with the same account. If someone swapped it for another program, that program could open the file. What was cut off is that it receives the key without asking and that the rest of the machine sees it.

**Outside the unit:** the file `/etc/partituras/clave-afinador`, owned by root, with `-rw-------` permissions, in a folder that is also root's alone.

**These also meet the requirements:**

- Adding the `partituras` account to the `prestamos` group, instead of `SupplementaryGroups=`.
- `ReadWritePaths=/srv/atril/cuadernillos /var/tmp`, without `PrivateTmp`.
- `TemporaryFileSystem=/srv:ro`, and then showing it only `originales`, with `BindReadOnlyPaths=`, and `cuadernillos`, with `BindPaths=`. That way `contratos` does not even appear.
- Closing `contratos` to the other accounts, if the administration can still get in.
- Leaving out `CapabilityBoundingSet=`. With `NoNewPrivileges=yes` and without the capability, the service has nowhere left to get one from.

**These do not:**

- Removing the capability and forgetting the group: borrowed sheet music stops coming out.
- Copying `cuadernilos` into the new unit.
- `ProtectHome=read-only`: it stops writing, not reading.
- `SetCredential=`: systemd shows that value to anyone.
- `EnvironmentFile=`: `systemctl show` no longer shows it, and `qpdf` still inherits it.
- `PrivateNetwork=yes`: it cannot reach `afinador`.

**c. `metronomo`.** `metronomo.timer` started it. A disabled service can start if another unit asks for it. It is fixed with `sudo systemctl disable --now metronomo.timer metronomo.service`. `mask` on the service works too, if its file is not in `/etc/systemd/system`: there, `mask` refuses. To check it, `metronomo.timer` no longer appears in `systemctl list-timers` and, after more than half an hour, `is-active` says `inactive`.

**Objective 1 is “achieved”** if your unit lets it do everything in the table and nothing on the other list, if only root can read the key's file, if you found the misspelled path and three others, and if you named the timer.

## 2. Who stopped what

**a. On `atril`:**

| | Do you allow it? | With what, or why not |
| --- | --- | --- |
| A | yes | `/srv/atril/originales/1890/ r,` |
| B | yes | `/srv/atril/originales/1890/*.pdf r,` |
| C | yes | The rule for B already includes it. It is not enough: look at D |
| D | not needed | `misa.pdf` is `-rw-------` and belongs to another account. Correct the file: `chmod 644` |
| E | yes | `/etc/atril/instrumentos.csv r,` |
| F | no | The index no longer uses the soloists |

Line D has no path because what stops it is not a file rule. Root needs that capability to read a file whose permissions deny it. Adding `capability dac_read_search,` also makes the index work. It is more than needed: it holds for every file the profile allows reading. If you chose it and said that, it counts.

For the folders, `/srv/atril/originales/**/ r,` together with `/srv/atril/originales/**.pdf r,` works too. It reaches every folder inside, `prestadas` included: choose it knowing that. `/srv/atril/** r,` does not work: it opens `contratos`.

**b.** The profile applies when `/opt/atril/indice.py` is executed. With `python3` in front, what is executed is `/usr/bin/python3`, and it runs without a profile. That is why it read the file and left no line. Change the task so that it executes `/opt/atril/indice.py` by its path. If you move it to a systemd service, you can also name the profile with `AppArmorProfile=indice`.

**c. On Windows:**

| | Is it allowed? | What decides it |
| --- | --- | --- |
| g | yes | Entry 1 is not for Amparo. Entry 2 gives `RD`; entry 3, `WD` and `AD`. Nothing is missing |
| h | no | Entry 1: it denies `WD` and `AD`, which are needed |
| i | yes | Entry 2. Entry 1 does not deny `RD`, so it goes on |
| j | no | Entry 4 is skipped, because that group is there only to deny. The list ends and `RD` is missing |
| k | no | The token was built yesterday, without `Musicos`. The list is fine: the service has to be restarted |

**Objective 2 is “achieved”** if the answers and who decides them match, in all three blocks.

## 3. Is the fix running yet?

The row that counts is the one for `trixie`.

| Machine | Is the fix running? | The fact | What you do |
| --- | --- | --- | --- |
| `atril` | **no** | `maps` says `(deleted)`: the process uses the old file, from `u10`, which is earlier than `u11`. `u12` carries the fix, but it is not running yet | Restart `partituras` and look again |
| `tablero` | **no** | `u8` is earlier than `u11`. The number is compared as a number | Update and restart the service |
| `afinador` | **cannot be known** | It is not the package Debian published. Whoever built it chose the number | Install Debian's, restart, and look at what else came from there |

On `tablero`, not saying `(deleted)` means that what is installed is what is running. What is installed is what is wrong. On `afinador`, `5.4.0-1` is higher than everything, and it does not prove what code is inside.

**Objective 3 is “achieved”** if the three answers match, with their fact and with what you do.

## 4. A key in plain sight

**a.** Any account on `atril` could see it with `systemctl show partituras -p Environment` or with `systemctl cat partituras`. It was also in the environment of `qpdf`.

**b.** `tablero` still has to move to the new one: R4 shows it with `a1`. `a1` still has to be withdrawn and checked to be refused. One service working with `a2` says nothing about `a1`.

**c. The steps:**

1. Issue `a2`. Both work.
2. On `atril`, store `a2` in its root-owned file, with the new unit, and restart `partituras`.
3. The same on `tablero`.
4. Look in the log of `afinador` that both used `a2`.
5. Withdraw `a1` on `afinador`.
6. Test: both services work and a request with `a1` is refused.
7. Find out who made R6.

**d.** **R7**, at 12:00:04. Only then had both services used `a2`. R6 shows that someone made a request with `a1` from `atril`, twelve minutes after `partituras` was restarted. It does not say who or with which program: it can be a forgotten script or someone who copied the key. That is not a reason to wait. It is one more reason to withdraw it.

## 5. Both sides

| It has to work | It has to fail |
| --- | --- |
| A booklet with a borrowed piece is saved | With the same unit, reading `contratos/solistas.csv` |
| `partituras` gets the tuning with `a2` | With the same unit, reading a file in `/home` |
| `tablero` gets the tuning with `a2` | With the same unit, writing in a test folder in `/srv` where any account can write |
| The index, in enforce, includes `vals.pdf` and `misa.pdf` | The index, in enforce, tries to read `solistas.csv`: a `DENIED` line is left |
| `maps` for `partituras` no longer says `(deleted)` | A request to `afinador` with `a1` |

The first three on the right need a program that tries it, run with the same unit. `partituras` never tries it, so seeing that it works does not prove it. Use files and folders that ordinary permissions would let it open: otherwise you do not know whether the unit stopped it.

**A limit.** The tests answer for what they try. They do not say whether someone read something with the earlier capability, or who copied `a1`.

**Objective 4 is “achieved”** if:

- in 4a you named two places or ways to see `a1`, and who could, and in 4b, what is still missing;
- no service is left without a key in your order, and `a1` is withdrawn at the end;
- you named R7, and what R6 shows and what it does not;
- there are four tests that work and four that fail, true with what you wrote, and they touch the unit, the profile and the key;
- the limit is true.

## What to do next

If all four are “achieved”, pick one fact from each, check it and close the challenge. If one is “not yet”, fix that part and compare again.

If an assistant told you something else, ask it for the line or the entry that decides it and follow it yourself in the case.

To see whether you understood it, answer without looking: what would change in the unit if `partituras` had to answer on port 80? And if `a1` allowed deleting the tunings?

> **Source:** what each directive does, from [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html), and how a timer activates a unit, from [systemd.timer(5)](https://manpages.debian.org/trixie/systemd/systemd.timer.5.en.html); the profiles, from [apparmor.d(5)](https://manpages.debian.org/trixie/apparmor/apparmor.d.5.en.html); the order of versions, from [deb-version(7)](https://manpages.debian.org/trixie/dpkg-dev/deb-version.7.en.html). These manuals are only linked. How a Windows list is gone through, from [How AccessCheck Works](https://learn.microsoft.com/en-us/windows/win32/secauthz/how-dacls-control-access-to-an-object), and the group that is only used to deny, from [SID Attributes in an Access Token](https://learn.microsoft.com/en-us/windows/win32/secauthz/sid-attributes-in-an-access-token), by Microsoft, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en); changes: summary and cases of our own. On December 23, 2026 we ran today's unit, the same one with `strict`, the solution, the variant with `TemporaryFileSystem` and the timer with Debian 13's systemd, in a test container. A program of ours played the part of `partituras` and tried what is allowed and what is not. We ran the profile on Ubuntu 24.04. We did not run the Windows part or the connection to `afinador`: they were followed by hand.
