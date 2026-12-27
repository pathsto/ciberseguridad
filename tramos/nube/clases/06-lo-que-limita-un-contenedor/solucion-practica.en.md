---
original: cc8be8d3cb36
---
# Solution: eight configurations, a site and an agent

Your words and your order may be different. What gets compared is which limit was lost, what comes within reach and which piece of data shows it. The Python output is from a real run, with Python 3.14.4 on Linux, on 27 December 2026.

## 1. What already came

```text
boletin            root
conversor          sin hallazgos
etiquetas          root
indice             sin hallazgos
medidor            sin hallazgos
panel              socket
reloj              root
respaldo           root
```

It doesn't mean they are fine: the program looks at two things and still lacks six.

## 2. The readings

1. Removing all the capabilities, except those the program explicitly needs.
2. With giving them unrestricted root access to the machine.
3. A folder of the machine mounted with write access, an exposed credential and the network access that was allowed.
4. Widening the list of allowed system calls, running in privileged mode and mounting sensitive folders of the machine.

## 3. The table

| Configuration | Limit and field | What comes within reach | What is changed |
| --- | --- | --- | --- |
| `boletin` | The account: `User` is missing | It is account 0 for the machine too. In the mounted folder it writes as root, and if a flaw lets it out, it comes out as root | `--user` with another account, one that can write in `/srv/radio/boletines` |
| `panel` | The socket: `Binds` | The whole machine, through Docker | Remove the mount. A program on the machine writes the list to a file, and that is mounted with `:ro` |
| `respaldo` | The account: `User` is `0:0`. A system folder: `Binds` | Reading and changing the machine's configuration and accounts | `:ro` on `/etc`, or better only the folder that is to be copied, and another account. Having a program on the machine make the copy, without a container, also works. If files that only root can read have to be copied, staying as root with `:ro` also works, with the reason written down |
| `medidor` | The network: `NetworkMode` is `host` | What listens on the machine, including what is only open from it | Remove `host`. It reads and writes in a folder: `none` is enough |
| `etiquetas` | The account: `User` is `root`. The mode: `Privileged` | All the devices, all the capabilities and unfiltered calls: almost the same as a program on the machine | Remove `--privileged`, give only the printer with `--device`, and another account that can use it |
| `reloj` | The account: `User` is `0`. A capability: `CapAdd` | Changing the time of the whole machine | Remove `SYS_TIME`: reading the time doesn't ask for it. Another account |
| `conversor` | The filter: `SecurityOpt` | More calls to the kernel everybody shares. It doesn't open files on its own | Remove `seccomp=unconfined`. If something stops working, find out which call is missing |
| `indice` | The memory: `Memory` is missing | The machine's memory: it can stop the other programs. It doesn't show data | `--memory`, with some margin over what it uses |

For `etiquetas`, if you also wrote down the filter and the capabilities, that is fine too: privileged mode includes them. A socket is also something of the system: if you wrote it that way for `panel`, it counts.

**The two that lack a field** are `boletin` and `indice`.

**The socket.** `:ro` prevents changing the socket's file. A request doesn't change it: it connects and goes through it. Docker carries out the order, outside the container and with its own permissions. The account of `panel` is in group 988, so it can connect.

**The order.** First, `panel`, `respaldo` or `etiquetas`. All three leave the machine within reach without any other flaw being needed, and any of the three can be defended. Last, `indice` or `conversor`: the first doesn't show data, and the second also needs a flaw in the kernel. If you put another order, check that your reason says what comes within reach and not just what the option is called.

## 4. The check

From `for montaje` on, `revisar.py` ends up like this:

```python
    for montaje in config["Binds"]:
        origen = origen_de(montaje)
        # Done: it also counts if the mount ends in :ro.
        if origen in SOCKETS:
            hallazgos.append("socket")
        elif es_del_sistema(origen):
            hallazgos.append("carpeta")

    if config["NetworkMode"] == "host":
        hallazgos.append("red")

    if config["Privileged"]:
        hallazgos.append("privilegiado")

    if config["CapAdd"]:
        hallazgos.append("capability")

    if "seccomp=unconfined" in config["SecurityOpt"]:
        hallazgos.append("filtro")

    if config["Memory"] == 0:
        hallazgos.append("memoria")

    return hallazgos
```

```text
boletin            root
conversor          filtro
etiquetas          root, privilegiado
indice             memoria
medidor            red
panel              socket
reloj              root, capability
respaldo           root, carpeta
```

If you used `if` instead of `elif`, `panel` gives `socket, carpeta`. That counts too: the socket is inside `/var/run`. What doesn't count is chaining the checks below with `elif`: the first one that matches skips the rest.

```text
camaras            no lo puedo evaluar: Devices
cartelera          sin hallazgos
```

`Devices` gives a device of the machine, and this check doesn't look at it. «Sin hallazgos» would be an answer about something that wasn't looked at.

**Something it points out that may be fine:** mounting `/etc/localtime:ro` so that the container uses the local time. Or the copy of `/etc/nginx`, if that is the task. The reason is written next to the finding, and the check isn't deleted.

## 5. Seeing it for real

The numbers are from `salidas-docker.txt`: Docker 28.0.4 on a GitHub machine, on 27 December 2026.

1. It can't change the permissions: “Read-only file system”. And it does create the container. They are the two halves of the same idea.
2. With its own network it doesn't see it, “Connection refused”: `127.0.0.1` is the container itself. With `host`, it does.
3. As root, yes, in its own network. With another account no, even though the capability appears in `CapAdd`. It is removed all the same: the configuration asks for a power the task doesn't use, and it is enough for someone to change the account for it to take effect.
4. The privileged one: 194, against 15.

In section 1, the container with just enough shows `CapEff` in zeros, `NoNewPrivs` at 1 and `Seccomp` at 2. The privileged one, `Seccomp` at 0.

**What it doesn't show.** For example, the socket one shows that an order was accepted, and not that a real program gave it. The memory one shows the cap, and not what happens on reaching it. And all of it holds for that version of Docker, with its factory configuration.

## 6. The site

```text
catalogo-anterior  root, red, capability, memoria
```

**What it doesn't point out:** it mounts the whole of `/srv/calafate`. It isn't a system folder, so the check says nothing. Inside is `prestamos`, and S2 says the site doesn't use it. It is the most serious finding of all, and it can only be seen with the task sheet.

One possible configuration:

```json
{
  "Name": "catalogo-web",
  "User": "10001:10001",
  "Binds": [
    "/srv/calafate/publicado:/datos:ro"
  ],
  "NetworkMode": "red-sitio",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": [
    "ALL"
  ],
  "SecurityOpt": [
    "no-new-privileges"
  ],
  "ReadonlyRootfs": true,
  "Tmpfs": {
    "/tmp": "size=64m"
  },
  "Memory": 402653184,
  "PidsLimit": 60
}
```

| Field | Line |
| --- | --- |
| `User` | S1. `catalogo` works too |
| `Binds` | S2: only what is published, read-only |
| `NetworkMode` and `CapAdd` | S3: neither the machine's network nor the capability for port 80 is needed any more |
| `ReadonlyRootfs` and `Tmpfs` | S4 |
| `Memory` and `PidsLimit` | S5. 384 MB is twice what it used, and a little more. Another cap is fine if it is more than 180 MB and doesn't go over 1 GB |
| `CapDrop` and `SecurityOpt` | S6 |

```sh
docker run -d --name catalogo-web --user 10001:10001 -v /srv/calafate/publicado:/datos:ro --network red-sitio --cap-drop ALL --security-opt no-new-privileges --read-only --tmpfs /tmp:size=64m --memory 384m --pids-limit 60 calafate/catalogo:7
```

`-d` leaves it running by itself. The order of the options doesn't matter, and the image goes at the end.

**Two tests.** It has to work: asking for a book's page, over the site's network. It has to fail: from inside, creating a file in `/datos`, or opening `prestamos`. If you only test that the page opens, the previous configuration passes as well.

## 7. The agent

| | Ordinary container | Container with just enough | Small virtual machine |
| --- | --- | --- | --- |
| Whose kernel it is | The machine's | The machine's | Its own |
| If the code takes advantage of a flaw in the kernel | It can get out to the machine, where the loans are | The same, with fewer ways to get there | It takes over the kernel inside. To get out it needs another flaw, in the hypervisor |
| If `prestamos` is mounted in it | It reads them | It reads them, if its account can | It reads them |
| If it is given the model's key | It uses it and can copy it | The same | The same |

**The decision: a small virtual machine.** G1 says that nobody reads the program, and G2, that anyone can influence it: it is code that isn't trusted. G5 says what is next to it. The cost is two more seconds per sum, some seven minutes spread over the day (G6), and more memory. It is also what OWASP recommends for code that agents write and run.

**What it receives:** a copy of `libros.json`, read-only. **What it doesn't:** `prestamos`, the key or the network. The agent's program keeps the key and runs outside. It passes the code to the virtual machine and receives a text, which isn't trusted either: it is shown as data, and it is neither run nor obeyed.

**What would change your mind:** the agent no longer writing code and choosing among sums that are already written and tested. There a container with just enough will do.

**And if you chose the container with just enough?** The decision holds if you wrote what you accept: that a flaw in the kernel leaves the loans within reach of whoever sends the question. With three seconds per sum, the saving is small for that risk. The ordinary container doesn't hold: it is the same risk, with more ways to get there.

**Root inside?** It isn't needed and it isn't advisable. The virtual machine limits what happens if someone gets out. It doesn't replace the other limits: with another account, read-only and caps, code that fails does less damage inside too.

## 8. The school

**Tomorrow, B.** A looks safer, because it separates the kernel. But what decides is what each program receives. In A, a student's code can write in `notas` and change their own mark or someone else's, and it can send emails in the school's name. It doesn't have to break any separation: it was given to it.

In B, the program receives the test cases and returns text. **What remains at risk:** it shares the kernel with the machine where the marks are, so a flaw in the kernel would leave them within reach. And it can return a text that isn't a result: the teacher's program has to accept only the form it expects.

**The best of both:** A's virtual machine with what B receives. If you chose that for tomorrow, or A without the folder and without the key, that is fine too. What doesn't hold is A as it is written, on the grounds that “a virtual machine is safer”.

**What neither changes:** the program can get the test cases right and be badly made.
