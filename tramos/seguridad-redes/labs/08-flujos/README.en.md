---
original: d908f1ecbf57
---
# Summarizing a capture into flows

Fictional case. A butterfly house has a sensor on the router that joins its work computers with its servers. With a saved capture of thirty packets and two series of flows, you practise summarizing, comparing with another tool and saying what the lines don’t show. The programs read files: none of them captures traffic or uses the network.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `flujos.py` | `mostrar` (show) writes one line per packet, `agrupar` (group) builds the flows and `contar` (count) says how many distinct values there are. |
| `datos/captura.pcap` | The thirty packets for the practice. |
| `datos/ejemplo.pcap` | The seven packets from the first reading. |
| `datos/conn.log` | What Zeek wrote when it read `captura.pcap`. |
| `datos/serie-1.csv` and `datos/serie-2.csv` | Two series of short connections with no reply. |
| `preparar.sh` | Creates `trabajo/`, with the file for your flows and four series to decide. |
| `check.sh` | Reviews what you wrote and says which line to look at. |

`revisar.py` and `capturas.py` build the series: open them after part 5. `probar.sh` is for whoever maintains the class and solves the practice: don’t open it before you finish.

## Using it

From this folder:

```sh
bash preparar.sh
python3 flujos.py mostrar datos/captura.pcap
nano trabajo/respuestas.txt
nano trabajo/flujos.csv
bash check.sh flujos
python3 flujos.py contar datos/serie-1.csv
bash check.sh series
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `bash preparar.sh 3` always sets up round 3. To start another one, rename `trabajo/`. `bash check.sh`, with nothing else, reviews both parts.

In `flujos.csv`, the order of the lines doesn’t matter. The time goes in UTC, alone (`13:20:02.110`) or with the date (`2026-11-04T13:20:02.110Z`). You can separate with commas, semicolons or tabs.

`check.sh` says “todo coincide” when everything matches and “todavía no coincide” when something is still wrong. “Flujo 3: revisá bytes” means review the bytes of your third flow. “Serie A: revisá la forma” means review the shape of series A, and “revisá la vuelta”, whether anything comes back. “Falta” means it’s missing.

## If something fails

- **“No such file or directory”** or **“No puedo abrir”** (I can’t open): you aren’t in the lab folder. `pwd` shows which one you’re in.
- **“Falta el silencio en respuestas.txt”** (the silence is missing): the line has to read `silencio 90`, with your number.
- **“revisá bytes”**: check whether you added up the `datos` column instead of `IP`.
- **“revisá inicio, fin”** (review start, end): the times are those of the first and last packet in **that** direction, in UTC. If a spreadsheet changed the format, open the file with a text editor and correct it there.
- **“revisá fin, paquetes, bytes”** (review end, packets, bytes): the flow starts right and is cut in another place. Compare the gap with your silence.
- **“sobra, está repetido o alguna dirección o puerto no es de la captura”** (it’s extra, repeated, or some address or port isn’t in the capture): it may be a flow written twice, a number copied wrong or return traffic written down with the outbound direction.
- **“Ya hay una ronda”** (there’s already a round): `preparar.sh` doesn’t overwrite your work. Rename `trabajo/`.

## Maintenance

`bash probar.sh` does the practice from end to end in a temporary folder, in less than a minute: it rebuilds the data and compares it, tries eleven silences, matches `conn.log` against the flows, accepts several ways of writing the same thing, rejects seven mistakes and solves 41 rounds. It also checks that the output published in the class is the output you get.

`capturas.py` builds the packets and the series, with made-up addresses. `conn.log` was written by Zeek 9.0.2 on 23 December 2026, with the image `zeek/zeek:lts` (`sha256:3e411089767bdcb3c5e6c07c1326d8bbad95a7a5515c7fc345ca48373ca66366`), just once and in CI. `probar.sh` doesn’t run Zeek again. The command was:

```sh
zeek -r captura.pcap LogAscii::use_json=T LogAscii::json_timestamps=JSON::TS_ISO8601
```

`flujos.py` only reads captures like these: classic pcap, Ethernet, IPv4 with TCP or UDP and not fragmented. It isn’t a tool for other networks.
