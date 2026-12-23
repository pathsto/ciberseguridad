---
original: 10bb3a869080
---
# One warning, three logs and a wrongly accused host

The practice adds up to 190 minutes in six parts. You can stop at the end of any of them: the note “To pick up later” says what to keep. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for getting the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write what you expect to see. **Afterwards** compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that is installed inside Windows, will do.
- **Without that:** you do the same work on paper or in a spreadsheet with the saved output at the end, and you mark yourself with the solution. Next to each result write “read”, not “ran”.

All the data is made up. The programs read files: none of them queries names, captures traffic or looks at your network, and nothing uses the network after you download the lab.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## 1. What the guide asks for and what’s in the files (25 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/09-consultas-de-nombres
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you’re going to write.
2. Read §2.1.3 of NIST’s guide [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf), “DNS for Digital Forensics and Incident Response”. It’s less than a page: it starts on the one with number 8 at the bottom. Answer in your own words and copy the short phrase you rely on:
   - Is it enough to log current queries?
   - Which other log do they have to be matched with to know which host an address belonged to, and what does that log have to keep?
   - Keeping everything has a cost. What does the guide say should **always** be logged?
3. Look at the day’s three files:

   ```sh
   python3 registros.py mostrar datos/consultas.csv
   python3 registros.py mostrar datos/prestamos.csv
   python3 registros.py mostrar datos/flujos.csv
   ```

   **Fictional case.** A soda siphon works fills siphons and delivers them by truck. It’s 18 November 2026. Its hosts are on `10.7.1.0/24` and its servers, on `10.7.2.0/24`.

   | File | What it has | Time |
   | --- | --- | --- |
   | `consultas.csv` (queries) | Everything the works’ resolver was asked since 00:00 UTC, except the two series in part 5 | UTC |
   | `prestamos.csv` (leases) | The DHCP leases. Each line joins the assignment and its renewals | Local, `-03:00` |
   | `flujos.csv` (flows) | What passed through the router, before it changes the addresses to go out to the internet. It dropped no packets. Conversations with the works’ own resolver were taken out, because they’re already in `consultas.csv` | UTC |

   The `id` column is there so you can cite: `C05` is a query, `P3` a lease and `F07` a flow. In the leases, `inicio` is the start, `fin` the end, `direccion` the address and `equipo` the host. In the flows, `paq` is the number of packets. The hosts’ names say what they’re for: `oficina` (office), `reparto` (delivery), `despacho` (dispatch), `visita` (visitor), `agente` (where an AI agent works) and `tablet-ventas` (sales tablet).
4. **Search by hand** for two things, without drawing conclusions yet: an address that more than one host has had, and a host that has had more than one address. Which column tells you in each case?
5. **The prediction.** At 16:00, local time, a warning arrives: the name `premio-sifones.example` was used in deceptive emails. The manager searches the queries, finds `10.7.1.34` and says: “It’s the sales tablet. It went to the site: I’m wiping it.” Write down what you’d check before agreeing and what you expect to find.

Without Linux or macOS: **output A**.

**To pick up later:** keep your answers and your prediction.

## 2. Seven matches and a round (60 min)

For each query you find out four things: the **lease** that says which host it was, the **address** it received, the **outbound flow** towards it and whether there’s a **way back**.

1. **The first one, step by step.** Take `C05`, the query for the name in the warning:
   - Which `cliente` asked, and at what UTC time?
   - Look at its leases and its flows. The last argument filters the lines that contain that address:

     ```sh
     python3 registros.py mostrar datos/prestamos.csv 10.7.1.34
     python3 registros.py mostrar datos/flujos.csv 10.7.1.34
     ```

   - Convert the lease times to UTC, adding three. Which one does the query fall in?
   - Is there an outbound flow from the same host, later than the query and towards the address received? And its way back?
2. Open `trabajo/respuestas.txt` with a text editor and complete the `C05` line. It goes like this, with other numbers:

   ```text
   C99 P9 192.0.2.200 F98 con
   ```

   It reads: lease, address, outbound flow, and `con` (with) or `sin` (without) a way back. If there’s no flow, `ninguno` (none) goes after the address. If the query didn’t receive an address, write `ninguna ninguno`.
3. Do the same with `C01`, `C07`, `C09`, `C10`, `C11` and `C14`. If there’s more than one possible flow, cite the first one after the query. Before checking, note which one you’re least sure of.

   ```sh
   bash check.sh cruces
   ```

   It says which piece of data to review, not the answer. “Todo coincide” (everything matches) means the matches are right; not that you’ve understood why.
4. Write one sentence for `C07`, one for `C09` and one for `C14`: what can be claimed and what can’t. The three look alike. What sets them apart?
5. **A new round.** `trabajo/ronda/` has the logs of another day, with other hosts. At the end of part 2 in `respuestas.txt` there are five queries to match in the same way:

   ```sh
   python3 registros.py mostrar trabajo/ronda/consultas.csv
   python3 registros.py mostrar trabajo/ronda/prestamos.csv
   python3 registros.py mostrar trabajo/ronda/flujos.csv
   bash check.sh ronda
   ```

   At least one has the trap of the address that changed hosts. Which one is it, and how did you notice?

Without Linux or macOS: **output A** for the seven matches and **output B**, which has round 3.

**To pick up later:** keep `respuestas.txt`, your three sentences and the round number, which is in `trabajo/numero.txt`.

## 3. The timeline of the warning (30 min)

The manager needs something that can be read in two minutes and that can be checked.

1. **Predict** how many steps it takes to answer these three questions, with a record supporting each step:
   - Which hosts asked for `premio-sifones.example`?
   - Which one connected afterwards to the address received, and did anything come back?
   - Whose was `10.7.1.34` when the query was made, and whose was it when the warning arrived?
2. Write the timeline in `trabajo/linea.csv`, one line per step and in order: time in UTC, record and what it shows. For example, with a step that isn’t part of this case:

   ```text
   10:42:03,C01,"oficina asks for correo.nube.example"
   ```

   The time is the record’s. For a lease or a flow you can use the start or the end. The leases are in local time: convert them to UTC. Watch out for the one that started the day before.
3. Check it:

   ```sh
   bash check.sh linea
   ```

   It reviews times, order and that no necessary record is missing. **It doesn’t read your sentences:** you review those yourself with the next point.
4. Reread each sentence and cross out whatever its record doesn’t show. Look above all for: people’s names, “went to the site”, “saw the page”, “downloaded” and “was deceived”.
5. Write the manager a paragraph: what’s proven, what isn’t, which host has to be checked first and what happens with the tablet.

**To pick up later:** keep `linea.csv` and your paragraph. This is a good place to stop.

## 4. Connections with no question (20 min)

1. Look for the **outbound** flows whose host doesn’t have, in `consultas.csv`, an earlier query that gave it that address. Start by predicting how many there are. Be careful with the ones that do have a query, but from a while earlier.
2. Write them on the `sueltos` (loose) line of `respuestas.txt`, for example `sueltos F98 F99`, and check:

   ```sh
   bash check.sh sueltos
   ```

3. For each one write two explanations that still stand and a piece of data that would separate them, with where you’d look for it. Look at the destination ports.
4. `F09` isn’t on the list. Why did the host connect without asking again? Which number in `C01` allows it?
5. `F15` goes to the same address as `premio-sifones.example`. Can you say that this host went to the site in the warning? Notice which other name received that address.
6. Write down what you can see and what you can’t see in these logs in two cases: if the answer was in the host’s **cache**, and if the host used **encrypted DNS** with another server.

Without Linux or macOS: **output A**.

**To pick up later:** keep your explanations.

## 5. A burst and a series of long names (25 min)

That same day there were two series that were kept separately. They aren’t in `consultas.csv`, and in `flujos.csv` there’s no connection resulting from them.

1. Look at them and summarize them:

   ```sh
   python3 registros.py mostrar datos/rafaga.csv
   python3 registros.py resumir datos/rafaga.csv
   python3 registros.py mostrar datos/largos.csv
   python3 registros.py resumir datos/largos.csv
   ```

   A **label** is each part of the name between dots. In the summary, `consultas` is the number of queries, `clientes` the addresses that asked, `nombres distintos` the distinct names and how many domains they’re in, and `etiqueta más larga` the length of the longest label.
2. Which host did each series come from? Write the lease on the `rafaga` (burst) and `largos` (long) lines, and check with `bash check.sh series`.
3. For each series complete:

   | | Burst | Long names |
   | --- | --- | --- |
   | What’s odd about it, with numbers | | |
   | An ordinary cause | | |
   | A worrying cause | | |
   | The first piece of data that would separate them, and where it is | | |
   | What you’d find if it were the ordinary one | | |
   | What you’d find if it were the worrying one | | |

4. In the long series, two names received `127.0.0.2`, an address that is always “this same host” and doesn’t lead to any site. What may that server be answering, if it isn’t an address to connect to?
5. Someone says: “There were no connections in either series, so nothing left in either.” Does that hold for both? What did the owner of `fichas.example` receive?

Without Linux or macOS: **output C**.

**To pick up later:** keep the table.

## 6. The snail farm (30 min)

Both routes do this part in the same way, on paper and with **no help**. Fictional case.

A snail farm is three hours behind UTC. Its hosts are on `10.4.1.0/24`. It’s 25 November 2026. The sensor is on the router, sees everything that goes out and everything that comes in, and dropped no packets. The tables were written for the class; they aren’t a program’s output.

**A.** The queries the farm’s own resolver received since 11:00 UTC. The earlier ones were deleted:

| | time UTC | client | name | result | answer | TTL |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 11:58:40 | 10.4.1.15 | `recetas-mar.example` | NOERROR | 192.0.2.120 | 60 |
| 2 | 12:10:05 | 10.4.1.15 | `clima-valle.example` | NOERROR | 198.51.100.7 | 86400 |
| 3 | 15:20:30 | 10.4.1.15 | `recetas-mar.example` | NOERROR | 192.0.2.120 | 60 |
| 4 to 43 | from 15:21:00 to 15:40:30, every 30 s | 10.4.1.18 | `humedad.criadero.test` | NXDOMAIN | | |

**B.** The leases, in local time (`-03:00`):

| | start | end | address | host |
| --- | --- | --- | --- | --- |
| a | 08:30:00 | 11:30:00 | 10.4.1.15 | `empaque` |
| b | 12:05:00 | 17:00:00 | 10.4.1.15 | `notebook-visita` |
| c | 08:00:00 | 18:00:00 | 10.4.1.18 | `sala-cria` |

**C.** The day’s flows, in UTC, that go to the two addresses received or come from them. You weren’t given the rest:

| | start | end | source | destination | packets |
| --- | --- | --- | --- | --- | --- |
| i | 12:10:06 | 12:10:09 | 10.4.1.15:44120 | 198.51.100.7:443 | 12 |
| ii | 12:10:06 | 12:10:09 | 198.51.100.7:443 | 10.4.1.15:44120 | 14 |
| iii | 15:20:31 | 15:20:34 | 10.4.1.15:51904 | 192.0.2.120:443 | 3 |
| iv | 16:40:02 | 16:40:05 | 10.4.1.18:39011 | 198.51.100.7:443 | 11 |
| v | 16:40:02 | 16:40:05 | 198.51.100.7:443 | 10.4.1.18:39011 | 13 |

This is the report you’re given:

1. “`empaque` connected over this network to the address of `recetas-mar.example`.”
2. “`notebook-visita` asked for `recetas-mar.example`, and the resolver answered `192.0.2.120`.”
3. “At 15:20, `notebook-visita` downloaded something from `192.0.2.120`.”
4. “`sala-cria` uses encrypted DNS: at 16:40 it connected to an address without having asked for it.”
5. “The forty queries from `sala-cria` were made by a malicious program.”
6. “In the whole day, only `empaque` and `notebook-visita` asked for `recetas-mar.example`.”
7. “At 12:10, local time, `10.4.1.15` connected to `198.51.100.7`.”
8. “`empaque` connected to `198.51.100.7` one second after asking for `clima-valle.example`.”

Hand in:

- a verdict on each point, and with which line or piece of data: **it holds** if the logs show it, **it’s wrong** if a record contradicts it, or if it would have to appear in a complete table and doesn’t, and **evidence is missing** if none shows it or contradicts it;
- for point 4, two more explanations and the piece of data that would separate them;
- for point 5, what this series has that doesn’t look like the burst in part 5;
- point 1, rewritten so that it holds.

**To pick up later:** keep your verdict before opening the solution.

## Saved output

This is real output from this lab, run on 23 December 2026 on macOS with Python 3.14.3. On every change, `probar.sh` compares it with what comes out on Ubuntu 24.04. The data is always the same, so on your machine it has to be equal.

**Output A.** The day’s three files:

```text
$ python3 registros.py mostrar datos/consultas.csv
id   hora UTC      cliente    nombre                   tipo  resultado  respuestas                   ttl
C01  10:42:03.120  10.7.1.21  correo.nube.example      A     NOERROR    198.51.100.20 198.51.100.21  3600
C02  10:53:10.408  10.7.1.34  mapas.rutas.example      A     NOERROR    192.0.2.44                   300
C03  11:05:41.002  10.7.1.22  pedidos.soderia.test     A     NOERROR    10.7.2.20                    600
C04  11:05:41.003  10.7.1.22  pedidos.soderia.test     AAAA  NOERROR    -                            -
C05  11:20:02.317  10.7.1.34  premio-sifones.example   A     NOERROR    203.0.113.80                 300
C06  12:02:30.644  10.7.1.21  catalogo-vidrio.example  A     NOERROR    203.0.113.80                 3600
C07  12:40:15.090  10.7.1.40  premio-sifones.example   A     NOERROR    203.0.113.80                 300
C08  12:41:07.551  10.7.1.40  correo.nube.example      A     NOERROR    198.51.100.20 198.51.100.21  3600
C09  13:15:22.876  10.7.1.22  turnos-camion.example    A     NOERROR    192.0.2.77                   120
C10  14:50:09.233  10.7.1.34  balanza.soderia.test     A     NXDOMAIN   -                            -
C11  16:12:40.700  10.7.1.34  mapas.rutas.example      A     NOERROR    192.0.2.44                   300
C12  17:05:50.015  10.7.1.35  correo.nube.example      A     NOERROR    198.51.100.20 198.51.100.21  3600
C13  18:29:58.460  10.7.1.22  hielo-seco.example       A     NOERROR    198.51.100.90                60
C14  18:30:06.112  10.7.1.21  hielo-seco.example       A     NOERROR    198.51.100.90                60
$ python3 registros.py mostrar datos/prestamos.csv
id  inicio                     fin                        direccion  mac                equipo
P1  2026-11-17T22:10:04-03:00  2026-11-18T22:10:04-03:00  10.7.1.40  00:00:5e:00:53:40  agente
P2  2026-11-18T07:41:20-03:00  2026-11-18T18:06:02-03:00  10.7.1.21  00:00:5e:00:53:21  oficina
P3  2026-11-18T07:52:48-03:00  2026-11-18T12:31:05-03:00  10.7.1.34  00:00:5e:00:53:0a  reparto
P4  2026-11-18T08:03:10-03:00  2026-11-18T18:20:41-03:00  10.7.1.22  00:00:5e:00:53:22  despacho
P5  2026-11-18T09:31:00-03:00  2026-11-18T11:31:00-03:00  10.7.1.51  00:00:5e:00:53:7c  visita
P6  2026-11-18T13:10:12-03:00  2026-11-18T17:40:30-03:00  10.7.1.34  00:00:5e:00:53:1b  tablet-ventas
P7  2026-11-18T14:05:33-03:00  2026-11-18T18:05:33-03:00  10.7.1.35  00:00:5e:00:53:0a  reparto
$ python3 registros.py mostrar datos/flujos.csv
id   inicio UTC    fin UTC       origen             destino            prot  paq  bytes
F01  10:42:04.010  10:42:09.480  10.7.1.21:50122    198.51.100.21:443  tcp   21   4380
F02  10:42:04.052  10:42:09.471  198.51.100.21:443  10.7.1.21:50122    tcp   25   18720
F03  10:53:11.002  10:53:14.770  10.7.1.34:41210    192.0.2.44:443     tcp   16   2950
F04  10:53:11.040  10:53:14.761  192.0.2.44:443     10.7.1.34:41210    tcp   19   15210
F05  11:05:41.200  11:05:43.905  10.7.1.22:49810    10.7.2.20:8443     tcp   12   2210
F06  11:05:41.201  11:05:43.904  10.7.2.20:8443     10.7.1.22:49810    tcp   11   6040
F07  11:20:03.105  11:20:41.330  10.7.1.34:41388    203.0.113.80:443   tcp   18   3912
F08  11:20:03.149  11:20:41.322  203.0.113.80:443   10.7.1.34:41388    tcp   22   21480
F09  11:25:10.640  11:25:12.118  10.7.1.21:50186    198.51.100.20:443  tcp   11   2004
F10  11:25:10.682  11:25:12.110  198.51.100.20:443  10.7.1.21:50186    tcp   10   3377
F11  12:02:31.077  12:02:52.900  10.7.1.21:50390    203.0.113.80:443   tcp   40   6120
F12  12:02:31.120  12:02:52.893  203.0.113.80:443   10.7.1.21:50390    tcp   57   61044
F13  12:33:05.300  12:35:40.018  10.7.1.51:60112    192.0.2.53:853     tcp   26   3480
F14  12:33:05.338  12:35:40.010  192.0.2.53:853     10.7.1.51:60112    tcp   24   7215
F15  12:33:09.410  12:33:30.722  10.7.1.51:60120    203.0.113.80:443   tcp   15   2875
F16  12:33:09.455  12:33:30.715  203.0.113.80:443   10.7.1.51:60120    tcp   17   14902
F17  12:41:08.200  12:41:12.006  10.7.1.40:45502    198.51.100.20:443  tcp   19   3166
F18  12:41:08.243  12:41:12.001  198.51.100.20:443  10.7.1.40:45502    tcp   23   20418
F19  13:15:23.100  13:15:26.130  10.7.1.22:50044    192.0.2.77:443     tcp   3    180
F20  13:40:00.515  13:40:06.283  10.7.1.22:50071    198.51.100.44:443  tcp   14   2540
F21  13:40:00.560  13:40:06.275  198.51.100.44:443  10.7.1.22:50071    tcp   13   9022
F22  16:12:41.330  16:12:47.012  10.7.1.34:52011    192.0.2.44:443     tcp   17   3075
F23  16:12:41.371  16:12:47.003  192.0.2.44:443     10.7.1.34:52011    tcp   20   16100
F24  17:05:51.220  17:05:58.640  10.7.1.35:41920    198.51.100.21:443  tcp   20   4102
F25  17:05:51.263  17:05:58.633  198.51.100.21:443  10.7.1.35:41920    tcp   24   17850
F26  18:29:59.080  18:30:20.415  10.7.1.22:50233    198.51.100.90:443  tcp   22   3950
F27  18:29:59.126  18:30:20.407  198.51.100.90:443  10.7.1.22:50233    tcp   29   30266
```

**Output B.** Round 3, which is set up with `bash preparar.sh 3`. You have to match `C104`, `C106`, `C107`, `C108` and `C109`:

```text
$ python3 registros.py mostrar trabajo/ronda/consultas.csv
id    hora UTC      cliente    nombre                     tipo  resultado  respuestas                ttl
C101  12:00:54.596  10.7.1.86  cajones.example            A     NOERROR    192.0.2.78                60
C102  12:17:31.613  10.7.1.39  banco.example              A     NOERROR    198.51.100.207            60
C103  12:19:17.066  10.7.1.86  avisos.example             A     NOERROR    198.51.100.190            3600
C104  13:05:00.829  10.7.1.70  fotos.example              A     NOERROR    192.0.2.131               3600
C105  13:05:30.996  10.7.1.86  fotos.example              A     NOERROR    192.0.2.131               3600
C106  13:37:46.023  10.7.1.80  turnos-viejo.soderia.test  A     NXDOMAIN   -                         -
C107  18:25:57.632  10.7.1.70  gas.example                A     NOERROR    192.0.2.55 203.0.113.149  300
C108  18:29:55.251  10.7.1.80  envases.example            A     NOERROR    192.0.2.56                3600
C109  18:49:21.760  10.7.1.39  banco.example              A     NOERROR    198.51.100.207            300
$ python3 registros.py mostrar trabajo/ronda/prestamos.csv
id    inicio                     fin                        direccion  mac                equipo
P101  2026-11-19T07:41:50-03:00  2026-11-19T11:38:42-03:00  10.7.1.70  00:00:5e:00:53:88  deposito
P102  2026-11-19T07:43:03-03:00  2026-11-19T11:45:06-03:00  10.7.1.49  00:00:5e:00:53:41  taller
P103  2026-11-19T07:49:33-03:00  2026-11-19T17:55:36-03:00  10.7.1.86  00:00:5e:00:53:9a  archivo
P104  2026-11-19T07:51:41-03:00  2026-11-19T11:50:12-03:00  10.7.1.80  00:00:5e:00:53:f8  camion
P105  2026-11-19T08:08:02-03:00  2026-11-19T11:52:26-03:00  10.7.1.39  00:00:5e:00:53:9d  laboratorio
P106  2026-11-19T12:45:23-03:00  2026-11-19T17:32:06-03:00  10.7.1.80  00:00:5e:00:53:e6  tablet-2
P107  2026-11-19T12:54:19-03:00  2026-11-19T17:34:24-03:00  10.7.1.39  00:00:5e:00:53:4b  notebook-3
P108  2026-11-19T13:02:29-03:00  2026-11-19T17:42:27-03:00  10.7.1.70  00:00:5e:00:53:52  lavado
P109  2026-11-19T13:09:24-03:00  2026-11-19T17:54:16-03:00  10.7.1.49  00:00:5e:00:53:c7  caja
$ python3 registros.py mostrar trabajo/ronda/flujos.csv
id    inicio UTC    fin UTC       origen              destino             prot  paq  bytes
F101  12:00:57.479  12:01:36.085  10.7.1.86:33464     192.0.2.78:443      tcp   28   6608
F102  12:00:57.518  12:01:36.077  192.0.2.78:443      10.7.1.86:33464     tcp   32   26464
F103  12:17:32.684  12:17:50.462  10.7.1.39:58602     198.51.100.207:443  tcp   49   9800
F104  12:17:32.705  12:17:50.454  198.51.100.207:443  10.7.1.39:58602     tcp   53   46905
F105  12:19:18.330  12:19:46.143  10.7.1.86:44332     198.51.100.190:443  tcp   34   6494
F106  12:19:18.397  12:19:46.135  198.51.100.190:443  10.7.1.86:44332     tcp   38   38038
F107  13:05:33.650  13:05:54.917  10.7.1.86:59359     192.0.2.131:443     tcp   39   7020
F108  13:05:33.729  13:05:54.909  192.0.2.131:443     10.7.1.86:59359     tcp   43   34744
F109  18:25:58.142  18:26:36.571  10.7.1.70:44570     203.0.113.149:443   tcp   36   7776
F110  18:25:58.191  18:26:36.563  203.0.113.149:443   10.7.1.70:44570     tcp   40   41280
F111  18:29:55.851  18:29:59.044  10.7.1.80:50317     192.0.2.56:443      tcp   24   5376
F112  18:29:55.889  18:29:59.036  192.0.2.56:443      10.7.1.80:50317     tcp   28   21532
```

**Output C.** The first four lines of each series and its summary:

```text
$ python3 registros.py mostrar datos/rafaga.csv | head -5
id   hora UTC      cliente    nombre                  tipo  resultado  respuestas  ttl
R01  17:12:05.218  10.7.1.34  tliefvakqotc.example    A     NXDOMAIN   -           -
R02  17:12:07.152  10.7.1.34  wbxmfwoxnffhb.example   A     NXDOMAIN   -           -
R03  17:12:08.596  10.7.1.34  scywmzxdjgvhx.example   A     NXDOMAIN   -           -
R04  17:12:11.541  10.7.1.34  yigmikzbg.example       A     NXDOMAIN   -           -
$ python3 registros.py resumir datos/rafaga.csv
consultas          36, de 17:12:05 a 17:13:29 UTC
clientes           10.7.1.34
nombres distintos  36, en 36 dominios
etiqueta más larga de 9 a 14 caracteres
NXDOMAIN           36
$ python3 registros.py mostrar datos/largos.csv | head -5
id   hora UTC      cliente    nombre                                                   tipo  resultado  respuestas  ttl
L01  15:02:11.640  10.7.1.40  6270a124a53ccc4bb86ac5550908fd2894ef75a4.fichas.example  A     NXDOMAIN   -           -
L02  15:02:25.121  10.7.1.40  b18b053e4a64d66d01bfb1bced6352b87f50a750.fichas.example  A     NXDOMAIN   -           -
L03  15:02:31.686  10.7.1.40  6a94a9c12c7ee1a546c4c1c49df53f88bb061e93.fichas.example  A     NXDOMAIN   -           -
L04  15:02:39.748  10.7.1.40  06e3899705d8bba504621608ebb23dd5174db6bd.fichas.example  A     NXDOMAIN   -           -
$ python3 registros.py resumir datos/largos.csv
consultas          24, de 15:02:11 a 15:06:32 UTC
clientes           10.7.1.40
nombres distintos  24, en 1 dominio
etiqueta más larga de 40 a 40 caracteres
NXDOMAIN           22
NOERROR            2
```
