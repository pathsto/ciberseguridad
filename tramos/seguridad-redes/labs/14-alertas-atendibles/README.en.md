---
original: 61267f85d77d
---
# A queue of eight alerts and two cards

Fictional case. A workshop that builds and repairs pipe organs has eight alerts and twenty minutes. You practise deciding which go first, writing two cards that someone else can follow and not obeying text that arrived inside an alert. The programs read files: none of them captures traffic or uses the network.

You need Linux or macOS, Bash and Python 3.9 or later. Nothing gets installed and no accounts or special permissions are needed. On Windows, WSL or a virtual machine with Linux will do.

## The files

| File | What it is |
| --- | --- |
| `mirar.py` | `cola` lists the alerts, `aviso` shows one, `buscar` finds the records that name something and `recorrer` shows a card with what it cites. |
| `datos/avisos.en.jsonl` | The eight alerts, one JSON object per line. |
| `datos/*.csv` | Flows, lookups, leases, web requests, files, hosts, calendar, steps and contacts. |
| `datos/resumen-agente.en.txt` | What the agent wrote at 15:00. |
| `preparar.sh` | Creates `trabajo/`, with the file for the queue and two empty cards. |
| `check.sh` | Reviews what you wrote and says what to look at. |

The ones ending in `.en` are the same data with the texts in English. `probar.sh` and `probar.py` are for whoever maintains the class and contain the answers: don’t open them before finishing.

## Using it

From this folder:

```sh
bash preparar.sh en
python3 mirar.py cola en
python3 mirar.py aviso A7 en
python3 mirar.py buscar 10.7.2.20 en
nano trabajo/respuestas.txt
bash check.sh cola
nano trabajo/ficha-1.txt
bash check.sh fichas
python3 mirar.py recorrer 1
```

In `nano`, Ctrl-O and Enter save, and Ctrl-X exits. `buscar` accepts an address, a name or an identifier. `bash check.sh`, with nothing else, reviews both parts. To start again, rename `trabajo/`.

On the cards, the text goes after the colon and can go on in the lines below. Records are cited one by one or as a range: `R03-R05`.

## What it reviews and what it doesn’t

`check.sh cola` accepts that an alert that could be closed is left waiting, and tells you so. `check.sh fichas` checks that no parts are missing, that the identifiers exist, that the owner is the one on the list, that some line shows what was observed and that the first step can be undone and has to do with the alert. It doesn’t understand what you wrote: a confusing card can pass. You check that yourself when you walk through it.

## If something fails

The programs write their messages in Spanish:

- **“No such file or directory”**: you’re not in the lab’s folder. `pwd` shows which one you’re in.
- **“No encuentro trabajo/respuestas.txt”** (I can’t find it): `bash preparar.sh en` is missing.
- **“Ya existe trabajo”** (it already exists): `preparar.sh` doesn’t overwrite what you wrote. Rename that folder.
- **“falta la decisión”** (the decision is missing): the line has to read like `A0 wait`, without a `#` in front.
- **“buscá el equipo en el calendario y en los otros registros”** (look the host up in the calendar and the other records): some record already answers that alert.
- **“¿qué se pierde si se atiende a la tarde?”** (what is lost if it’s handled in the afternoon?): look for the data that shows it. If there’s none, it can wait.
- **“¿ya terminó?”** (is it over?): look at the time of the last record and at what’s at stake.
- **“ningún registro lo explica entero”** (no record explains it completely, or the one there is leaves something to do): it can’t be closed.
- **“lo que citaste existe, pero no explica este aviso”** (what you cited exists, but doesn’t explain this alert): compare the host, port, day and time of the record with the alert’s.
- **“vale que espere”** (waiting is fine): accepted. There’s also a record that would let you close it.
- **“falta”** and a list of parts: those parts of the card are empty. **“no nombra”**: the host or the owner isn’t the one in the alert or on the list.
- **“no trae ninguno que muestre lo observado”** (none shows what was observed): cite the line, not just the file.
- **“no empieza con un identificador de pasos.csv”**: the first step starts with one, such as `P00`, and the reason goes after it.
- **“no se deshace”** (can’t be undone): look for a step that can. **“no frena ni averigua”** (neither stops nor finds out): that step has nothing to do with this alert.
- **“no dice”** (doesn’t say): that part is too short or lacks a time, a name or a condition.
- **“no existe en datos/”**: an identifier was copied wrong or a range goes past the last one.
- **“todo coincide”** (everything matches) and **“están completas”** (they’re complete): that part is done.

## Maintenance

`bash probar.sh` runs in a few seconds, in a temporary folder. It checks that each alert has its flow and its web request, that both versions of the texts have the same identifiers, that the checker accepts more than twenty valid forms and rejects more than thirty that aren’t, and that the files published in the class are the ones that come out.

The data is made up. `avisos.jsonl` uses the fields that Suricata 7.0.10 documents for `eve.json`, but **it didn’t come from running Suricata**, and the rules don’t exist. The internet addresses are from the blocks for documentation. In `revisar.py`, the answers are stored as hashes so that you don’t read them by accident.
