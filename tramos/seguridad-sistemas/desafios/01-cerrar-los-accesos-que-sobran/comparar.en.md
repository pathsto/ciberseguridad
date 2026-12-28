---
original: e2d130ac83bd
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** a, b, c, d and k in part 2 do not count. Each objective is “achieved” with the rest.
-->

## 1. What departs from what was decided

**a. Who gets in over SSH today:**

| Account | With a password | With a key |
| --- | --- | --- |
| `odile` | yes | yes |
| `ciro` | yes | yes |
| `mabel` | yes | no: it has none |
| `lauti` | no: it is locked | **yes**: locking the password does not touch the key |
| `tadea` | yes | yes |
| `respaldo` | no | yes, and with two keys |
| `anuncios` | no | no |

**b. The thirteen differences:**

| Listing | What departs | The fact |
| --- | --- | --- |
| A | `lauti` is still open | `never`, and its key in B |
| A | `tadea` loses its last day | `Feb 28, 2027`: that day it no longer gets in |
| B | Lauti can get in as `respaldo` | The fingerprint `h3Lx…` is that of Lauti's key, even if the comment says `oficina-2` |
| B | The office's key can do more than copy | It has `command` and not `restrict`: port forwarding is still allowed |
| B | `mabel` cannot get in the way it was decided | It is not listed |
| C | The password gets in | `passwordauthentication yes`: `05-instalacion.conf` wins, because it is read first |
| C | The password also gets in through questions | `kbdinteractiveauthentication yes`: `50-odile.conf` sets it |
| D | `ciro` can do everything | It is in the `sudo` group |
| D | `ciro` can restart other services | The `*` also matches a space and another name |
| D | `ciro` can change any file | An editor running as root opens whatever it is asked to |
| D | `lauti` keeps a rule | `lauti ALL=(root) NOPASSWD: …` |
| E | Lauti is inside right now, twice | PID 2214, and PID 3311 with the fingerprint `h3Lx…` at 23:10. The backup is at 2:00 |
| F | An unused program runs as root | The `s` in `-rwsr-xr-x` on `aforo` |

Two things look like faults and are not. `permitrootlogin without-password` lets root in with a key, and root has none. The shell of `respaldo` is needed: `sshd` runs the fixed command with it. With `/usr/sbin/nologin`, the backup breaks.

**Objective 1 is “achieved”** if the fourteen answers match and the thirteen differences are there, each with its fact. It is fine if one only appeared in part 3 or in part 4.

## 2. Ten logins

| | Does it get in? | What decides it |
| --- | --- | --- |
| a | yes | Line 2 accepts the password. In `account`, line 6 says yes |
| b | no | Line 2 does not accept a locked password and line 3 ends it |
| c | no | Line 1. After four failures the account is held back for fifteen minutes. The right password is not enough |
| d | **yes** | Line 6. It is `sufficient`: it ends there, and line 7, which looks at the expiry date, is not read |
| e | yes | 13 = 1 + 4 + 8. Presence, worth 1, and verification, worth 4, are both there |
| f | no | 9 = 1 + 8. The 4 is missing |
| g | no | The origin. With another port it is another origin |
| h | yes | At 10:01:24 the current step is the one from 10:01:00. The code belongs to the previous one and was not used |
| i | no | It was already used |
| j | no | At 10:06:02 the previous step is the one from 10:05:30. This code is two steps back |

**k.** The wrong one is d. Remove line 6. Moving it below line 7, or changing `sufficient` to `required`, also works: what matters is that `pam_unix.so` gets its say. Ciro still gets in.

**l.** The code does not say which page it was typed into. If it arrives in time and unused, the real panel accepts it. The passkey does not sign for the fake page, because the browser tells it which site it is on. The button leaves the old way open: the fake page shows “use a code” and asks for the same as before. For the change to be of any use, that way has to be removed for Mabel's account, or ask there for something that cannot be passed from one page to another either.

**Objective 2 is “achieved”** if the ten match, with what decides them, and if k and l are there. In a and in b, naming one of the two lines is enough.

## 3. A final state that meets the table

**a. The keys:**

```text
odile     ecdsa-sha2-nistp384 AAAA…k1 odile
ciro      ecdsa-sha2-nistp384 AAAA…k2 ciro
mabel     ecdsa-sha2-nistp384 AAAA…k6 mabel
tadea     ecdsa-sha2-nistp384 AAAA…k4 tadea
respaldo  restrict,command="/usr/local/sbin/copiar" ecdsa-sha2-nistp384 AAAA…k5 oficina
```

`lauti` and `anuncios`, none.

**b. sudo.** `ciro` leaves the `sudo` group. `odile` stays. The file ends up like this:

```text
ciro ALL=(root)     /usr/bin/systemctl restart anuncios.service
ciro ALL=(anuncios) sudoedit /srv/circo/funciones.txt
```

**c. SSH.** `PasswordAuthentication no` in `05-instalacion.conf` and `KbdInteractiveAuthentication no` in `50-odile.conf`.

**d. The accounts.** `lauti`, with the password locked and expired: `usermod -L -e 1 lauti`. `tadea` expires on March 1: `chage -E 2027-03-01 tadea`. `respaldo` and `anuncios` do not change. The passwords of `odile`, `ciro`, `mabel` and `tadea` stay usable.

**e. The files.** `aforo` is deleted. `vestuario.txt` now belongs to `mabel`, with the same content.

**These also meet it:**

- On `respaldo`, `command` with `no-port-forwarding,no-agent-forwarding,no-X11-forwarding,no-pty`, and adding `from="192.0.2.30"`.
- Write permission for Ciro on `funciones.txt`, with a group or an ACL, without a sudo rule.
- `sudoedit` as root for that same file: `ciro ALL=(root) sudoedit /srv/circo/funciones.txt`.
- A new SSH file that is read before the others, with both options set to `no`.
- Deleting the `lauti` account, if `vestuario.txt` was handed to someone else first.
- Taking only the setuid bit off `aforo`.
- Locking `tadea`'s password: nobody said it is needed.

**These do not meet it:**

- `passwd -l lauti` and nothing else: its key still gets in.
- The SSH options set to `no` only in `sshd_config`: the other files are read first.
- `PasswordAuthentication no` without the other option.
- A shorter wildcard, such as `restart anuncios.*`: it still matches `anuncios.service ssh.service`.
- `vim` as `anuncios`: it is no longer root, but it opens other files of that account and runs commands with it.
- Locking Ciro's or Mabel's password: SSH ends up fine and the box office shuts them out.
- Expiring `respaldo` or giving it `/usr/sbin/nologin`: there is no backup tonight.

**Objective 3 is “achieved”** if, account by account, nobody can do more than the table says and nobody loses something they need.

## 4. An order that shuts nobody out

1. I open a second session as `odile` and leave it alone. I keep a copy of the files I am going to touch.
2. **I close what is Lauti's.** I expire the account, remove k3 from `lauti` and from `respaldo`, and delete the rule.
3. Only then do I cut the two sessions, PIDs 2214 and 3311. The other way round, Lauti could get back in.
4. I add `restrict` to the k5 line and ask the office for a test backup now, without waiting until 2:00.
5. I replace the rules in `/etc/sudoers.d/circo` with the two above, using `visudo`, which checks the syntax. I take Ciro out of the `sudo` group and Ciro tries both tasks. Groups are read at login: I check it in a new session of Ciro's.
6. I correct the date for `tadea`. I delete `aforo` and hand over `vestuario.txt`.
7. **I install Mabel's key and Mabel gets in with it**, in a new connection.
8. I schedule a way back: in ten minutes both SSH files are restored and reloaded, unless I cancel it.
9. I change both options, look at `sshd -T` and reload.
10. I test from another terminal. If all is well, I cancel the way back and close the old session.

**Tests:**

| It has to work | It has to fail |
| --- | --- |
| `odile` gets in with k1 and uses `sudo` | `mabel` with a password, with a client that only offers `password` |
| `ciro` restarts `anuncios.service` | `mabel` with a password, with a client that answers questions |
| `ciro` corrects `funciones.txt` with `sudoedit` | Looking for the fingerprint `h3Lx…` in every `authorized_keys`: it does not appear |
| `mabel` gets in with k6 | `ciro` restarts `anuncios.service ssh.service` |
| The office receives a backup with k5 | `ciro` reads `/etc/shadow` with `sudo` |
| `mabel` gets into the box office program | k5 asks for port forwarding |

Lauti has Lauti's key: that is why you look for its fingerprint, instead of trying to get in with it.

**A limit.** The tests look at how the machine ended up. They do not say what Lauti did in `respaldo` since 23:10, or whether something was left somewhere else.

**Objective 4 is “achieved”** if:

- Mabel's key is tested before passwords are closed;
- there is an open session and a way back, and it is tested with a new connection;
- both of Lauti's sessions are cut after removing the access;
- the backup is tested with time to fix it;
- there are four tests that work and four that fail, all true with your final state, and a true limit.

The rest can go in another order.

## What to do next

If all four are “achieved”, pick one fact from each, check it and close the challenge. If one is “not yet”, fix that part and compare again.

If an assistant told you something else, ask it for the line, the account or the step that decides it and follow it yourself in the listings.

To see whether you understood it, answer without looking: what would change if Ciro also had to restart `ssh.service`? And if the office changed computers?

> **Source:** what each option does, from the manuals, which are only linked: [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html), [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html), [sudoers(5)](https://manpages.debian.org/trixie/sudo/sudoers.5.en.html), [chage(1)](https://manpages.debian.org/trixie/passwd/chage.1.en.html), [pam.conf(5)](https://manpages.debian.org/trixie/libpam-runtime/pam.conf.5.en.html) and [pam_faillock(8)](https://man7.org/linux/man-pages/man8/pam_faillock.8.html). The standard for the codes is [RFC 6238](https://www.rfc-editor.org/rfc/rfc6238.html), §5.2, and the one for passkeys, [Web Authentication, Level 3](https://www.w3.org/TR/webauthn-3/), §6.1 and §7.2. On December 23, 2026 we set up these accounts, keys, rules and files in a Debian 13 container and tried today's logins, those of the final state and rows a, b, c and d. `systemctl` was a stand-in there, because the container had no systemd. Rows e to j were followed by hand.
