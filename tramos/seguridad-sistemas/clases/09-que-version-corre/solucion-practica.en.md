---
original: 3eab6b327fda
---
# A reference solution

The outputs are from the lab, run by its `probar.sh` on Debian 13 on 23 December 2026. If yours says something else, yours counts: write it down and look for the cause. Versions and dates change with every update.

## 1. The readings

- The signed file is `InRelease`. It has the hashes of the `Packages` lists.
- The handbook says that binary packages are usually not signed: their integrity is checked with hashes that come from a trusted source.
- In Debian 13 the keys are in `/usr/share/keyrings/`, and that’s where the file used in part 2 is. The `debian-archive-keyring` package also leaves copies in `/etc/apt/trusted.gpg.d/`, the folder the handbook shows.
- Debian touches the old version in order to change as little as possible. The two ways to find out whether yours is secure are looking at its changelog and comparing its exact number with the one in Debian’s advisory.

## 2. Where it comes from

| File | Does it verify? | Why |
| --- | --- | --- |
| `InRelease` | Yes, exit code 0 | The signed text is the one Debian signed |
| `alterado` | No, exit code 1 | One letter changed inside what was signed |
| `agregado` | Yes, exit code 0 | The new line was left outside: the signature doesn’t speak about it |

**The surprise in step 7.** `firmado-2` exists and says `Label: Debiam…`: `sqv` wrote it anyway, even though the signature failed. The file existing isn’t enough: first you look at the exit code. `firmado-3` has only the true `Label`, because what’s outside doesn’t go through to the output.

**The chain.** The hash of `Packages` has to be in `firmado`, and the `.deb`’s, in the list. The `grep` uses `firmado`, which has already passed the check. `apt-cache show` reads the `Packages` list, and you can trust it once its hash matches. This is the chain for the candidate version: if you didn’t upgrade, it may not be the one you have installed.

**What this doesn’t prove:** that `sudo` has no flaws, or that the installed files are still the same as the package’s. `apt-cache policy` says who offers that version, not where each file on your disk came from.

## 3. Whether it has the fix

**Package and source.** In `login` it doesn’t work: the package says `1:4.16.0-2+really2.41.5…` and the source is `util-linux 2.41.5…`. In `sqv` they differ by a `+b2`, which Debian adds when it rebuilds without changing the source, and the source also has another name. In `sudo` they’re the same.

| Machine | CVE-2025-32463 | CVE-2026-155918 | CVE-2026-96512 |
| --- | --- | --- | --- |
| A | No: `(unstable)`, `1.9.16p2-3` | **Yes**: `trixie`, u5 is earlier than u8 | No: `trixie`, it’s the same u5 |
| B | No: `(unstable)`, `1.9.16p2-3` | No: `trixie`, u9 is later than u8 | No: `trixie`, u9 is later than u5 |
| C | No: `(unstable)`, `1.9.17p2-13` is later | **Yes**: `(unstable)`, no fix | No: `(unstable)`, 13 is later than 9 |
| D | No: `bookworm`, it doesn’t concern it | **Yes**: `(unstable)`, no fix | **Yes**: `(unstable)`, 1.9.13 is earlier |

- The description of CVE-2025-32463 says “before 1.9.17p1”. Going by that alone, A, B and D would look affected.
- C has the highest number and one of the flaws without a fix. B has a lower number and has none of the three.
- Machine A with CVE-2026-155918: “is u5 less than u8?”. Exit code 0: yes, it’s missing the fix.

**Your machine.** A complete conclusion gives version, row and date: “My `sudo` is `1.9.16p2-3+deb13u9`. The `trixie` row, looked at on 23 December, says `…u8`. Mine is later: that flaw doesn’t reach it”. “It’s up to date” isn’t enough.

**`xz-utils`.** Neither of the two reaches it. With CVE-2026-34743 the `trixie` row counts: `deb13u2` is later than `deb13u1`, even though the project fixed it in 5.8.3. With CVE-2024-3094 `(unstable)` counts, and `5.8.1` is later than `5.6.1`. `5.6.1+really5.4.5` is version 5.4.5 with a higher number: Debian went back, and the number had to go up for machines to take it as an update.

**What this doesn’t prove:** that there are no other flaws. You looked at the ones you picked, on that day.

## 4. The eight cases

For those in round 8, which are outputs F:

| Case | Row | Comparison | Does it reach it? |
| --- | --- | --- | --- |
| 1 `zumbido` | `(unstable)` | `13.4-1` is earlier than `1:4.0-2`: the epoch weighs more | Yes |
| 2 `melario` | `trixie` | u9 is earlier than u10 | Yes |
| 3 `propoleo` | `(unstable)`, because the machine is `forky` | No fix | Yes |
| 4 `colmenar` | `trixie` | It’s the same version | No |
| 5 `ahumador` | `trixie` | It’s the same version. With the `(unstable)` row it would come out the other way, because of the tilde | No |
| 6 `panalsync` | `trixie` | It’s the same version, even though the notice talks about 2.5.0 | No |
| 7 `piquera` | `bookworm` | `(not affected)`: there’s nothing to compare | No |
| 8 `trashumar` | `(unstable)` | The source is compared: `2.14.5-1` is earlier than `2.14.5-2` | Yes |

If your round is another one, the order and the numbers change. The rules are these same ones.

## 5. Whether it’s what’s running

- **Before:** `exe` shows the path and the two hashes are the same.
- **After the `mv`:** `exe` ends in `(deleted)` and the hashes are different. The one for `/proc/$pid/exe` is the version doing the work: the old one.
- **After restarting:** the hashes are the same again, `(deleted)` isn’t there and the PID is another.
- **With the library:** `exe` doesn’t say `(deleted)`, and `maps` does. Looking only at the program would have given “all fine”.

**Outputs E.** Still in use are `/usr/bin/sleep` and `libc.so.6`, both from before. `apt` ended without errors and had no way to change a process that was already running. If it were a service, you’d have to restart it with `sudo systemctl restart` and look again.

**What this doesn’t prove:** that the new version has the fix. Part 3 answers that.

**The three answers,** with what was seen on Debian 13:

| Question | Answer | Evidence |
| --- | --- | --- |
| Where does `sudo` come from? | From Debian’s security branch | The index signature gives exit code 0, and the hashes of `Packages` and of the `.deb` match |
| Does it have the fix for CVE-2026-155918? | Yes | The source is `…deb13u9` and the `trixie` row says `…deb13u8` |
| Is what’s running the new one? | For the `balanza`, only after restarting it | `exe` and `maps` without `(deleted)`, and the same hash as the file |

The third is answered process by process. `sudo` doesn’t stay running: each time you use it, the installed one starts.

## 6. The gliding club’s bookings

| Point | Verdict | Record |
| --- | --- | --- |
| 1 | **Wrong** | A and B: the `trixie` row counts, and the installed one is that same version |
| 2 | **Wrong** | C and D: it loads the library when it starts, and it started two days before the library changed. `exe` is about the program, and what changed is another file |
| 3 | **Correct** | B, C and E: it started after the update finished and has no replaced files in use |
| 4 | **Unsupported** | No record looks at requests or access |
| 5 | **Wrong** | E and F: `meteo` already uses the new one and the machine wasn’t rebooted |

**The three answers for `reservas`.** Where it comes from: evidence is missing. No record says which repository offered that version; `apt-cache policy` with the package’s name would. Whether it has the fix: yes, the installed version. Whether it’s what’s running: no.

**What to do.** `sudo systemctl restart reservas`, with a warning beforehand, because it stops for a moment. Afterwards I expect a new PID, and `sudo grep '(deleted)' /proc/PID/maps` not to show `libplaneo`.

**What can’t be known.** Whether anyone took advantage of the flaw between when it came out and now. Nor what the `maps` of `reservas` showed: that it uses the old one comes from the times. It’s worth saving that output **before** restarting, because afterwards it’s gone.

**Where it’s easy to go wrong.** In point 2, by looking only for the word `(deleted)` in `exe`. And in 5, because rebooting the machine would also fix it: it works, and it isn’t needed.
