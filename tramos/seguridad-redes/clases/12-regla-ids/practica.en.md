---
original: d5aec8f24cbe
---
# One rule, eight captures and three candidates

The practice adds up to 180 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Suricata:** on your own virtual machine with Debian 13, like the one in the Data networks stage. You need `sudo` only once, to install.
- **Without Suricata:** on Linux, macOS or WSL (the Linux that is installed inside Windows), with Bash and Python 3.9 or later. You use the saved alerts of three rules. Next to those results write “read”, not “ran”.

Without either of the two, you can do everything on paper with the output at the end, except the new round: for that one use round 3, which is there.

The networks, the hosts and the captures are made up. Suricata reads saved files: at no step does it watch a network.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. Set up and read the format (30 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/12-regla-ids
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you’re going to write.
2. **Only with Suricata.** When it’s installed, Debian leaves a service running that watches the network. You don’t need it here, so turn it off right away:

   ```sh
   sudo apt update
   sudo apt install suricata
   sudo systemctl disable --now suricata
   systemctl is-enabled suricata
   systemctl is-active suricata
   suricata -V
   ```

   `disable` keeps it from starting next time, and `--now` stops it now. Afterwards, `is-enabled` has to say `disabled`. `is-active` may say `inactive`, or `failed` if it hadn’t been able to start: in both cases it’s stopped. If it says `active`, don’t go on. `suricata -V` shows the version; the one in Debian 13 is 7.0.10.
3. Read in English [Rules Format](https://docs.suricata.io/en/suricata-7.0.10/rules/intro.html), from §8.1.1 to §8.1.6. It uses a single example rule. Answer in your own words and copy the short phrase you rely on:
   - Does the port number decide which protocol it is?
   - Does `<-` exist? What would you write if you were interested in what goes from the server to the client?
   - Can you change the order of the options without anything changing?
   - How do you write “this whole network except one host”? Write it down: you’ll use it in part 6.
4. In that page’s example rule, mark the action, the addresses, the direction, the state of the connection and the two texts it looks for. Write in one sentence which question it answers.

**To pick up later:** keep your answers to points 3 and 4.

## 2. The test table, before the rule (30 min)

Fictional case. An accordion factory has these networks:

| Network or host | Address |
| --- | --- |
| Work network | `10.12.1.0/24` |
| Server `pedidos` (orders) | `10.12.2.20`, with HTTP on ports 80 and 8080 and HTTPS on 8443 |
| Server `archivo` (archive) | `10.12.2.21` |

Until October, `pedidos` gave a copy of all the orders at the path `/interno/respaldo`. Since then the copies are on `archivo`, and nobody should request the old path. The page is still there. The question is:

> Does any host on the work network request the path `/interno/respaldo` from `pedidos`, over unencrypted HTTP?

It counts on any port, with or without something after a `?`, and whatever the server replies.

1. Look at the first six captures. `leer.py` shows who said what to whom:

   ```sh
   python3 leer.py captura datos/captura-1.pcap
   ```

   Repeat it with the other five, changing the number.
2. Make a table with one row per capture: source, destination and port, what is requested, where the text `/interno/respaldo` appears and **whether the answer to the question is yes**. Two have to raise an alert and four must not.
3. For each of the four, write **what makes it different** from the request you’re looking for.
4. One of the four is unlike the others: the rule has to stay silent, because the question is about unencrypted HTTP, but the capture doesn’t let you know whether the old path was requested anyway. Which one is it, and what would you write next to it?

Without a computer: **output A**.

**To pick up later:** keep the table.

## 3. Your rule (35 min)

1. Write it on paper **before reading part 4**, which shows others. Follow this order: the action, the protocol, the addresses and the ports, the direction, the state of the connection, where to look and what to look for. Add `msg`, a `sid` between 1000000 and 1999999 and `rev:1`.
2. Copy it into `trabajo/mia.rules`, for example with `nano trabajo/mia.rules`. It goes on a single line.
3. **Predict** with your table on which captures from 1 to 6 it will raise an alert. For each of the silent ones, note down **which part** of the rule silences it. Write the numbers on the `mia` (mine) line of `trabajo/respuestas.txt`.
4. **With Suricata**, first test that the rule can be read and then run it over one capture:

   ```sh
   mkdir trabajo/una
   suricata -T -S trabajo/mia.rules -l trabajo/una
   suricata -r datos/captura-2.pcap -S trabajo/mia.rules -l trabajo/una
   python3 -m json.tool --json-lines < trabajo/una/eve.json | head -40
   ```

   | Option | What it does |
   | --- | --- |
   | `-T` | Reviews the configuration and the rule, and ends |
   | `-S` | Uses **only** the rules in that file |
   | `-l` | Writes the results in that folder |
   | `-r` | Reads a saved capture, instead of watching the network |

   You don’t need `sudo`. It’s normal for it to say that it couldn’t create a “unix command socket”: that’s for giving it orders while it runs, and it isn’t used here. If you repeat this, use another folder: that way the alerts from two runs don’t get mixed.

   `json.tool` puts each field on its own line. Look for the event with `"event_type": "alert"`. What do `signature`, `action` and `url` say? If there isn’t one, go on anyway: point 5 helps you find out why.
5. Run it over all of them:

   ```sh
   bash check.sh regla
   ```

   It runs Suricata once per capture and says on which ones your rule was wrong. If something doesn’t match, go back to the capture, explain why and only then change the rule. Raise `rev` with each change.

   **Without Suricata**, `check.sh regla` will tell you that it didn’t test it. Do the test by hand: a table with your parts in the columns (source, destination, direction, where it looks, what it looks for) and the six captures in the rows. In each cell put “met” or “not met”. The rule raises an alert only if all of them are met. In part 4 you compare it with real alerts.

**To pick up later:** keep `mia.rules`, your prediction and what you corrected. This is a good place to stop.

## 4. Three candidates (30 min)

Three other people wrote a rule for the same question. They’re in `reglas/A.rules`, `reglas/B.rules` and `reglas/C.rules`:

```text
alert tcp any any -> any any (msg:"A: respaldo viejo"; content:"/interno/respaldo"; sid:1000001; rev:1;)
alert http 10.12.1.0/24 any -> 10.12.2.20 80 (msg:"B: respaldo viejo"; flow:established,to_server; http.uri; content:"/interno/respaldo"; sid:1000002; rev:1;)
alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"C: respaldo viejo"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1000003; rev:1;)
```

1. **Predict** on which captures from 1 to 6 each one raises an alert and write it on the `A`, `B` and `C` lines of `respuestas.txt`.
2. Check it:

   ```sh
   bash check.sh candidatas
   ```

   It compares with what Suricata gave, saved in `datos/eve/`. To see the alerts:

   ```sh
   python3 leer.py avisos datos/eve/A
   ```

   Do the same with `B` and `C`.
3. How many alerts does each rule give on those six captures? How many did you expect from a correct rule? Is counting enough?
4. In A’s alert on capture 1, who appears as the source? Why?
5. Fix B with as few changes as possible. Which capture tests each change?
6. Compare C with yours. If they’re different and both are right, on which traffic would they differ?

Without a computer: **output B**.

**To pick up later:** keep the three predictions and the fix for B.

## 5. Two more captures, and the word `drop` (25 min)

1. Read captures 7 and 8 with `leer.py`. Look at the path in 7 and at the `apertura` (opening) line in 8. For each one decide whether the answer to the question is yes and **predict** what rule C does. Write it on `nuevas` (new ones) and run `bash check.sh nuevas`.
2. In each one, is it a false positive, a false negative or neither? Which part of C explains it?
3. Decide what to do about 7: change the rule or leave it as it is. Write the reason and **what you’d stop seeing** with your decision. If you change it and have Suricata, run `check.sh regla` again and look at 7 with `leer.py avisos` and the last `trabajo/salida-N` folder.
4. Someone proposes changing `alert` to `drop`. Before looking, **predict**: what will `action` say if Suricata reads capture 2 with that rule? And with `--simulate-ips`, which pretends to be inline?

   ```sh
   sed 's/^alert/drop/' reglas/C.rules > trabajo/bloquear.rules
   mkdir trabajo/copia trabajo/enlinea
   suricata -r datos/captura-2.pcap -S trabajo/bloquear.rules -l trabajo/copia
   suricata -r datos/captura-2.pcap -S trabajo/bloquear.rules -l trabajo/enlinea --simulate-ips
   grep -h '"event_type":"alert"' trabajo/copia/eve.json trabajo/enlinea/eve.json
   ```

   The first line is from the copy and the second one, from the simulation. Compare `action`, `pcap_cnt` (the number of the packet where it was decided) and `status`.
5. Write for the factory what changes if the rule blocks: where Suricata has to be, what happens to whoever opens the page in capture 7 and what you’d do before deciding.

Without Suricata: **output C**, after predicting.

**To pick up later:** keep your decision about 7 and the note from point 5.

## 6. A new round and an umbrella workshop (30 min)

**No help.** First the round, then the case.

### The round (10 min)

`reglas/ronda.rules` answers another question, about the price list:

```text
alert http 10.12.1.0/24 any -> 10.12.2.0/24 any (msg:"Cambio en la lista de precios"; flow:established,to_server; http.method; content:"POST"; http.uri; content:"/precios"; startswith; sid:1000010; rev:1;)
```

In `trabajo/` there are six new captures, from `ronda-a.pcap` to `ronda-f.pcap`. Read them with `leer.py`, write on `ronda` the letters of the ones that raise an alert and run `bash check.sh ronda`. If it fails, explain which part of the rule you misread.

### The workshop (20 min)

Fictional case. An umbrella workshop keeps its patterns on `10.14.2.9`, with HTTP on ports 80 and 8080 and HTTPS on 8443. Only the design computer, `10.14.1.5`, may change a pattern: it does so with a `PUT` request to `/moldes/` and a number. The work network is `10.14.1.0/24`. They put this rule on a sensor that receives a **copy** of the traffic:

```text
drop http any any -> 10.14.2.9 80 (msg:"Molde cambiado"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/moldes"; sid:1000031; rev:1;)
```

This happened one afternoon. The table was written for the class:

| | Source | Port | Request | Response |
| --- | --- | --- | --- | --- |
| 1 | `10.14.1.5` | 80 | `PUT /moldes/12` | 200 |
| 2 | `10.14.1.18` | 80 | `PUT /moldes/12` | 200 |
| 3 | `10.14.1.18` | 8080 | `PUT /moldes/13` | 200 |
| 4 | `10.14.1.18` | 80 | `GET /moldes/12` | 200 |
| 5 | `10.14.1.22` | 80 | `PUT /viejos/moldes/3` | 200 |
| 6 | `10.14.1.22` | 8443 | can’t be read | can’t be read |

The shift report says:

1. “There were three alerts, so there were three pattern changes that weren’t allowed.”
2. “The alerts say `allowed`: someone had authorized those changes.”
3. “The rule says `drop`, so request 2 didn’t reach the server.”
4. “Nobody changed a pattern over 8443.”

Hand in:

- on which requests the rule raises an alert, one by one, and which part you decide it with;
- a verdict on each point of the report: it holds, it’s wrong or evidence is missing, and with which piece of data;
- the corrected rule, to raise an alert if **another host on the work network** changes a pattern over unencrypted HTTP;
- two more tests you’d do before using it: one that has to raise an alert and one that must not;
- whether you’d make it block tomorrow, and why.

**To pick up later:** keep your verdict before opening the solution.

## Saved output

The alerts are real output from Suricata 7.0.10, the one in Debian 13, which read these same captures on 23 December 2026 in this repository’s CI. The output of `leer.py` has to be the same on your machine. The programs speak Spanish: `avisos` means alerts, `sin avisos`, no alerts, and `apertura`, opening.

**Output A.** What was said in each capture, with `leer.py captura`. For 1, in full. The body says “The old copy was at /interno/respaldo. It’s no longer used.”:

```text
== datos/captura-1.pcap
apertura: sí, desde el SYN
10.12.1.14:40112 -> 10.12.2.20:80
    GET /ayuda HTTP/1.1
    Host: pedidos.fuelle.test
    User-Agent: navegador-del-taller

10.12.2.20:80 -> 10.12.1.14:40112
    HTTP/1.1 200 OK
    Content-Type: text/plain; charset=utf-8
    Content-Length: 58

    La copia vieja estaba en /interno/respaldo. Ya no se usa.
```

The others, summarized:

| Capture | Opening | Client | Server | Request | Response |
| --- | --- | --- | --- | --- | --- |
| 2 | yes | `10.12.1.14:40120` | `10.12.2.20:80` | `GET /interno/respaldo` | 200, “Copia del lunes: 214 pedidos.” (Monday’s copy: 214 orders) |
| 3 | yes | `10.12.1.22:51300` | `10.12.2.20:8443` | bytes that can’t be read as text | bytes that can’t be read as text |
| 4 | yes | `10.12.1.22:51344` | `10.12.2.21:80` | `GET /interno/respaldo` | 200, “Copia del martes: 219 pedidos.” (Tuesday’s copy: 219 orders) |
| 5 | yes | `10.12.1.31:38870` | `10.12.2.20:8080` | `GET /interno/respaldo?dia=lunes` | 404, “No existe esa página.” (That page doesn’t exist) |
| 6 | yes | `10.12.1.31:38902` | `10.12.2.20:80` | `GET /buscar?texto=/interno/respaldo` | 200, “Sin resultados.” (No results) |
| 7 | yes | `10.12.1.22:51402` | `10.12.2.20:80` | `GET /interno/respaldo-guia` | 200, “Las copias se piden ahora en archivo.” (Copies are now requested on archivo) |
| 8 | it isn’t in the capture | `10.12.1.14:40044` | `10.12.2.20:80` | `GET /interno/respaldo` | 200, “Copia del lunes: 214 pedidos.” |

**Output B.** `leer.py avisos` with each candidate, on the eight captures. Look at the last two only in part 5:

```text
$ python3 leer.py avisos datos/eve/A
captura-1: avisos: 1
    10.12.2.20:80 -> 10.12.1.14:40112  1000001  allowed  A: respaldo viejo
captura-2: avisos: 1
    10.12.1.14:40120 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
captura-3: sin avisos
captura-4: avisos: 1
    10.12.1.22:51344 -> 10.12.2.21:80  1000001  allowed  A: respaldo viejo
captura-5: avisos: 1
    10.12.1.31:38870 -> 10.12.2.20:8080  1000001  allowed  A: respaldo viejo
captura-6: avisos: 1
    10.12.1.31:38902 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
captura-7: avisos: 1
    10.12.1.22:51402 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
captura-8: avisos: 1
    10.12.1.14:40044 -> 10.12.2.20:80  1000001  allowed  A: respaldo viejo
$ python3 leer.py avisos datos/eve/B
captura-1: sin avisos
captura-2: avisos: 1
    10.12.1.14:40120 -> 10.12.2.20:80  1000002  allowed  B: respaldo viejo
captura-3: sin avisos
captura-4: sin avisos
captura-5: sin avisos
captura-6: avisos: 1
    10.12.1.31:38902 -> 10.12.2.20:80  1000002  allowed  B: respaldo viejo
captura-7: avisos: 1
    10.12.1.22:51402 -> 10.12.2.20:80  1000002  allowed  B: respaldo viejo
captura-8: sin avisos
$ python3 leer.py avisos datos/eve/C
captura-1: sin avisos
captura-2: avisos: 1
    10.12.1.14:40120 -> 10.12.2.20:80  1000003  allowed  C: respaldo viejo
captura-3: sin avisos
captura-4: sin avisos
captura-5: avisos: 1
    10.12.1.31:38870 -> 10.12.2.20:8080  1000003  allowed  C: respaldo viejo
captura-6: sin avisos
captura-7: avisos: 1
    10.12.1.22:51402 -> 10.12.2.20:80  1000003  allowed  C: respaldo viejo
captura-8: sin avisos
```

**Output C.** The two alerts from point 4 of part 5, with the fields you compare:

| How it ran | `action` | `pcap_cnt` | `status` |
| --- | --- | --- | --- |
| Reading a copy | `allowed` | 7 | 200 |
| With `--simulate-ips` | `blocked` | 4 | isn’t there |

In capture 2, packet 4 is the request and packet 6, the response.

**Round 3**, summarized:

| Capture | Client | Server | Request | Request body | Response |
| --- | --- | --- | --- | --- | --- |
| a | `10.12.1.41` | `10.12.2.20:80` | `GET /ayuda` | none | 200, “Los cambios van con POST a /precios.” (Changes go with POST to /precios) |
| b | `10.12.3.56` | `10.12.2.21:8080` | `POST /precios` | `fuelle=120` | 403, “No tenés permiso.” (You don’t have permission) |
| c | `10.12.1.51` | `10.12.2.20:80` | `POST /notas` | “Revisar /precios antes del viernes” (Review /precios before Friday) | 200, “Listo.” (Done) |
| d | `10.12.1.44` | `10.12.2.20:80` | `POST /precios-mayoristas` | `fuelle=120` | 200, “Listo.” |
| e | `10.12.1.21` | `10.12.2.20:8080` | `POST /borrador/precios` | `fuelle=120` | 200, “Listo.” |
| f | `10.12.1.12` | `10.12.2.20:8443` | bytes that can’t be read as text | unknown | bytes that can’t be read as text |
