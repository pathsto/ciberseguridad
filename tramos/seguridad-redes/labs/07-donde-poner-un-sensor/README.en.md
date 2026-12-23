---
original: 68e06a0014f8
---
# Four places to watch the same network

Fictional case. A salt works tries out four sensors: one on a computer and three on its router. With the saved captures you practise deciding what each place answers, correcting a clock, finding lost packets and writing what gets kept. The programs read files: none of them captures traffic or uses the network.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `sensor.py` | `mostrar` writes one line per packet. |
| `capturas/` | What each sensor saved: `equipo` (host), `antes` (before), `despues` (after) and `tunel` (tunnel). |
| `contadores/` | What each sensor reported when it finished. |
| `preparar.sh` | Creates `trabajo/`, with what you’ll fill in and a round of events. |
| `check.sh` | Reviews what you wrote and says what to look at. |

`revisar.py`, `capturas.py` and `probar.sh` hold the answers: don’t open them before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 sensor.py mostrar capturas/antes.pcap
cat contadores/antes.txt
nano trabajo/respuestas.txt
bash check.sh lugares
bash check.sh reloj
cat trabajo/eventos.txt
bash check.sh eventos
nano trabajo/guardar.txt
bash check.sh guardar
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 7` always builds round 7. To start another one, rename `trabajo/`. `bash check.sh`, with nothing else, reviews the four parts.

In `respuestas.txt`, the order of the places and of the numbers doesn’t matter, and neither do accents. You can write the places in English: `host`, `before`, `after`, `tunnel` and `nobody`. In `guardar.txt` goes one line per record, in this form, which is from another network:

```text
guarda pasillo flujos 15 para 8,9 lee recepcion
```

It also accepts `keep pasillo flows 15 for 8,9 read by reception`. The records are `flows`, `headers` and `content`.

## If something fails

The programs’ messages are in Spanish. This is what they mean:

- **“No such file or directory”** or **«No puedo abrir»** (I can’t open): you’re not in the lab’s folder. `pwd` shows which one you’re in.
- **“python3: command not found”**: install Python from your system’s packages or from [python.org](https://www.python.org/downloads/). If you can’t, do the practice with the saved outputs.
- **«sobra algún lugar»** (one place too many): not all the packets needed pass through there, or the data the question asks for can’t be read. **«falta algún lugar»** is one place missing.
- **«el signo no»** (not the sign): apply your correction to a packet from `equipo`. It has to give the time in `antes`.
- **«no pasa por "antes"»** (it doesn’t pass through `antes`): look at the network diagram to see which way that packet goes.
- **«no lo entiendo»** (I don’t understand it): compare the line with the example, word by word.
- **«todavía no coincide»** is “it doesn’t match yet”; **«todo coincide»**, “everything matches”; **«cumple las reglas del caso»**, “it meets the rules of the case”.
- **«Ya hay una ronda»** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, in a few seconds. It rebuilds the captures and compares them, answers the six questions using only the packets from each place, looks for the lost ones, tries good and bad answers for each part and solves 61 rounds of events. If `tcpdump` is there, it checks that it reads the four captures. It also checks that the outputs published in the class are the ones that come out.

`capturas.py` builds the packets. The internet addresses are from the blocks reserved for documentation. There are three simplifications: what goes inside the tunnel is random filler and not really encrypted, WireGuard’s control messages aren’t there, and ARP, DNS and NTP were left out. The counters have `tcpdump`’s format and are also made up.

`sensor.py` reads only captures like these: classic pcap, IPv4 with TCP or UDP and no fragments. It isn’t a tool for other networks.
