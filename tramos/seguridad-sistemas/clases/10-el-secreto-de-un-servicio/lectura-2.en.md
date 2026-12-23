---
original: 9dd74ce57b82
---
# Delivering it only to whoever uses it

## A file, and someone to hand it over

The key is going to live in a file that **only root** reads: `/etc/turnos/clave-humedad`, in a folder that also belongs only to root. That shuts out the other accounts, and it also leaves out `turnos`, which isn't root.

Someone has to hand it over. systemd runs as root and is the one that starts the service, so it can read the file and leave it a copy. You ask for it with one line:

```ini
LoadCredential=clave-humedad:/etc/turnos/clave-humedad
```

To the left of the colon goes a **name**, which you choose. To the right, the file's **path**. systemd calls what it delivers this way a **credential**. When the service starts, it:

1. reads the file, as root;
2. copies the contents to a folder for that service, `/run/credentials/turnos.service/`, which is kept in memory and not on disk;
3. lets only the service's account and root in;
4. gives the program the folder's **path**, in the variable `CREDENTIALS_DIRECTORY`;
5. deletes the copy when the service stops.

What travels in the environment is a path, not the key. Whoever sees it knows where it is and can't get in.

## The program has to look for it there

`LoadCredential=` doesn't change the program. `turnos.py` already knows how to do it: if it isn't given the key some other way, it opens `clave-humedad` in that folder. In Python it's three lines:

```python
carpeta = os.environ["CREDENTIALS_DIRECTORY"]
with open(os.path.join(carpeta, "clave-humedad"), encoding="utf-8") as f:
    clave = f.read().strip()
```

`strip()` removes the line ending the editor leaves. Without it, the key would have one extra character and would be rejected.

Many programs don't know about systemd and accept the path of a file. For those, you write `%d` in the unit file, which systemd replaces with the folder: `Environment=ARCHIVO_CLAVE=%d/clave-humedad`.

## The ones that look alike

| Line | Where the key ends up | Is it any good for a secret? |
| --- | --- | --- |
| `LoadCredential=` | In a separate file, which root reads | Yes |
| `LoadCredentialEncrypted=` | In a separate file, encrypted | Yes. On disk it stays encrypted |
| `SetCredential=` | Written in the unit file | **No**: it's for data that isn't secret |
| `EnvironmentFile=` | In a separate file, and then in the environment | Halfway: `systemctl show` doesn't show it, and the programs the service starts inherit it |

`SetCredential=` is the most misleading: it's called a credential, the program receives it all the same, and anyone reads it. Closing off the unit file doesn't save it either, because systemd gives that value to whoever asks.

## What this doesn't cover

- **root still sees it**, and so does whoever can use `sudo` without limits. That's true of any delivery on the same machine.
- **The service itself has it.** If a flaw in `turnos` lets someone else control it, that person has the key. That's why each service should have its own, and it should allow little.
- **What the program does with it.** If it writes it to the log, it gets out that way. In `turnos` that's what the `--detalle` (detail) option does.
- **An encrypted disk doesn't replace this.** Encrypting the whole disk protects that file while the machine is off; once it has started, the one that decides who reads it is the operating system.

## Fill in the rest

Fictional case. At a vivarium, the service `terrario` asks for the temperature with a key. Someone prepared this:

```ini
[Service]
User=terrario
SetCredential=clave-sensor:viv_3f…
ExecStart=/usr/bin/python3 /opt/terrario.py --registrar-todo
```

The key can be seen by ______. The line that has to change is ______, and it becomes: ______. The new file has to belong to ______ and have the permissions ______. Before calling it done, you'd have to look at what ______ does, because ______.

> **Source:** what each directive does, where the copy ends up and who reads it, from `LoadCredential=`, `SetCredential=` and `EnvironmentFile=` in [systemd.exec(5)](https://manpages.debian.org/trixie/systemd/systemd.exec.5.en.html) and from [System and Service Credentials](https://systemd.io/CREDENTIALS/), which also explains `%d`. Both are link only. That an encrypted disk protects while the machine is off and not once it has started, from §3.2 of [SP 800-111](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-111.pdf), by Karen Scarfone, Murugiah Souppaya and Matt Sexton (NIST), [public domain in the United States](https://www.nist.gov/open/license#techpubs); changes: translation and summary. It's from 2007: it holds for the idea. The case is our own.
