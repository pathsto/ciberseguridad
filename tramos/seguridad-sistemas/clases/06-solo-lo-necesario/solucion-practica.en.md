---
original: 87ecd3689020
---
# Reference solution: the watering schedule service, line by line

Compare criteria, not words. The output is from a run on Debian 13; on your machine the process numbers, the dates and the system's services may differ.

## 1. Read and get ready

- **`DynamicUser=`** brings `ProtectSystem=strict`, `ProtectHome=read-only`, `PrivateTmp=`, `NoNewPrivileges=`, `RestrictSUIDSGID=` and `RemoveIPC=`. Not all of them can be turned off.
- **`ProtectSystem=strict`** leaves out `/dev`, `/proc` and `/sys`. Exceptions for other folders are made with `ReadWritePaths=`, and those in `StateDirectory=`, `LogsDirectory=` and similar are already excepted.
- **The hyphen** makes the path be ignored if it doesn't exist.
- **They're combined** with a ceiling without `CAP_SYS_ADMIN` or with a filter that prevents mounting, because a process with that power can undo them from the inside.

## 2. Is it needed?

- The unit file says what it is, and the log shows no requests. Nothing asks for it, apart from the machine starting up. `servicios.csv` decides: the printer was returned and nobody answers for it. The other three facts don't contradict that, and on their own they weren't enough.

| After | `is-active` | `is-enabled` |
| --- | --- | --- |
| `stop` | `inactive`: no | `enabled`: yes |
| `start` and `disable` | `active`: yes | `disabled`: no |
| `disable --now` | `inactive`: no | `disabled`: no |

- 8631 is no longer listed. It's undone with `sudo systemctl enable --now etiquetas`.
- **What it doesn't show:** that nobody will ask for it, or that another unit can't start it.

## 3. What `turnos` can do today

- **It needs** to read `/srv/vivero-quintral/planillas`, write in `/var/lib/turnos` and open port 80 on `127.0.0.1`.
- **It can do all six** of the things it doesn't need. `turnos.py` does none of them: the probe shows how far another program run with the same unit file would get. It's what a flaw that let someone control it would reach.

## 4 and 5. One change at a time

| Step | Line | Does it answer? | What changed in the probe |
| --- | --- | --- | --- |
| 1 | `User=turnos` | It isn't running | The account; no capability in use; `leer-shadow` and `escribir-etc` go to `no`. So do `escribir-estado` and `puerto-bajo`, which it does need |
| 2 | `AmbientCapabilities=` | With a 500 | `puerto-bajo` goes back to `sí`, with a single capability in use |
| 3 | `StateDirectory=turnos` | Yes | `escribir-estado` goes back to `sí` |
| 4 | `CapabilityBoundingSet=` | Yes | The ceiling drops to one |
| 5 | `NoNewPrivileges=yes` | Yes | `subir-a-root` goes to `no` |
| 6 | `ProtectSystem=strict` | Yes | `escribir-comun` goes to `no`; `escribir-etc` changes its reason |
| 7 | `PrivateTmp=yes` | Yes | `ver-tmp-ajeno` goes to `no` |
| 8 | `InaccessiblePaths=` | Yes | `leer-pagos` goes to `no` |
| 9 | `ProtectHome=yes` | Yes | `ver-home` goes to `no` |

- **Steps 1 and 2.** `restart` didn't tell you. The log says it couldn't open port 80. The other reason, the folder, only appears in step 2: before that the program didn't get that far. A 500 is an answer: the service is running and can't do its job.
- **Step 3.** `consultas.txt`, which belonged to root, went over to `turnos`: systemd handed over the folder with what was inside.
- **Step 4.** The ceiling alone doesn't stop `subir-a-root`: a program with setuid still changes the account to root, though with a single capability. And being root is enough for the files that belong to root. That's why step 5 is needed.
- **Step 6.** `leer-pagos` and `leer-passwd` are still `sí`: read-only doesn't stop reading. `escribir-etc` already gave `no` because of the permissions, and now the read-only part stops it first.
- **What it still reads.** `/etc/passwd`, and any file in `/etc` with an `r` in the last group of permissions: for example `/etc/hostname` and `/etc/debian_version`. It can also write in `/dev/shm`, which the read-only part leaves out.
- **The hyphen trap.** Without a hyphen, the service doesn't start: `status=226/NAMESPACE`. With one, it starts, answers, and `pagos` is still in view.
- **`pagos`.** Correcting the permissions closes it to every account that doesn't use it. Your line closes it to one service, even if someone opens it up again tomorrow. Neither replaces the other.

## 6. What's missing

- **A reasonable one:** `ProtectHome=yes`. Another is valid if `turnos` can work with it and you said how you'd test it. `PrivateNetwork=yes`, for example, isn't: it would leave it with nobody to send it requests.
- **The same score:** one of the two unit files writes in `comun` and the other doesn't. The score didn't see the difference. It didn't move in step 8 either: 6.2 before and after hiding `pagos`. It's good for finding what's missing and not for calling it finished.
- **The final unit file:**

```ini
[Unit]
Description=Turnos de riego de Vivero Quintral

[Service]
User=turnos
AmbientCapabilities=CAP_NET_BIND_SERVICE
StateDirectory=turnos
CapabilityBoundingSet=CAP_NET_BIND_SERVICE
NoNewPrivileges=yes
ProtectSystem=strict
PrivateTmp=yes
InaccessiblePaths=/srv/vivero-quintral/pagos
ProtectHome=yes
ExecStart=/usr/bin/python3 /opt/vivero-quintral/turnos.py

[Install]
WantedBy=multi-user.target
```

Another unit file is valid if it passes the same tests. With `DynamicUser=yes`, for example, several of these lines are already set.

## 7. The tide station

1. **Three things stop working.** Reading the readings, because of `ProtectHome=yes`: they're in `/home`. Reading the wind, because of `PrivateTmp=yes`: the other program leaves it in everyone's `/tmp`. Writing the reports, because of `ProtectSystem=strict`: nobody made an exception for `/srv/mareas/informes`.
2. **A permission that isn't needed:** `AmbientCapabilities=`, because 8080 isn't below 1024. The ceiling can be left empty. **A line that doesn't protect:** `InaccessiblePaths=-/srv/mareas/contrato`. The folder is called `contratos`, and the hyphen hid the mistake.
3. A possible unit file:

```ini
[Service]
User=mareas
CapabilityBoundingSet=
NoNewPrivileges=yes
ProtectSystem=strict
ReadWritePaths=/srv/mareas/informes
ProtectHome=tmpfs
BindReadOnlyPaths=/home/estacion/lecturas
InaccessiblePaths=/srv/mareas/contratos
ExecStart=/usr/bin/python3 /opt/mareas.py
```

   `ProtectHome=tmpfs` covers `/home` with an empty folder, and `BindReadOnlyPaths=` lets a single one be seen inside. `ProtectHome=read-only` is also valid, and leaves in view whatever else in `/home` can be read, or moving the readings to `/srv`. For the wind, this unit file takes out `PrivateTmp=` and leaves everyone's `/tmp` open. It's better for the other program to hand it over in a folder just for that: then `PrivateTmp=yes` can come back.
4. On one side: it answers on 8080, uses today's readings and wind, and the report appears. On the other, with a probe: it doesn't read `contratos`, doesn't write in the readings or in `/etc`, and doesn't get to root.
5. Each service needs something different. What was extra for `turnos`, `mareas` uses, and it broke. What `turnos` needed is extra for `mareas`, and nobody notices because it breaks nothing. The unit file comes from the list of what it needs, not from another unit file.

The copied unit file and the corrected one were tested on Debian 13 with a program that tries the five things: the copied one could open the port and read `contratos`, and failed at the other three; the corrected one could do the four it needs and didn't read `contratos`.
