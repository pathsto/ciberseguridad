---
original: c06f9b159941
---
# A realm for two services

The practice adds up to 180 minutes in eight parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 to 7: the class’s texts, the lab’s README and the linked pages. It’s for looking up how something is used, not for being given the result. In part 8, **no help**. Everything is free and needs no accounts.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn’t.

**Choose a route** and note it down:

- **On your virtual machine with Debian 13:** you do everything.
- **Without installing anything:** you read the same programs, write the same predictions and use the saved output at the end. Next to each result write “read”, not “ran”.

Don’t open the saved output before writing your prediction. The realm is a test one: it lives in a folder of yours, it listens only on `127.0.0.1`, the address a machine uses to talk to itself, and nobody reaches it from outside.

The programs and their output are in Spanish. `ENTRA` means “gets in” and `RECHAZADO`, “refused”. In your table, `corta` is “it’s cut” and `sigue` is “it goes on working”.

## 1. Build the realm (25 min)

1. On the virtual machine, get the lab: download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Use `cd` to go into `tramos/seguridad-sistemas/labs/12-un-reino-de-prueba`. To confirm, `ls` has to show `crear.sh`.
2. Install the programs. They’re two commands, one per line:

   ```sh
   sudo env DEBIAN_FRONTEND=noninteractive apt install krb5-kdc krb5-admin-server krb5-user python3-gssapi
   sudo systemctl disable --now krb5-kdc krb5-admin-server
   ```

   The first installs the KDC, the administration tool, the person’s programs and a Python library. `DEBIAN_FRONTEND=noninteractive` avoids the questions about a realm you aren’t going to use. The packages bring two system services, and the second command turns them off: the lab starts its own KDC with your user. If during the installation you see that those services couldn’t start, it doesn’t matter: they have no realm.
3. Run `bash crear.sh`. Without `sudo`. It builds the realm `MAREAS.EXAMPLE` in the `trabajo/` folder, with two people, Celia and Omar, and two services, `planillas` and `boyas`. It shows the practice passwords.
4. Check that the KDC listens only for this machine: `ss -lntu` shows the open ports. Look for the lines with `7088`. What address do they have in front?
5. Prepare the terminal for Celia: `source entorno.sh celia`. `source` loads some variables that tell the Kerberos programs to use this realm. It has to be repeated in each new terminal.
6. Look at who exists: `kadmin.local list_principals`. Find the two people and the two services. Then `klist -k trabajo/servicios/planillas/keytab`: it shows whose key is stored and its version number, **KVNO**. It doesn’t show the key.

If something fails, look at “If something fails” in the README. If it doesn’t work out in 15 minutes, move to the route without installing: you learn the same.

Without installing: read `crear.sh` and **output A**. Which line of the configuration decides that nobody gets in from outside?

**To pick up later:** the realm stays in `trabajo/`. If you restart the machine, run `bash kdc.sh arrancar` and `source entorno.sh celia` again.

## 2. A reading in English (20 min)

Open [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html) and read §1.1, “The Kerberos Protocol”. It calls the person with their computer the *client* and the service the *application server*, and it splits the KDC into two counters: the one that checks the person (*AS*) and the one that issues tickets to whoever already has one (*TGS*). Answer:

1. What does the first paragraph say Kerberos does **not** rely on? Name two things.
2. Which two things make up the credentials the person receives?
3. Which key encrypts the ticket that is sent to the service?
4. If someone copies a ticket as it goes by, what are they missing in order to use it?
5. Which part of a connection is verified, if the program doesn’t protect what follows?

**To pick up later:** save your answers.

## 3. Two tickets (20 min)

1. `klist` shows the stored tickets. Predict what it says now and run it.
2. Ask for the initial ticket: `kinit celia`, with the password `crear.sh` showed (it’s in `trabajo/contrasenas.txt`). Nothing is shown while you type it: that’s how it works. If it goes well, it answers nothing.
3. `klist` again. `krbtgt/MAREAS.EXAMPLE` is the initial ticket. Note down `Expires`: the date goes month/day/year.
4. **Predict:** you’re going to ask for the `planillas` ticket. How many lines will `klist` show afterwards? Will it ask you for the password? When will the new one expire?
5. Ask for it with `kvno planillas/faro.example`. `kvno` asks for a service’s ticket and gives the version number of the key it’s encrypted with. Compare that number with the one in the keytab from part 1. Then run `klist`.
6. Look at what the KDC noted: `bash kdc.sh registro` summarises the requests, one per line. `AS_REQ` is a request to the first counter and `TGS_REQ`, to the second. `ISSUE` means “issued”. `NEEDED_PREAUTH` is the KDC asking for proof that you know the password: it appears in every `kinit` and isn’t an error.
7. Start the drawing of the **sequence of requests**: three columns, the person with their computer, the KDC and the service. One arrow for each request and each answer you saw.

Without installing: **output B**.

**To pick up later:** save the drawing.

## 4. The service checks (20 min)

`pedir.py` plays the person’s program: it builds a request to get in and leaves it in a file. `servicio.py` plays the service: it reads that file, its keytab and its list `permitidos.txt`. In real life the request travels over the network; with a file it can be looked at.

1. Open `servicio.py` and look for the files it reads. Does any of them have Celia’s password?
2. **Predict** whether the KDC’s log will have more lines after the next two commands. Run `python3 pedir.py planillas && python3 servicio.py planillas`. `&&` runs the second straight away, if the first went well. It’s best to always do it this way: a request more than 30 seconds old is refused as stale. Then look at `bash kdc.sh registro` again.
3. Repeat both and, straight away, run `python3 servicio.py planillas` once more, with the same request. What does it answer? Which piece of data in the request lets it notice?
4. **With the KDC off.** Run `bash kdc.sh apagar`. Predict the three results and then try them:

   | Command | Prediction | Result |
   | --- | --- | --- |
   | `python3 pedir.py planillas && python3 servicio.py planillas` | | |
   | `python3 pedir.py boyas` | | |
   | `kinit celia` | | |

   Turn it back on with `bash kdc.sh arrancar`. If `kinit` deleted something, `klist` shows it: Celia has to still have her two tickets. If they aren’t there, run `kinit celia` and `kvno planillas/faro.example`.
5. Add the arrows to the drawing. Which ones don’t go through the KDC?

Without installing: read the two programs and **output C**.

**To pick up later:** save the table and the drawing. Tickets last eight hours: if you come back another day, start with `kinit celia` and `kvno planillas/faro.example`.

## 5. The removal (30 min)

Celia leaves the station. She has an initial ticket and one for `planillas`. She does **not** have the `boyas` one yet: look at `klist`. If it’s there, run `kdestroy`, which deletes the stored tickets, and ask for the first two again.

1. In `trabajo/respuestas.txt` there’s a table with eleven lines. **Before testing**, copy the first six into your notebook and write your prediction for each one: `corta` or `sigue`.
2. Do the removal:

   ```sh
   kadmin.local modify_principal -allow_tix celia
   kadmin.local get_principal celia
   ```

   The first answers nothing if it goes well. The second shows the account: look for `DISALLOW_ALL_TIX` under `Attributes`.
3. Test the three cases **separately** and in this order. Note down each one’s message:
   - The `planillas` ticket she already had: `python3 pedir.py planillas && python3 servicio.py planillas`.
   - The one for another service, with the initial ticket she already had: `python3 pedir.py boyas && python3 servicio.py boyas`.
   - A new initial ticket: `kinit celia`.
4. Look for the three in the log: `bash kdc.sh registro`. Which one left no line? Why?
5. **Until when.** Eight-hour tickets are long to wait for. Repeat with a one-minute one. `+allow_tix` undoes the removal and `-l` asks for a duration. Run them one at a time; `kinit` asks you for the password:

   ```sh
   kadmin.local modify_principal +allow_tix celia
   kinit -l 1m celia
   kvno planillas/faro.example
   kadmin.local modify_principal -allow_tix celia
   ```

   Straight away, test `planillas` once, run `kvno boyas/faro.example` and look at `klist`. At what time does the `boyas` one expire, which you asked for later? If one of them answers “Ticket expired”, the minute ran out: repeat the four commands.
6. Wait until the `Expires` time has passed. Predict and repeat the three tests from step 3. This realm tolerates a 30-second difference between clocks, instead of the usual five minutes. If you look at the log, there may be some `AS_REQ` you didn’t ask for: close to expiry, the library `pedir.py` uses tries to get an initial ticket on its own.
7. Fill in the first six lines of `trabajo/respuestas.txt` with what you **observed**. `nano trabajo/respuestas.txt` edits it; Ctrl+O and Enter save, Ctrl+X exits.

Notice who answers in step 6: the person’s program, which doesn’t even send an expired ticket. This test doesn’t show what the service would do if it received one.

Without installing: **output D**.

**To pick up later:** save the table with the predictions and the results.

## 6. Cut before it expires (25 min)

1. Undo the removal, `kadmin.local modify_principal +allow_tix celia`, and ask for new tickets: `kinit celia` and `kvno planillas/faro.example`.
2. **Through the list.** Open `trabajo/servicios/planillas/permitidos.txt` with `nano` and delete Celia’s line. Predict and test `planillas` and `boyas`, with `pedir.py` and `servicio.py`. Look at the two lines `planillas` gives: what did it check and what did it refuse? Put the line back: `celia@MAREAS.EXAMPLE`.
3. **Through the key.** Prepare Omar too, in another terminal, inside the same folder: `source entorno.sh omar`, `kinit omar` and `python3 pedir.py planillas && python3 servicio.py planillas`. He gets in. Now, in Celia’s terminal, give the service a new key:

   ```sh
   kadmin.local ktadd -k trabajo/servicios/planillas/keytab planillas/faro.example
   klist -k trabajo/servicios/planillas/keytab
   ```

   `ktadd` creates a new key in the KDC and adds it to the keytab. How many versions are there? Predict and test `planillas` with Celia’s tickets, without asking for others.
4. Take the old one out, predict for Celia and for Omar, and test in both terminals. One at a time: the two use the same request file.

   ```sh
   kadmin.local ktremove -k trabajo/servicios/planillas/keytab planillas/faro.example old
   ```

5. What does Omar have to do to get in again? Try it.
6. Fill in the five missing lines of `trabajo/respuestas.txt` and run `bash check.sh`. It builds **another** realm, makes each change, measures what happens and compares it with your table. It takes a little over a minute. It marks what doesn’t match with `REVISAR`, “review”: do that test again and read the message.

Without installing: **output E**, and compare your table with the solution.

When you finish, `bash kdc.sh apagar` turns the KDC off. To delete everything: `rm -r trabajo`.

**To pick up later:** save the complete table.

## 7. The same drawing in Active Directory (15 min)

In [Kerberos authentication overview](https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview), by Microsoft, read the section “How Kerberos authentication works”.

1. Copy your drawing and give each piece the name it has in Active Directory. Use this list: domain, domain controller, AD DS database, SPN (*service principal name*), disabled account, TGT.

   | In the lab | In Active Directory |
   | --- | --- |
   | The realm `MAREAS.EXAMPLE` | |
   | The KDC, on `127.0.0.1:7088` | |
   | The database in `trabajo/kdc/` | |
   | `planillas/faro.example` | |
   | `krbtgt/MAREAS.EXAMPLE` in `klist` | |
   | `-allow_tix celia` | |

2. One piece of Active Directory isn’t in your lab: the one that answers which groups Celia is in. Which is it, and what did you use in its place?
3. Mark the line of your table from part 5 that you would **not** carry over to Active Directory without testing it. Reading 3 says why.

**To pick up later:** save the diagram.

## 8. The stained-glass workshop (25 min)

On paper and with **no help**. Fictional case.

A stained-glass workshop has an MIT Kerberos realm. Tickets last ten hours, aren’t renewed and the clock tolerance is five minutes. `hornos` looks at the ticket and its list on every request. `bocetos` looks at the ticket and its list **only when opening a session**. Everything is from 15 October 2026.

| | Record |
| --- | --- |
| A | 08:02, KDC: `AS_REQ` … `ISSUE`, `raul` for `krbtgt/VITRALES.EXAMPLE` |
| B | 08:05, KDC: `TGS_REQ` … `ISSUE`, `raul` for `hornos` |
| C | 11:30, administration: `modify_principal -allow_tix raul` |
| D | 11:41, KDC: `AS_REQ` … `CLIENT LOCKED OUT`, `raul` |
| E | 12:10, KDC: `TGS_REQ` … `ISSUE`, `raul` for `bocetos` |
| F | 12:11, `bocetos`: it’s `raul`, he’s on my list, session open |
| G | 12:20, `raul` is taken off the `hornos` list. 12:25, `hornos`: it’s `raul`, he’s not on my list, refused |
| H | 18:30, `bocetos`: the 12:11 session is still open and has just saved a change |

This is the report going round:

1. “The 11:30 change never took effect: at 12:10 the KDC was still issuing a ticket.”
2. “Getting the 12:10 ticket meant typing Raúl’s password again.”
3. “At 12:25, `hornos` checked that the request was from `raul` and refused it anyway.”
4. “At 18:30 the `bocetos` session couldn’t still be open: the tickets expired at 18:02.”
5. “Raúl got into `bocetos` to take designs away.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if one contradicts it, **unsupported** if none shows or contradicts it;
- at what time the `bocetos` ticket expires and why;
- what had to be done at 11:30, besides what was done, so that Raúl couldn’t use either of the two services from that moment;
- how you’d check each of those measures;
- what you can’t know with these records.

**To pick up later:** save your verdict before opening the solution.

## Saved output for the route without installing

This is real output from this lab. `probar.sh` ran it on 23 December 2026 in the repository’s automated check, on GitHub: a Debian 13 container, an ordinary user, MIT Kerberos 1.21.3 and no network. It wasn’t run on a virtual machine. We shortened the folder’s path. Times are UTC, and many steps fall in the same second because a program did them. In your realm the passwords, the times and the sizes change.

**Output A.** Creating the realm:

```text
$ bash crear.sh
El KDC corre y escucha solo en 127.0.0.1:7088.
Reino MAREAS.EXAMPLE listo. Contraseñas de práctica, en trabajo/contrasenas.txt:
celia  bajamar-949567
omar   bajamar-62192d
```

The ports, the list of principals and the `planillas` keytab:

```text
$ ss -lntu
Netid State  Recv-Q Send-Q Local Address:Port Peer Address:Port
udp   UNCONN 0      0          127.0.0.1:7088      0.0.0.0:*
tcp   LISTEN 0      5          127.0.0.1:7088      0.0.0.0:*
$ kadmin.local list_principals
K/M@MAREAS.EXAMPLE
boyas/faro.example@MAREAS.EXAMPLE
celia@MAREAS.EXAMPLE
kadmin/admin@MAREAS.EXAMPLE
kadmin/changepw@MAREAS.EXAMPLE
krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
omar@MAREAS.EXAMPLE
planillas/faro.example@MAREAS.EXAMPLE
$ klist -k trabajo/servicios/planillas/keytab
Keytab name: FILE:trabajo/servicios/planillas/keytab
KVNO Principal
---- --------------------------------------------------------------------------
   2 planillas/faro.example@MAREAS.EXAMPLE
```

**Output B.** Before asking for anything:

```text
$ klist
klist: No credentials cache found (filename: trabajo/tickets/celia)
```

The initial ticket and the `planillas` one:

```text
$ kinit celia
Password for celia@MAREAS.EXAMPLE:
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
$ kvno planillas/faro.example
planillas/faro.example@MAREAS.EXAMPLE: kvno = 2
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
```

The log. In this run, before the good `kinit` there was one with the password mistyped on purpose: it’s the first two lines.

```text
$ bash kdc.sh registro
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ PREAUTH_FAILED: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ ISSUE: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 TGS_REQ ISSUE: celia@MAREAS.EXAMPLE for planillas/faro.example@MAREAS.EXAMPLE
```

**Output C.** A request, and the same request again:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 servicio.py planillas
planillas: RECHAZADO. No pude comprobar quién es: Request is a replay
```

The log had 5 lines of requests before these commands and 5 after. With the KDC off:

```text
$ bash kdc.sh apagar
El KDC está apagado.
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py boyas
No se pudo armar el pedido: Cannot contact any KDC for realm 'MAREAS.EXAMPLE'
$ kinit celia
kinit: Cannot contact any KDC for realm 'MAREAS.EXAMPLE' while getting initial credentials
$ bash kdc.sh arrancar
El KDC corre y escucha solo en 127.0.0.1:7088.
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
```

**Output D.** The removal:

```text
$ kadmin.local modify_principal -allow_tix celia
$ kadmin.local get_principal celia
Principal: celia@MAREAS.EXAMPLE
Expiration date: [never]
Last password change: Wed Dec 23 21:11:46 UTC 2026
Password expiration date: [never]
Maximum ticket life: 0 days 08:00:00
Maximum renewable life: 0 days 00:00:00
Last modified: Wed Dec 23 21:11:47 UTC 2026 (celia/admin@MAREAS.EXAMPLE)
Last successful authentication: Wed Dec 23 21:11:47 UTC 2026
Last failed authentication: Wed Dec 23 21:11:47 UTC 2026
Failed password attempts: 0
Number of keys: 1
Key: vno 1, aes256-cts-hmac-sha384-192
MKey: vno 1
Attributes: DISALLOW_ALL_TIX REQUIRES_PRE_AUTH
Policy: [none]
```

The three tests, with the eight-hour tickets:

```text
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py boyas
Pedido para boyas, con los tickets de celia: trabajo/pedido-boyas.bin, 825 bytes.
$ python3 servicio.py boyas
boyas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
boyas: ENTRA. Está en mi lista.
$ kinit celia
kinit: Client's credentials have been revoked while getting initial credentials
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:47  12/24/26 05:11:47  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  planillas/faro.example@MAREAS.EXAMPLE
12/23/26 21:11:47  12/24/26 05:11:47  boyas/faro.example@MAREAS.EXAMPLE
```

The log, from the beginning:

```text
$ bash kdc.sh registro
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ PREAUTH_FAILED: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ NEEDED_PREAUTH: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 AS_REQ ISSUE: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
21:11:47 TGS_REQ ISSUE: celia@MAREAS.EXAMPLE for planillas/faro.example@MAREAS.EXAMPLE
21:11:47 TGS_REQ ISSUE: celia@MAREAS.EXAMPLE for boyas/faro.example@MAREAS.EXAMPLE
21:11:47 AS_REQ CLIENT LOCKED OUT: celia@MAREAS.EXAMPLE for krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
```

With one-minute tickets:

```text
$ kadmin.local modify_principal +allow_tix celia
$ kinit -l 1m celia
Password for celia@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:50  12/23/26 21:12:50  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:50  12/23/26 21:12:50  planillas/faro.example@MAREAS.EXAMPLE
$ kadmin.local modify_principal -allow_tix celia
```

About twenty seconds later, not yet expired:

```text
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py boyas
Pedido para boyas, con los tickets de celia: trabajo/pedido-boyas.bin, 844 bytes.
$ python3 servicio.py boyas
boyas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
boyas: ENTRA. Está en mi lista.
$ klist
Ticket cache: FILE:trabajo/tickets/celia
Default principal: celia@MAREAS.EXAMPLE

Valid starting     Expires            Service principal
12/23/26 21:11:50  12/23/26 21:12:50  krbtgt/MAREAS.EXAMPLE@MAREAS.EXAMPLE
12/23/26 21:11:50  12/23/26 21:12:50  planillas/faro.example@MAREAS.EXAMPLE
12/23/26 21:12:10  12/23/26 21:12:50  boyas/faro.example@MAREAS.EXAMPLE
```

This request was built five seconds before the expiry time:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
```

And this happened from four seconds after that time. The first command is the service, reading the previous request; the others are new requests:

```text
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
$ python3 pedir.py planillas
No se pudo armar el pedido: Ticket expired
$ python3 pedir.py boyas
No se pudo armar el pedido: Ticket expired
$ kinit celia
kinit: Client's credentials have been revoked while getting initial credentials
```

**Output E.** Removal undone and new tickets:

```text
$ kadmin.local modify_principal +allow_tix celia
$ kinit celia
Password for celia@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

Without Celia on the `planillas` list:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: RECHAZADO. celia@MAREAS.EXAMPLE no está en mi lista.
$ python3 pedir.py boyas
Pedido para boyas, con los tickets de celia: trabajo/pedido-boyas.bin, 825 bytes.
$ python3 servicio.py boyas
boyas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
boyas: ENTRA. Está en mi lista.
```

Celia back on the list. In Omar’s terminal:

```text
$ kinit omar
Password for omar@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de omar: trabajo/pedido-planillas.bin, 827 bytes.
$ python3 servicio.py planillas
planillas: es omar@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

A new key for `planillas`, and Celia with the tickets from before:

```text
$ kadmin.local ktadd -k trabajo/servicios/planillas/keytab planillas/faro.example
Entry for principal planillas/faro.example with kvno 3, encryption type aes256-cts-hmac-sha384-192 added to keytab WRFILE:trabajo/servicios/planillas/keytab.
$ klist -k trabajo/servicios/planillas/keytab
Keytab name: FILE:trabajo/servicios/planillas/keytab
KVNO Principal
---- --------------------------------------------------------------------------
   2 planillas/faro.example@MAREAS.EXAMPLE
   3 planillas/faro.example@MAREAS.EXAMPLE
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: es celia@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

Without the old key, Celia:

```text
$ kadmin.local ktremove -k trabajo/servicios/planillas/keytab planillas/faro.example old
Entry for principal planillas/faro.example with kvno 2 removed from keytab WRFILE:trabajo/servicios/planillas/keytab.
$ klist -k trabajo/servicios/planillas/keytab
Keytab name: FILE:trabajo/servicios/planillas/keytab
KVNO Principal
---- --------------------------------------------------------------------------
   3 planillas/faro.example@MAREAS.EXAMPLE
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de celia: trabajo/pedido-planillas.bin, 829 bytes.
$ python3 servicio.py planillas
planillas: RECHAZADO. No pude comprobar quién es: Cannot find key for planillas/faro.example@MAREAS.EXAMPLE kvno 2 in keytab
```

And Omar:

```text
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de omar: trabajo/pedido-planillas.bin, 827 bytes.
$ python3 servicio.py planillas
planillas: RECHAZADO. No pude comprobar quién es: Cannot find key for planillas/faro.example@MAREAS.EXAMPLE kvno 2 in keytab
$ kinit omar
Password for omar@MAREAS.EXAMPLE:
$ python3 pedir.py planillas
Pedido para planillas, con los tickets de omar: trabajo/pedido-planillas.bin, 827 bytes.
$ python3 servicio.py planillas
planillas: es omar@MAREAS.EXAMPLE. Lo comprobé con mi clave.
planillas: ENTRA. Está en mi lista.
```

> **Source:** the reading in part 2 is §1.1 of [RFC 4120](https://www.rfc-editor.org/rfc/rfc4120.html), which is only linked. `kinit`, `klist` and their output, from [Ticket management](https://web.mit.edu/kerberos/krb5-latest/doc/user/tkt_mgmt.html); [`kvno`](https://web.mit.edu/kerberos/krb5-latest/doc/user/user_commands/kvno.html); `modify_principal`, `ktadd` and `ktremove`, from [kadmin](https://web.mit.edu/kerberos/krb5-latest/doc/admin/admin_commands/kadmin_local.html); how a realm is built, from [Installing KDCs](https://web.mit.edu/kerberos/krb5-latest/doc/admin/install_kdc.html). All four from MIT Kerberos, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). Changes: commands adapted to a realm of our own and new explanations. The reading in part 7 is from Microsoft Learn and is only linked. The lab and the cases are our own.
