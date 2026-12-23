---
original: 3ca8a57fbfc1
---
# Writing and testing a Suricata rule

Fictional case. An accordion factory wants to know whether someone requests an internal page that nobody should use any more. With eight saved captures you practise writing the rule, predicting where it raises an alert and testing also what must not raise one. Everything reads files: no step captures traffic or watches a network.

You need Linux or macOS, Bash and Python 3.9 or later. On Windows, WSL or a virtual machine with Linux will do. To test your own rule you also need Suricata, on a virtual machine with Debian 13. Without Suricata you use the saved alerts of three rules. No accounts are needed.

## The files

| File | What it is |
| --- | --- |
| `leer.py` | `captura` (capture) shows what was said in a connection. `avisos` (alerts) builds a table with the alerts in each `eve.json`. |
| `datos/captura-1.pcap` to `captura-8.pcap` | The captures for the practice. |
| `reglas/A.rules`, `B.rules` and `C.rules` | Three candidates. Open them in part 4. |
| `reglas/ronda.rules` | The rule for part 6. |
| `datos/eve/` | What Suricata wrote with each candidate and each capture: its `eve.json` files, saved as `eve.jsonl` because they have one JSON object per line. |
| `preparar.sh` | Creates `trabajo/`, with `mia.rules`, `respuestas.txt` and six new captures. |
| `correr.sh` | Runs a rule over the captures with Suricata. |
| `check.sh` | Reviews what you wrote and says which capture to look at. |

`capturas.py` and `revisar.py` build the captures: open them after part 6. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 leer.py captura datos/captura-1.pcap
nano trabajo/mia.rules
nano trabajo/respuestas.txt
bash check.sh regla
bash check.sh candidatas
python3 leer.py avisos datos/eve/A
bash check.sh nuevas
bash check.sh ronda
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 3` always sets up round 3. To start another one, rename `trabajo/`. `bash check.sh`, with nothing else, reviews the four parts.

In `respuestas.txt` you put the name of the line and the captures that raise an alert: `A 1 4`, `ronda b e`, or `A none`. The lines are `mia` (your rule), `A`, `B` and `C` (the candidates), `nuevas` (captures 7 and 8) and `ronda` (the round).

`check.sh` says “todo coincide” when everything matches and “todavía no coincide” when something is still wrong. “Falta” means it’s missing, and “revisá la captura 5”, review capture 5. “Avisó y no tenía que avisar” means there was an alert and there shouldn’t have been; “no avisó y tenía que avisar”, the opposite. “Sin probar” means the rule wasn’t tested, because Suricata isn’t there.

## Suricata, without watching the network

On Debian, installing it leaves a service running that watches the network. Turn it off before going on:

```sh
sudo apt update
sudo apt install suricata
sudo systemctl disable --now suricata
```

Here it’s always used with `-r`, which reads a file, and as a regular user. `correr.sh` does this with each capture, after reviewing the rule with `-T`. `CAPTURA` is the capture, `REGLA` the rule and `CARPETA` the folder:

```sh
suricata -r CAPTURA -S REGLA -l CARPETA
```

When you finish you can remove it with `sudo apt remove suricata`.

## If something fails

- **“No such file or directory”** or **«No puedo abrir»** (I can’t open): you aren’t in the lab folder. `pwd` shows which one you’re in.
- **«Suricata no está en esta máquina»** (Suricata isn’t on this machine) or **«sin probar»** (not tested): follow the route without Suricata.
- **`no terminating ";" found`**: a semicolon is missing, almost always the last one, before the parenthesis.
- **`Signature missing required value "sid"`**: the `sid` is missing.
- **`is not a valid direction modifier`**: before the arrow there’s an address **and** a port.
- **`startswith needs a preceding content option`**: `startswith` goes right after its `content`.
- **`mixes keywords with conflicting directions`**: you asked to look at the request and at the same time at what goes to the client.
- **`Unable to create unix command socket`**: it’s normal as a regular user, and it does no harm.
- **«Suricata no pudo leer»** (Suricata couldn’t read) with none of those reasons: read the line that starts with `E:` and compare your rule with the ones in the reading.
- **The rule can be read and never raises an alert**: check that `http.uri` is before the `content` and that the path starts with `/`.
- **«Ya hay una ronda»** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice in a temporary folder, in less than a minute and without Suricata: it rebuilds the captures and compares them, reviews the saved alerts, tests good and bad answers and solves 41 rounds. For `check.sh regla` it uses a fake Suricata that returns the saved alerts. It also checks that the output published in the class is what comes out.

`datos/eve/` was written by Suricata 7.0.10 (`1:7.0.10-1+deb13u4`) on 23 December 2026, in a `debian:trixie` container (`sha256:db311a288aef4e4e0a3c2c1de9a948150774c7a16ac449fc117c899faff8902c`), as a regular user and with Debian’s configuration. Only the `stats` events, which count the internal work, were removed. `probar.sh` doesn’t run it again. If you change a capture or a candidate, you have to generate them again with `correr.sh`.

`datos/cifrado.json` holds the bytes of a TLS 1.3 connection between two test programs, with a certificate that was discarded. `leer.py` reads only captures like these: classic pcap, Ethernet, IPv4 and TCP. It isn’t a tool for other networks.
