---
original: dbb20fc4dec4
---
# Four connections and twelve claims

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up again” note says what to save. If you do it in two sessions, the best place to stop is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab README and the linked pages. It is for looking up what a field means, not for being given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence shows and something it doesn’t.

**Choose a route** and note it down:

- **With Linux or macOS:** you need Bash and Python 3.9 or later. Nothing else gets installed. On Windows, a virtual machine with Linux or WSL, the Linux that is installed inside Windows, will do.
- **Without that:** you do the same work on paper or in a spreadsheet with the saved output at the end, and mark yourself with the solution. Next to each result write “read”, not “run”.

All the data is made up. The programs read files: none of them captures traffic, decrypts or looks at your network, and nothing uses the network after you download the lab.

**If something fails, don’t go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

## 1. What ECH hides and what is in the records (30 min)

1. Get the lab, if you don’t have it: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**. If you downloaded the ZIP, the first folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/seguridad-redes/labs/10-trafico-cifrado
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/`, where you will write.
2. Read [§1 of RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html#section-1), “Introduction”. It is four paragraphs. An “anonymity set” is the group of sites that can’t be told apart from outside. Answer in your own words and copy the short sentence you rely on:
   - Which piece of data was left unencrypted in TLS 1.3 and is the most sensitive?
   - What is still known about the connection even if ECH is used?
   - In which two other ways can the site be seen anyway?
3. Look at the records:

   ```sh
   cat datos/equipos.txt
   python3 registros.py mostrar datos/flujos.csv
   python3 registros.py mostrar datos/dns.csv
   python3 registros.py mostrar datos/tls.csv
   python3 registros.py mostrar datos/proxy.csv
   python3 registros.py mostrar datos/equipo.csv
   ```

   **Fictional case.** A workshop repairs accordions. It is 18 November 2026, and all times are in UTC. The sensor is on the router, before it changes the addresses to go out to the internet, and it lost no packets. The computers’ addresses are fixed.

   | File | What it has |
   | --- | --- |
   | `equipos.txt` | Which computer has each address |
   | `flujos.csv` | The flows of four connections, one line per direction. Queries to the resolver, the workshop’s own name server, were taken out because they are in `dns.csv` |
   | `dns.csv` | What the resolver was asked between 14:00 and 15:00 |
   | `tls.csv` | What the sensor saw of the start of TLS on connections to port 443. `server_name` is the name in view; `ech`, whether the extension was there; `established`, whether the encrypted connection was set up; `subject`, the name on the certificate, if visible |
   | `proxy.csv` | What the proxy logged. `bytes_subida` are the bytes the computer sent through the tunnel; `cuenta` is the account. `resultado` 200 means the tunnel was opened |
   | `equipo.csv` | What the backup program logged; it is only on `oficina`. It signs in with an account of its own, `copias`. `respuesta=201` is what the server answered: “created” |

   The `id` values are for citing: `F01` is a flow, `D01` a query, `T01` a start of TLS, `X01` a request to the proxy and `E01` an entry logged on the computer. In `tls.csv`, `si` means yes.
4. **Put the four connections together.** On a sheet of paper, group the lines that speak about the same one, by addresses, ports and time. Name them after their computer: `planos`, `mostrador`, `taller` and `oficina`. This command brings the lines that have a given value:

   ```sh
   python3 registros.py buscar datos 10.12.1.22
   ```

5. **The prediction.** Two of the four have something odd: one is missing a line that the others have, and another has extra flows. Which are they, and what explains it?

Without Linux or macOS: **output A**.

**To pick up again:** save your answers and the sheet with the four connections.

## 2. The twelve claims (45 min)

Someone wrote twelve sentences about those connections:

1. `mostrador` connected to `203.0.113.40`, port 443.
2. `planos` uploaded a file to `moldes.example`.
3. Eusebio was using `taller` at 14:32.
4. `oficina` uploaded `presupuesto-07.ods` to `copias.example`.
5. What `planos` sent included customer data.
6. `taller` asked the proxy for a tunnel to `repuestos.example`, port 443.
7. `mostrador` used `portada.example` and no other site.
8. `mostrador` went to a betting site.
9. `planos` sent `198.51.100.30` more than 4 MB in IP packets.
10. `taller` opened the page `/precios` on `repuestos.example`.
11. `oficina` asked the resolver for `copias.example` and received `203.0.113.75`.
12. Over that connection, `oficina` sent `presupuesto-07.ods` and no other file.

None of them is refuted: all twelve go into one of the three categories.

1. **Predict** how many will end up proven. Write it down before you start.
2. Classify them one at a time, with the two questions from the first reading. Write in `trabajo/respuestas.txt`, one line per claim, with four parts separated by `|`:

   ```text
   number | category | lines | missing data
   ```

   - **Proven:** the line that shows it. The missing data stays empty.
   - **Compatible:** the line that points to it, and the data that would decide it.
   - **Without evidence:** the lines stay empty. The missing data goes in.

   This example is from the sign factory in the reading: `2 | compatible | T1 F2 | the download log of diseno`. The categories are accepted in English: `proven`, `compatible`, `without evidence`.
3. For each compatible one, write in your notes **another explanation** that the same lines allow. If you can’t find any, check whether it is proven.

**To pick up again:** save `respuestas.txt` and your explanations.

## 3. Check and correct (20 min)

1. Mark the two you have most doubts about. Then:

   ```sh
   bash check.sh doce
   ```

   It says which claim to review and why, not the answer. Its messages are in Spanish; the README translates them. It accepts any line that is enough, and others from the same connection next to it. No program marks the missing data: it only checks that you wrote something.
2. Correct one at a time. Before changing a category, go back to the lines: trying all three until one passes teaches you nothing.
3. Compare your prediction. If you expected more proven ones, which word in the sentence asked for more than the line gives?

Without Linux or macOS: mark yourself with part 2 of the solution, which explains each one.

**To pick up again:** save what you changed and why. This is a good place to stop.

## 4. A round with other records (25 min)

`trabajo/ronda/` has three other connections from the same workshop, with other computers, and six claims. The same sentence can change category depending on which records there are. The `copias` account is still the backup program’s.

1. Look at them:

   ```sh
   cat trabajo/ronda/equipos.txt trabajo/ronda/afirmaciones.en.txt
   for f in flujos dns tls proxy equipo; do python3 registros.py mostrar trabajo/ronda/$f.csv; done
   ```

2. **Predict:** which computer has a log of its own and which doesn’t? Which sentences depend on that?
3. Answer on lines `R1` to `R6` of `trabajo/respuestas.txt` and run `bash check.sh ronda`.
4. Choose a claim that is compatible or without evidence. Write, in the format of these files, the made-up line that would make it proven.

Without Linux or macOS: **output B**, which has round 3.

**To pick up again:** save your answers and the round number, which is in `trabajo/numero.txt`.

## 5. Choose which record to add (25 min)

The workshop has three open questions:

- **P1.** Which files leave `planos` for `moldes.example`?
- **P2.** Which site does `mostrador` connect to when TLS shows `portada.example`?
- **P3.** Can the copy of `presupuesto-07.ods` be recovered?

And these options on the table:

| | Option | What it would keep |
| --- | --- | --- |
| a | Upload log of the program `planos` uses | File, time, destination and result, for that program |
| b | Send `mostrador` through the proxy | Computer, time, destination name and bytes. No account |
| c | Browser history of every computer | Every page opened by every person |
| d | Decrypting in the middle | The content of every computer’s connections |
| e | Download the copy and open it | Nothing new: it is a test, not a record |
| f | Keep every packet, without decrypting | Everything already visible, plus the encrypted part |

1. For each question, write which options **answer it**. There can be more than one.
2. Among those, choose the one that collects the least data about people. Note which field you would leave out, how many days you would keep it and who reads it.
3. Compare your choice for P1 with decrypting in the middle, in four lines: what each one answers, what extra it collects, what has to change on the computers and what stays unanswered.
4. Is there any of the three that decrypting does **not** answer? And any where you would decide not to collect anything else?

It is a comparison on paper: there is nothing to install or decrypt.

**To pick up again:** save your table and the comparison.

## 6. The puppet workshop (25 min)

Both routes do this part the same way, on paper and with **no help**. Fictional case. The table was written for the class; it isn’t the output of a program.

A puppet workshop has two computers with fixed addresses: `hilos` (`10.15.1.21`) and `tablero` (`10.15.1.20`). The sensor lost no packets. These are **all** the connections of both with the internet between 20:00 and 20:30 UTC:

```text
E1  20:09:40  hilos    program=sistema  event=session-opened  account=ines
D1  20:09:58  10.15.1.21 asked for bocetos.example and received 203.0.113.90
F1  20:10:02 to 20:10:09  10.15.1.21:50400 -> 203.0.113.90:443   tcp     60 packets      9,800 bytes
F2  20:10:02 to 20:10:09  203.0.113.90:443 -> 10.15.1.21:50400   tcp     48 packets     61,200 bytes
T1  20:10:02  10.15.1.21:50400 -> 203.0.113.90:443   TLS 1.3  name in view: bocetos.example  ECH: no
F3  20:12:00 to 20:15:10  10.15.1.20:50912 -> 198.51.100.44:443  tcp  5,900 packets  8,480,000 bytes
F4  20:12:00 to 20:15:10  198.51.100.44:443 -> 10.15.1.20:50912  tcp  2,950 packets    156,000 bytes
T2  20:12:00  10.15.1.20:50912 -> 198.51.100.44:443  TLS 1.3  name in view: acceso.example   ECH: yes
E2  20:15:09  tablero  program=sincro   event=upload-failed   account=sincro  file=obra-final.mp4 destination=archivo-obras.example
```

This is the report you are given:

1. “`hilos` asked, in TLS, for the name `bocetos.example`.”
2. “In that time, `tablero` finished uploading `obra-final.mp4`.”
3. “Inés was using `hilos` at 20:10.”
4. “`tablero` tried to send a file to `archivo-obras.example`, even though TLS shows another name.”
5. “Whoever was using `hilos` wanted to copy someone else’s sketch.”
6. “`hilos` sent a 50 MB video over the internet between 20:00 and 20:30.”
7. “The 8.48 MB that left `tablero` were part of `obra-final.mp4`.”

Here there may be **refuted** claims. Hand in:

- the category of each point, with the line or the missing data;
- why T2 and E2 have different names, and whether that is a contradiction;
- the question that matters most to the workshop, the record or test that answers it and why there is no need to decrypt anything;
- a line you would write yourself instead of point 5.

**To pick up again:** save your verdict before opening the solution.

## Saved output

This is real output from this lab, run on 23 December 2026 on macOS, with Python 3.14.3. The data in `datos/` is always the same, and a round comes out the same for the same number. `mostrar` removes the date from the times so that the table fits, and puts `-` where the field is empty.

**Output A.** The records from part 1:

```text
$ cat datos/equipos.txt
10.12.1.9   oficina
10.12.1.14  planos
10.12.1.22  mostrador
10.12.1.31  taller
10.12.2.20  proxy
10.12.2.53  resolver
```

```text
$ python3 registros.py mostrar datos/flujos.csv
id   inicio         fin            origen         puerto_origen  destino        puerto_destino  protocolo  paquetes  bytes
F01  14:05:10.120Z  14:05:52.400Z  10.12.1.14     51820          198.51.100.30  443             tcp        2960      4262310
F02  14:05:10.151Z  14:05:52.398Z  198.51.100.30  443            10.12.1.14     51820           tcp        1480      81900
F03  14:18:02.010Z  14:21:40.300Z  10.12.1.22     49702          203.0.113.40   443             tcp        2110      138400
F04  14:18:02.034Z  14:21:40.296Z  203.0.113.40   443            10.12.1.22     49702           tcp        6480      9402000
F05  14:32:20.050Z  14:32:58.200Z  10.12.1.31     40112          10.12.2.20     3128            tcp        214       19640
F06  14:32:20.051Z  14:32:58.199Z  10.12.2.20     3128           10.12.1.31     40112           tcp        640       861000
F07  14:32:20.120Z  14:32:58.190Z  10.12.2.20     58230          192.0.2.80     443             tcp        212       19300
F08  14:32:20.148Z  14:32:58.188Z  192.0.2.80     443            10.12.2.20     58230           tcp        636       860600
F09  14:40:01.200Z  14:40:19.800Z  10.12.1.9      55340          203.0.113.75   443             tcp        1700      2433900
F10  14:40:01.226Z  14:40:19.798Z  203.0.113.75   443            10.12.1.9      55340           tcp        850       49100
```

```text
$ python3 registros.py mostrar datos/dns.csv
id   hora           cliente     nombre             tipo  resultado  respuestas
D01  14:05:10.080Z  10.12.1.14  moldes.example     A     NOERROR    198.51.100.30
D02  14:32:20.090Z  10.12.2.20  repuestos.example  A     NOERROR    192.0.2.80
D03  14:40:01.150Z  10.12.1.9   copias.example     A     NOERROR    203.0.113.75
```

```text
$ python3 registros.py mostrar datos/tls.csv
id   hora           origen      puerto_origen  destino        puerto_destino  version  server_name        ech  established  subject
T01  14:05:10.182Z  10.12.1.14  51820          198.51.100.30  443             TLSv13   moldes.example     no   si           -
T02  14:18:02.060Z  10.12.1.22  49702          203.0.113.40   443             TLSv13   portada.example    si   si           -
T03  14:32:20.177Z  10.12.2.20  58230          192.0.2.80     443             TLSv12   repuestos.example  no   si           CN=repuestos.example
T04  14:40:01.254Z  10.12.1.9   55340          203.0.113.75   443             TLSv13   copias.example     no   si           -
```

```text
$ python3 registros.py mostrar datos/proxy.csv
id   hora_fin       cliente     cuenta   metodo   pedido                 resultado  bytes_subida  bytes_bajada
X01  14:32:58.195Z  10.12.1.31  eusebio  CONNECT  repuestos.example:443  200        8260          827500
```

```text
$ python3 registros.py mostrar datos/equipo.csv
id   hora           equipo   programa  cuenta  evento            detalle
E01  14:40:01.100Z  oficina  copiador  copias  subida-iniciada   archivo=presupuesto-07.ods bytes=2340112 destino=copias.example
E02  14:40:19.790Z  oficina  copiador  copias  subida-terminada  archivo=presupuesto-07.ods bytes=2340112 destino=copias.example respuesta=201
```

**Output B.** Round 3:

```text
$ cat trabajo/ronda/equipos.txt trabajo/ronda/afirmaciones.en.txt
10.12.1.85  barniz
10.12.1.57  embalaje
10.12.1.87  deposito
R1. `deposito` connected to `203.0.113.186`, port 443.
R2. `deposito` uploaded a file.
R3. `barniz` uploaded a file.
R4. `barniz` opened the page `/cuenta` on `fuelles.example`.
R5. `embalaje` uploaded a file.
R6. `embalaje` connected to `198.51.100.96`, port 443.
```

```text
$ python3 registros.py mostrar trabajo/ronda/flujos.csv
id    inicio         fin            origen         puerto_origen  destino        puerto_destino  protocolo  paquetes  bytes
F101  17:12:01.603Z  17:12:40.796Z  10.12.1.85     59420          10.12.2.20     3128            tcp        1188      1746432
F102  17:12:01.623Z  17:12:40.794Z  10.12.2.20     3128           10.12.1.85     59420           tcp        600       36423
F103  17:12:01.663Z  17:12:40.736Z  10.12.2.20     45813          192.0.2.35     443             tcp        1188      1746432
F104  17:12:01.683Z  17:12:40.734Z  192.0.2.35     443            10.12.2.20     45813           tcp        600       36423
F105  17:15:55.796Z  17:16:17.668Z  10.12.1.57     50158          198.51.100.96  443             tcp        3250      4842489
F106  17:15:55.816Z  17:16:17.666Z  198.51.100.96  443            10.12.1.57     50158           tcp        1639      89766
F107  17:20:59.668Z  17:21:21.342Z  10.12.1.87     47355          203.0.113.186  443             tcp        1618      2406717
F108  17:20:59.688Z  17:21:21.340Z  203.0.113.186  443            10.12.1.87     47355           tcp        816       49196
```

```text
$ python3 registros.py mostrar trabajo/ronda/dns.csv
id    hora           cliente     nombre             tipo  resultado  respuestas
D101  17:12:01.643Z  10.12.2.20  fuelles.example    A     NOERROR    192.0.2.35
D102  17:20:59.623Z  10.12.1.87  botoneras.example  A     NOERROR    203.0.113.186
```

```text
$ python3 registros.py mostrar trabajo/ronda/tls.csv
id    hora           origen      puerto_origen  destino        puerto_destino  version  server_name        ech  established  subject
T101  17:12:01.713Z  10.12.2.20  45813          192.0.2.35     443             TLSv13   fuelles.example    no   si           -
T102  17:15:55.851Z  10.12.1.57  50158          198.51.100.96  443             TLSv13   entrada.example    si   si           -
T103  17:20:59.723Z  10.12.1.87  47355          203.0.113.186  443             TLSv13   botoneras.example  no   si           -
```

```text
$ python3 registros.py mostrar trabajo/ronda/proxy.csv
id    hora_fin       cliente     cuenta  metodo   pedido               resultado  bytes_subida  bytes_bajada
X101  17:12:40.796Z  10.12.1.85  nelida  CONNECT  fuelles.example:443  200        1684656       5223
```

```text
$ python3 registros.py mostrar trabajo/ronda/equipo.csv
id    hora           equipo    programa  cuenta  evento            detalle
E101  17:15:55.706Z  embalaje  copiador  copias  subida-iniciada   archivo=facturas-10.zip bytes=4663850 destino=envios.example
E102  17:16:17.658Z  embalaje  copiador  copias  subida-terminada  archivo=facturas-10.zip bytes=4663850 destino=envios.example respuesta=201
```
