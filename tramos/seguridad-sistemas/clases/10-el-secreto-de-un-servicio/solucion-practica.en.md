---
original: da0a9e93f25b
---
# Solution: the turnos key, from one place to another

It's a reference solution. Yours may have other words and another order.

## 1. The two readings

- The environment is inherited by the processes the program starts. It also has a size limit and trouble with binary data. Two are enough.
- The service receives the credential when it starts, and it doesn't change while it runs.
- `SetCredential=` writes the value in the unit file: it's for data that isn't secret, such as a certificate or a public key. For a private key, no.
- OWASP's five stages: **creation**, whoever issues it (`emisor.py`); **distribution**, a person saves the file and systemd delivers it; **rotation**, a person or a script; **revocation**, whoever issues it; **expiration**, whoever accepts the key. At the nursery the last one is missing: `k1` and `k2` never expire.

## 2. Where it can be seen

`turnos.py` takes the key from `--clave`; if not, from `TURNOS_CLAVE`; and if not, from the credential. `--detalle` writes each request to the log, with the key.

With the key in the arguments:

| Place | Does `visita` see it? | Does `soporte` see it? | Why |
| --- | --- | --- | --- |
| The process's arguments | yes | yes | `ps` shows them to any account |
| The process's environment | no | no | It wasn't here, and they can't read it either |
| The unit file | yes | yes | Anyone reads it |
| What systemd answers | yes | yes | `ExecStart` is part of the configuration |
| The `turnos` log | no | yes | `soporte` is in `systemd-journal` |
| The Git history | yes | yes | Anyone reads the repository |

In Git, the key is in the first commit. In the second it was taken out, and `log -p -S viv_` shows both: the one that added it and the one that removed it. Today's file is clean.

**To the environment.** Two lines change: `argumentos` goes to `no` in all four columns, and `entorno` shows `k1` to `turnos` and to root. For `visita` it didn't get better: it still finds it in the unit file and in what systemd answers. One door out of three was closed.

**With `chmod 600`** `unidad` changes, and is left for root only. `systemd` doesn't change: it already read the file and tells anyone.

## 3. The delivery

The permissions go first because, if the file were created open, there would be a moment when anyone could read it. And with `echo`, the key would stay in your account's command history.

```ini
[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
StateDirectory=turnos
LoadCredential=clave-humedad:/etc/turnos/clave-humedad
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py
```

`--detalle` is removed: with that option, the next key also ends up in the log. `check.sh` accepts other ways of delivering it, such as `LoadCredentialEncrypted=`.

The new table: in arguments, environment, unit file and systemd, `no` for everyone. The file is read by root. The copy, by `turnos` and root. `visita` can't open either of the two. In the unit file it reads the name and the path, and with that it opens nothing.

`k1` is still in the log, for `soporte`, and in the Git history, for anyone. No change in the unit file can take it out of there: they're old copies. The other copy is `trabajo/turnos.service`, and perhaps whatever your editor saves.

## 4. The rotation

- With `k2` just issued, both give 200: both are valid.
- With the file changed and without restarting, `humedad` writes down `k1`. After restarting, `k2`.
- **The two tests:** the old one gives 401 and `turnos` answers 200.
- If `k1` is withdrawn before restarting, `turnos` answers 502 and doesn't show the moisture. Putting the new file in place doesn't fix it: it has to be restarted.

## 5. What each thing fixed

| Place | Before: who saw it and shouldn't have? | After |
| --- | --- | --- |
| Arguments | `k1`: `visita` and `soporte` | nobody |
| Environment | nobody | nobody |
| Unit file | `k1`: `visita` and `soporte` | nobody |
| systemd | `k1`: `visita` and `soporte` | nobody |
| Log | `k1`: `soporte` | `k1`, withdrawn |
| History | `k1`: `visita` and `soporte` | `k1`, withdrawn |
| File | didn't exist | nobody: root reads `k2` |
| Credential | didn't exist | nobody: `turnos` and root read `k2` |

**Why deleting it wasn't enough:** there were still copies that nobody controls, and there's no way to know who read them. When it was withdrawn, they all stopped working at once, including the ones that weren't found.

With `--detalle` in place, `k2` would have ended up in the log on the first request and it would have to be rotated again.

`bash check.sh archivo` reads the unit file. It can't check the permissions on the key's file, whether the service works, or whether the old one is rejected.

## 6. The buoy

1. **Who may have it:** root, `tablero` and `alarma`; `emitir-radio`, which inherits it from the environment; the three people on the email and whoever sent it; whoever can read those mailboxes or their backups. If `alarma` writes down its environment, also whoever reads the log.
2. The log writes down the key's name, and both services use `k7`. Someone else's request would look the same as one from `tablero` or `alarma`. It doesn't prove that nobody used it.
3. **Overlap, and briefly.** With `k7` you can only read the wind: misuse does little harm. An outage of `alarma` today, with sailboats on the water, can hurt someone. Order:
   - issue `k8` for `tablero` and `k9` for `alarma`, saved in different files, owned by root;
   - move `tablero`, which matters less, restart it and see `k8` in the buoy's log;
   - move `alarma`: change its file, restart it, see `k9` and test that it gives the warning over the radio;
   - when neither of the two uses `k7`, withdraw it. Today, not on Monday.
4. **Tests:** a request with `k7` is rejected; `tablero` shows the wind with `k8`; `alarma` receives it with `k9` and the warning goes out. There are three, because there are two services.
5. **Calmly:** move `alarma` to `LoadCredential=`, so `emitir-radio` stops receiving the key; delete the email from the mailboxes; agree that a key isn't sent by email. One key per service is already done.
6. If `k7` made it possible to change what the buoy says, or if nobody were on the water, it would be best to withdraw it now.

Starting with a single new key for both is fine too, if they're separated later: it's shorter today. What isn't fine is withdrawing `k7` while `alarma` is still using it, or leaving it valid “just in case.” Waiting until the sailboats are back to restart `alarma` is fine too, if a time is set for today. If you do it earlier, have someone watch the wind with the radio at hand while it restarts. If the log still shows `k7` after both have been moved, someone else is using it: withdraw it now.

## The cases in the readings

**The vivarium.** The key can be seen in the unit file and in what systemd answers. The line that changes is `SetCredential=`, and it becomes `LoadCredential=clave-sensor:/etc/terrario/clave-sensor`. The file belongs to root, with the permissions `-rw-------`. You have to look at what `--registrar-todo` does, because it may write the key down. Since the key was already in view, it also has to be rotated.

**The box office.** Don't wait until Monday: that key can charge people, and the repository is public. The plan also forgets the second service. Today: issue another one, move the page and the summary, check both and withdraw the old one. If there are odd charges or the change takes too long, withdraw it now and sell some other way. Tests: the old one is rejected, the page charges and the summary goes out. The charges already made are reviewed too. Another order is fine if you explain which harm it avoids.
