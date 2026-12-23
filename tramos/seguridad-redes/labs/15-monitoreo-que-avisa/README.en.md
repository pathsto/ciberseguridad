---
original: f6913f172494
---
# A sensor that reports, and a network with three faults

The first half sets up a test network inside your virtual machine and follows a request from the filter to the notice. The second uses the files of an invented tin-toy workshop, with three faults to locate. Only the test network is captured, and it’s born and dies on your machine.

For the part that reads files you need Linux or macOS, Bash and Python 3.9 or later. On Windows, WSL or a virtual machine with Linux will do. For the test network you need a virtual machine with Debian 13 and `sudo`. Without it you use the saved captures. No accounts are needed.

## The files

| File | What it is |
| --- | --- |
| `preparar.sh` | Creates `trabajo/`, with `respuestas.txt`, `arreglo/` and six new cases. |
| `red.sh` | Sets up (`armar`), tests (`probar`) and deletes (`borrar`) the test network. It asks for `sudo`. |
| `leer.py` | `captura` shows one connection per line. `eve` shows Suricata’s alerts. |
| `avisar.py` | The notices script: passes the alerts to a list and says whether a test is missing. |
| `propia/` | Your test network’s filter, accesses, rules and configuration. `guardado/` has what one run left. |
| `hojalata/` | The invented network: its configuration and what was left at each step in round 7. |
| `check.sh` | Reviews your answers and your fix. |

`servidor.py` is the test network’s server. `capturas.py`, `ronda.py` and `revisar.py` build and review the cases: open them when you finish. `probar.sh` and `probar.py` are for whoever maintains the class and solve the practice.

## Using it

From this folder:

```sh
bash preparar.sh
python3 leer.py captura hojalata/captura
nano trabajo/respuestas.txt
bash check.sh pasos
bash check.sh arreglo
bash check.sh ronda
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 5` always sets up round 5. To start another one, rename `trabajo/`. `bash check.sh`, with nothing else, reviews the three parts: the steps (`pasos`), the fix (`arreglo`) and the round (`ronda`).

In `respuestas.txt`, after each letter you write one word: `filter`, `sensor`, `rule`, `log`, `notice` or `fine`. The Spanish words also work.

`check.sh arreglo` **calculates**: it understands the `nft` rules and the `tcpdump` options that appear in this class, and applies them to invented connections. It doesn’t load any filter or capture anything. If you use something it doesn’t know, it says so: that doesn’t mean it’s wrong.

## The programs’ words

| In Spanish | In English |
| --- | --- |
| `ALERTA`, `PRUEBA … bien`, `FALLA` | alert, test … fine, failure |
| `la prueba no está en la captura` | the test isn’t in the capture |
| `la prueba está en la captura, pero no hay alerta` | the test is in the capture, but there’s no alert |
| `conexiones: 3`, `sin respuesta` | connections: 3, no reply |
| `alertas: 3`, `ninguna alerta` | alerts: 3, no alerts |
| `falta`, `revisalo`, `no entiendo` | it’s missing, review it, I don’t understand |
| `bien`, `todavía no` | fine, not yet |
| `necesarias cortadas`, `de más` | needed ones cut, ones too many |
| `llega a los avisos`, `no llega a los avisos` | reaches the notices, doesn’t reach the notices |
| `El filtro corta algo que hace falta` | the filter cuts something that’s needed |
| `El filtro deja pasar algo que no está en permisos.txt` | the filter lets through something that isn’t in `permisos.txt` |
| `Si el sensor deja de ver agente, no se entera nadie` | if the sensor stops seeing `agente`, nobody finds out |
| `uno pisa al otro` | one overwrites the other |

In `casos.txt`, each case has these lines:

| In Spanish | In English |
| --- | --- |
| `se espera` | what is expected |
| `que conteste y que salga un aviso de …` | that it answers and a notice for … comes out |
| `que conteste y ningún aviso` | that it answers, with no notice |
| `que el filtro lo corte y ningún aviso` | that the filter cuts it, with no notice |
| `lo dejó pasar`, `lo descartó` | let it through, dropped it |
| `nada de ese origen a esa hora` | nothing from that source at that time |
| `perdidos por el kernel` | dropped by the kernel |
| `a mano: Suricata otra vez sobre esa captura` | by hand: Suricata again over that capture |
| `ninguna alerta de ese pedido` | no alert for that request |
| `último renglón`, `con la alerta de …`, `sin alertas de ese pedido` | last line, with the alert for …, with no alerts for that request |
| `tiene el renglón de …`, `nada sobre ese pedido` | has the line for …, nothing about that request |

## The test network

Only inside your virtual machine:

```sh
sudo bash red.sh armar
sudo bash red.sh probar
sudo bash red.sh ronda 3 taller0
sudo bash red.sh ronda 2 apagado
sudo bash red.sh borrar
```

Everything stays in the *namespaces* that start with `sr15-`. It doesn’t change the machine’s filter or interfaces, and if you restart it, the network disappears.

On Debian, installing Suricata leaves a service running that watches the network. It isn’t used here: `sudo systemctl disable --now suricata` turns it off. When you finish you can remove it with `sudo apt remove suricata`.

## If something fails

- **“No such file or directory”** or **“No encuentro…”** (I can’t find): check with `pwd` whether you’re in the lab’s folder.
- **“Hace falta sudo”** (`sudo` is needed): `red.sh` asks for it. Use it only on your virtual machine.
- **“No se pudo armar”** (it couldn’t be set up): `red.sh` has already deleted what was left half done. Read the message above it. If it says `nft: No such file or directory` or `failed to run command`, `nftables` or `iproute2` isn’t installed.
- **“La red no está armada”** (the network isn’t set up): you turned the machine off or ran `borrar`. Run `sudo bash red.sh armar` again.
- **`MAL` (wrong) in `red.sh probar`**: delete the network, set it up again and test again. If it continues, compare `propia/filtro.nft` with the original.
- **`tcpdump` says `Permission denied`**: the file has to end in `.pcap` and be in `trabajo/`, which `preparar.sh` creates.
- **`mkdir: … File exists`**: you’ve already run that step. Choose another folder: Suricata adds its lines below the old ones.
- **`Unable to create unix command socket`**: it’s normal as a regular user, and does no harm.
- **“Ninguna alerta” with a capture that has the requests**: check that you used `-k none`.
- **“Ya está trabajo/r3.pcap”** (it’s already there): `red.sh` doesn’t overwrite captures. Use another round number.
- **“Ya hay respuestas”** (there are answers already): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` tests everything in a temporary folder, without `sudo`, without a network and without Suricata. It builds the captures in `hojalata/` again, gives the checker good and bad fixes, solves 901 rounds and checks that the output published in the class is what comes out.

`propia/guardado/` and `hojalata/eve.jsonl` come from running the practice on 23 December 2026 in a `debian:trixie` container (`sha256:db311a288aef4e4e0a3c2c1de9a948150774c7a16ac449fc117c899faff8902c`), with Suricata `1:7.0.10-1+deb13u4`, tcpdump `4.99.5-2` and nftables `1.1.3-1`. `s1.jsonl`, `s3.jsonl` and `eve.jsonl` are the `eve.json` files without the `stats` events, which count internal work. `hojalata/avisos.txt` was written by `avisar.py`; the review time was changed to one on the invented day. `probar.sh` doesn’t run Suricata or `red.sh armar` again: if you change a capture, a rule or `red.sh`, they have to be repeated.

`leer.py` only reads captures like these: classic pcap, Ethernet, IPv4 and TCP. It isn’t a tool for other networks.
