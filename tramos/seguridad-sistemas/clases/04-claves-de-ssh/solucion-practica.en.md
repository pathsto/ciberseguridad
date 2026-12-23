---
original: 7ad03910d1d4
---
# A reference solution

The output is from the lab, run by its `probar.sh` in the CI with Debian 13's OpenSSH. The fingerprints and dates will be different on your machine. If anything else is different, yours counts: write it down and look for the cause.

## 1. Meet the server and get in

The fingerprint has 384 at the start and `(ECDSA)` at the end. `renata` has the permissions `-rw-------`: only your user reads it. `renata.pub` usually ends up as `-rw-r--r--`: anyone can read it, and that's fine, because it's public. The tablets' public keys, and all the ones in the saved output, have `-rw-------`, because the lab's scripts use `umask 077`: only your user can read what they create. It's the `umask` from class 9 of Computer architecture.

`ssh` asks first about the server's fingerprint and then for the passphrase. The order matters: before using your key, it wants to know who it's talking to. The second time it asks only for the passphrase, because the server's key was saved in `trabajo/known_hosts`.

`echo $SSH_CONNECTION` shows four pieces of data inside the session, and an empty line outside.

In Debian 13, `kex: algorithm` says `mlkem768x25519-sha256` and `host key algorithm`, `ecdsa-sha2-nistp384`. Agreeing the encryption is post-quantum hybrid. The server's signature and yours aren't. `mldsa` doesn't appear in the list of signatures.

**What this demonstrates:** that at the other end is whoever has the key you wrote down. **What it doesn't:** that that computer has no other problem, or that the fingerprint you wrote down came from the cabin. That depends on how you got it.

## 2. The readings

**sshd(8).**

- For nothing: it's there for a person to recognise the key.
- It's ignored and the one on the line runs. What had been asked for is left in `SSH_ORIGINAL_COMMAND`.
- That the client can ask for forwarding unless it's explicitly prohibited, for example with `restrict`.
- In the system's. With a `Z` at the end, in UTC.

**The Debian handbook.**

- Disable that key where it was installed, by deleting it from `authorized_keys`, and replace it with a new one. The passphrase buys time, and the handbook makes clear it isn't infallible.
- The type: here it's `-t ecdsa -b 384`. It's for now: P-384 isn't post-quantum, and neither is RSA.

## 3. The sign's key

| The sign's line | `'echo hola'` | `-W` |
| --- | --- | --- |
| A. No options | Says `hola` | Gets there: `SSH-2.0-OpenSSH…` |
| B. Only `command` | Shows the level | **Gets there** |
| C. Only `restrict` | **Says `hola`** | Rejected: `administratively prohibited` |
| D. `restrict` and `command` | Shows the level | Rejected |

The two middle rows are the whole class: each option leaves open exactly what the other closes.

With `-t`, the server answers `PTY allocation request failed` and the connection ends without showing the level. `PTY` is the terminal that was asked for. Without `-t`, from a terminal, the same warning appears, because `ssh` asks for one too; but then it carries on and shows the level.

**The expiry.** With yesterday's date, the sign sees `Permission denied`, the same as with any key that's no good. The reason is only in the server's log: the client has no need to know it. It's there because this server uses `LogLevel DEBUG`. A real one, as installed, doesn't record the reason: there, you look at the date on the line. Before the 30 days are up, someone has to renew the date or put in a new key. It's best to write down who and when: otherwise, one day the sign stops working.

The final line:

```text
restrict,command="bash /full/path/nivel.sh",expiry-time="YYYYMMDD" ecdsa-sha2-nistp384 AAAA… cartel
```

The order of the options doesn't matter. Writing out one by one the limits that `restrict` brings together is also valid: `no-pty`, `no-port-forwarding`, `no-agent-forwarding`, `no-X11-forwarding` and `no-user-rc`. It's longer, and it doesn't add the ones that appear in the future.

**What this doesn't demonstrate:** that `nivel.sh` has no error of its own. The limit says what gets run, not whether it's well made.

## 4. Close the password

At the start, the server accepts three methods: `publickey,password,keyboard-interactive`.

**Point 5.** After changing only `sshd_config`, `sshd -T` still says `passwordauthentication yes`. The file's first line includes the ones in `sshd_config.d`, and there `10-instalacion.conf` says `yes`. It's read first, so it wins. Several fixes are valid: setting it to `no`, deleting that line or deleting that file.

**Point 6.** It no longer asks for a password, and in brackets `publickey,keyboard-interactive` is left. The missing line is `KbdInteractiveAuthentication no`. At the end, the message is:

```text
Permission denied (publickey).
```

`AuthenticationMethods publickey` is also valid: it requires that method and offers no other.

**Point 7.** The old session answering demonstrates that reloading didn't cut it, and that you still have somewhere to fix things from. It doesn't demonstrate that anyone can get in now: that's what the new connection is for.

**What this doesn't demonstrate:** that anyone got in with a password before. This server can't check any, and what you saw is that it stopped offering it. Reading 3 has the same test with a real password.

## 5. A lost tablet

The comment isn't enough: both say `tablet-mantenimiento`. The fingerprint in `perdida.txt` matches only one.

When the line is deleted, the lost one doesn't get in again and the other does. **The open session keeps answering.** It's only cut with `kill`. In Debian 13, the process is called `sshd-session` and ends in the name of the terminal, such as `pts/1`; in earlier versions it starts with `sshd`.

The log shows that that fingerprint got in, from which address, and that it was rejected afterwards. This practice's file doesn't record the time; a real server's log does. It doesn't show which commands it ran inside.

| Who | With what | To do what | Proof |
| --- | --- | --- | --- |
| Renata | Her P-384 key, with a passphrase | Everything the account can do | Gets in on a new connection |
| The sign | Its key, without a passphrase, until the date you set | See the level | Row D in part 3 |
| The tablet in use | Its key, without a passphrase | Everything the account can do | `echo adentro` answers |
| The lost tablet | Key withdrawn | Nothing | `Permission denied`, and its session closed |
| Anyone | Password | Nothing | `Permission denied (publickey)`, without being asked for it |

The third row shows something to improve: the tablet can do much more than it needs, and if it's lost the problem comes back. The same thing you did with the sign works for it.

**The checker** says `Todo coincide: 8 puntos`. If any is left:

- **“solo se entra con clave”** (only keys get in): the message says which method is left over. Look at both files and whether you reloaded.
- **“la clave de renata”** (Renata's key): the message says whether the passphrase, the type or the line is missing.
- **“el cartel no tiene terminal ni reenvíos”** (the sign has no terminal or forwarding): `restrict` is missing, or there's another line for the sign without limits further up.
- **“el cartel vence…”** (the sign expires…): the date has to fall within the next 31 days.
- **“no queda una vuelta atrás pendiente”** (no way back is pending): cancel it, or in a while the earlier configuration comes back.

## 6. The planetarium

**Verdict:**

1. **Wrong.** One of the two options was off and the other wasn't (A), and at 03:12 someone got in through it (B).
2. **Wrong.** Line 2 has `restrict` and doesn't have `command`. Without a terminal a single command can be run, for example one that deletes a file.
3. **Correct.** It expired on 1 December, and on the 10th it was rejected (line 4 and C).
4. **Wrong.** The line was deleted at 11:40 (E), and a new entry doesn't get through. What's there at 12:05 is the 11:20 session, which started before (D, F).
5. **Unsupported.** Someone got in who answered what the server asked. Here that's the `cupula` password. There's a single account for everyone, so the log doesn't say who it was. The address is from outside the planetarium, and Orlando could have been at home.

**The lines:**

```text
1  ecdsa-sha2-nistp384 AAAA…k1 orlando
2  restrict,command="/srv/proxima-funcion" ecdsa-sha2-nistp384 AAAA…k5 boleteria
3  restrict,command="/srv/proxima-funcion" ecdsa-sha2-nistp384 AAAA…k3 pantalla-entrada
```

Line 2 comes back only if the box office needs it, with limits. I put in a new key, `k5`, because it isn't known why Orlando withdrew the other one. Line 3 was missing `restrict`. Line 4 is deleted: the work is finished, and an expired line nobody uses is confusing. Adding `expiry-time` to the others is reasonable if someone takes care of renewing it.

**Closing the password:** check that Orlando gets in with the key on a new connection; leave it open; prepare the way back; put `KbdInteractiveAuthentication no` in the file that wins; look at `sshd -T`; reload. **The two tests:** with the key you get in, and a client that only offers a password, by both methods, isn't asked for it. Only then, cancel the way back. The `cupula` password also has to be changed, because perhaps someone else has it.

**The 12:05 session:** close it, after writing down where it came from and what time it started. The address belonging to the planetarium doesn't say who was sitting there.

**The table:** Orlando, with a key, to everything; the box office and the screen, each with its own, to see the next show; the company and the password, nothing.

**What can't be known:** who got in on the 9th and what they did, what happened in the 11:20 session, why Orlando withdrew the key `k2` and whether anyone changed a file in those days. That's why it's worth checking whether `authorized_keys` has a key nobody recognises.

The most tempting mistake is 1: `passwordauthentication no` seems to say just that. The record that avoids it is on the same line, one option further along.
