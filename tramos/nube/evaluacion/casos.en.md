---
original: b493948f351a
---

# Cases to validate yourself in Cloud and container security

Two cases, each with its variant. All of them are **fictional** and none comes from the classes: they mix what you saw from class 1 to class 8. No case tells you which class applies. Choosing it is part of the work.

**They are solved on paper.** You do not need to open a terminal or have a cloud account. The organizations, the people, the policies and the logs are invented, and the internet addresses are among those reserved for examples. The [README](README.md) says what we actually ran and what we did not.

**The names of buckets, files, roles, tags and policy lines are left in Spanish**, as in the classes. Each case explains the words you need.

## How to use them

1. **Answer.** Choose a case (A or B) and answer it **without notes, without searching and without help**, in writing or out loud while recording yourself. Answer the questions in order. Allow between 100 and 150 minutes to answer and about 25 to check; it is an estimate, not a limit. You can do it over two days: questions 1 and 2 on one and 3 to 6 on another. Compare only when you finish all six.
2. **Write down your confidence.** Before comparing, give each question a number from 1 (very little) to 5 (a lot).
3. **Compare and tick.** In “To compare”, first read only the data for questions 1 and 2. Stop there and write whether you were right and, where you were not, what you misread. Then read the rest and tick the [checklist](lista.md) with your own sentence next to each box.
4. **Another day, the variant.** Without looking at the earlier one, solve the variant of the same case (A2 or B2) and repeat steps 2 and 3. The rules, the requests and what is broken change: do not expect the same answer.

If a criterion stays at “not yet”, the checklist says what to review and how to go on. The [examiner](examinador.md) is optional: a text to paste into your own assistant, which gives you a practice oral with new cases and does not decide whether you passed.

Each case has six questions, one per criterion on the checklist. Anything you need that was not covered in the classes is explained in the case.

## Once, hands on

The final assessment also has a part on your computer, with the lab from class 8. You do it once, after that class, without help and offline. You need your finished `comprobar.py` (check), the one from the practice: it is what compares what was decided with what is there. Allow about 90 minutes.

1. In the lab's folder, `08-repaso-integrador`, build a new cloud. The program chooses the changes at random and does not show them to you:

   ```sh
   python3 nube.py armar evaluacion en
   ```

   It goes into `trabajo/evaluacion/`. If it tells you that folder already exists, follow what the message says.
2. **Before running anything else**, read `decisiones.md` (decisions) and answer on paper the ten requests in `pedidos.csv`: the result and the line that decides. Then fill in the file with what you wrote.
3. Compare, with the cloud untouched: `python3 nube.py pedidos evaluacion`. For each difference, write which line you misread. Do not change your sheet.
4. Look for the changes: `python3 trabajo/comprobar.py evaluacion`. For each difference, look for its request in `pedidos-de-cambio.md` (change requests) and decide whether it goes back or stays. Correct the files in `nube/`, or `decidido.json` if the change stays, and run **everything** again.
5. Write three sentences about that case: something that is up to the provider and how you would ask for it; something the log shows, with its event and its field; and something it does not let you claim, with the missing fact.
6. Only then open the list of changes, `python3 nube.py respuesta evaluacion`, and check how you left it: `python3 revisar.py nube evaluacion`. Write down what you found, what slipped past you and whether a row was missing or you misread a request.

If `comprobar.py` stops with an error, that is not part of the test: finish the practice of class 8 and come back. If something slips past you, correct it and repeat on another day with a new cloud.

This part is marked by the program. It has no checklist and adds no condition to the [rule](README.md).

## What holds for all four cases

- **The cloud.** Each organization has a single AWS account and keeps its files in S3. The tables contain **all** the policies you need for the requests. They leave out the permissions people use to administer the account, and their absence is not a difference.
- **The policies.** “Placed on” says whether the line is on an identity or on a bucket. Only those on a bucket say who they name. `read` is `s3:GetObject`, `save` is `s3:PutObject` and `delete` is `s3:DeleteObject`. “Tag `x`” is `s3:ExistingObjectTag/x`.
- **The names.** Each bucket is named by its last part: at the clog factory, `catalogo` is `zuecos-ejemplo-catalogo`. If a line uses a wildcard in that part, the name is given in full.
- **The access list** of each file names only the account itself, unless the case says otherwise.
- **The block** is the account's *Block Public Access*, with its four options together: on or off.
- **The evaluator** gives four results: allowed, it is forbidden, there is no permission and I can't evaluate this. It reads `Effect`, `Principal`, `Action`, `Resource` and `Condition` with `StringEquals`, `StringLike` and `StringNotEquals`. It reads in full the policies that touch the request: if one of them contains anything else, it answers “I can't evaluate this” and says what stopped it.
- **The log** has every request that changes something, in the configuration or in the files, accepted or rejected. As for reads, it has the ones the case says. If `errorCode` is empty, the request was carried out. Times are in UTC.
- **The verdicts.** “The log shows it” also applies to an absence, if that request would have been logged and you have the complete log for that period. The other two are “the log contradicts it” and “it can't be known from this”.
- **The containers** run with Docker as it comes: as root on the machine, and without separating the container's accounts from the machine's. Fields that are not in the JSON change nothing.

---

## Case A · The clog factory

At a clog factory work Telma, who runs it, and Nicanor, who looks after the systems. A site shows the catalogue and takes orders. An AI agent answers enquiries. Today is 5 May 2027.

**Words:** `catalogo`, catalogue; `pedidos`, orders; `nuevos`, new; `copias`, backups; `vidriera`, shop window; `consultas`, enquiries; `resguardo`, safekeeping; `estado`, status; `a-la-venta`, for sale; `a-la-espera`, on hold.

**What was decided**, written in March:

| | Decision |
|---|---|
| **D1** | From outside, only what is in `catalogo` with the tag `estado` set to `a-la-venta` can be read. That is why the block is off |
| **D2** | `role/vidriera`, the site, reads `catalogo` and saves in `pedidos/nuevos/`. It does not read orders. Its credential lasts 60 minutes |
| **D3** | `role/consultas`, the agent, reads the same as anyone and changes nothing |
| **D4** | `role/resguardo`, the backup program, reads `pedidos` and saves in `copias` |
| **D5** | Telma and Nicanor take `role/administra`, which can do everything except delete orders: nobody does that |
| **D6** | `role/publicar` uploads product sheets to `catalogo`. Only a job on the `main` branch of `zuecos-ejemplo/web` receives it |
| **D7** | The log records the reads of `pedidos` |

**Today's policies:**

| Line | Placed on | Says |
|---|---|---|
| `LeerCatalogo` | `role/vidriera` | `Allow`, read, `catalogo/*` |
| `GuardarPedido` | `role/vidriera` | `Allow`, save, `pedidos/nuevos/*` |
| `Contestar` | `role/consultas` | `Allow`, read, `catalogo/*`, if `StringLike` tag `estado`: `a-la-*` |
| `GuardarCopia` | `role/resguardo` | `Allow`, save, `copias/*` |
| `SubirFicha` | `role/publicar` | `Allow`, save, `catalogo/*` |
| `Todo` | `role/administra` | `Allow`, `s3:*`, `*` |
| `ALaVenta` | Bucket `catalogo` | `Allow`, `"*"`, read, all its files, if `StringEquals` tag `estado`: `a-la-venta` |
| `CopiarPedidos` | Bucket `pedidos` | `Allow`, `role/resguardo`, read, all its files |
| `NoBorrar` | Bucket `pedidos` | `Deny`, `"*"`, delete, all its files |

**Some files:**

| File | Tag `estado` | Something else |
|---|---|---|
| `catalogo/abedul.jpg` | `a-la-venta` | |
| `catalogo/alerce.jpg` | `a-la-espera` | A model that has not been announced yet |
| `catalogo/notas.txt` | It has none | Suppliers' phone numbers |
| `pedidos/nuevos/311.json` | It has none | |
| `pedidos/2027-04.csv` | It has none | Its access list gives `READ` to `AllUsers` |

1. **Decide the requests.** (a) For each one, write the result and the line or the list that decides it:

   | No. | Who | What they ask for |
   |---|---|---|
   | 1 | No account | Read `catalogo/abedul.jpg` |
   | 2 | No account | Read `catalogo/alerce.jpg` |
   | 3 | `role/consultas` | Read `catalogo/alerce.jpg` |
   | 4 | `role/consultas` | Read `catalogo/notas.txt` |
   | 5 | `role/vidriera` | Read `pedidos/nuevos/311.json`, which it saved itself |
   | 6 | `role/administra` | Delete `pedidos/nuevos/311.json` |
   | 7 | `role/resguardo` | Read `pedidos/nuevos/311.json` |
   | 8 | No account | Read `pedidos/2027-04.csv` |

   (b) Numbers 5 and 6 are rejected today. If tomorrow those two identities are given an `Allow` for exactly that, what happens with each one?

**What else there is today.** The credential of `role/vidriera` lasts 480 minutes. `role/publicar` is handed over if `StringLike` `sub`: `repo:zuecos-ejemplo/web:*`; that repository uses the old format of `sub`. The log records no reads from any bucket. These are **all** the change requests since March:

- **C-1.** Let the credential of `role/vidriera` last 480 minutes, for the season's upload. Until 30 June 2027. **Approved.**
- **C-2.** Let `role/publicar` be used from a pull request, to try out product sheets. **Under review.**
- **C-3.** Let `role/consultas` add tags (`s3:PutObjectTagging`) in `catalogo`, to sort the photos. **Waiting for your answer.**

2. **Go back to what was decided.** (a) Name each difference between what was decided and what is there. For each one, say whether it goes back or stays, and why. (b) Answer C-3: what would happen with `notas.txt`? (c) In what order do you make the fixes? Say, at each place, who reaches what because of it. (d) **Before comparing, predict:** with everything fixed, which of the eight requests change their result, and to what? (e) After fixing, the command says “0 different, 0 unchecked”. What did you run again, and what does that result not tell you?

**The container.** The site runs on a virtual machine. It reads `/srv/zuecos/web`, keeps temporary things in `/tmp`, and the most memory it has been measured using is 170 MB. Nicanor mounted `/etc` in it “so that the time comes out right”:

```json
{
  "Name": "vidriera",
  "User": "10001:10001",
  "Binds": ["/srv/zuecos/web:/web:ro", "/etc:/maquina/etc"],
  "NetworkMode": "bridge",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": ["ALL"],
  "SecurityOpt": ["no-new-privileges", "seccomp=unconfined"],
  "ReadonlyRootfs": true,
  "Tmpfs": {"/tmp": "size=64m"},
  "Memory": 0,
  "PidsLimit": 100
}
```

Nicanor says: “With `ReadonlyRootfs` set to `true`, the program can't change anything in `/etc`”.

3. **The container and an agent's code.** (a) Which limits were lost? For each one, say what comes within reach and which option you change. (b) Is what Nicanor says true? (c) An agent wrote `medidas` (measurements), a program that works out sizes. Nobody read its code. They want to run it on the same machine, in a container with just enough, and with the payroll folder mounted “in case it is needed”. Is that container enough? What does another kind of separation fix, and what does it not?

**The log for 4 May.** It is complete. Reads of `pedidos` were being recorded at the start of the day; those of `catalogo` were not. The credential of `role/administra` is valid for twelve hours, and whoever takes the role chooses the session name (`turno`, shift):

| Time | Who | From | Request | `errorCode` |
|---|---|---|---|---|
| 07:55:10 | `user/telma` | 203.0.113.20 | `AssumeRole`: role `administra`, session `turno` | |
| 08:12:05 | `assumed-role/administra/turno` | 203.0.113.20 | `PutEventSelectors`: stop recording the reads of `pedidos` | |
| 09:58:40 | `user/nicanor` | 203.0.113.20 | `AssumeRole`: role `administra`, session `turno` | |
| 10:05:33 | `assumed-role/administra/turno` | 203.0.113.20 | `PutObjectAcl` on `pedidos/2027-04.csv`: `READ` for `AllUsers` | |
| 10:31:18 | `assumed-role/consultas/asistente` | 198.51.100.24 | `PutObject`: save `catalogo/oferta.html` | `AccessDenied` |

4. **The log.** Give each sentence a verdict, with the event and the field that show or contradict it, or with the missing fact. Rewrite the ones that do not hold:

   1) “The agent saved `oferta.html` in the catalogue at 10:31:18.”
   2) “At 10:05:33, the list of `2027-04.csv` began giving read access to `AllUsers`.”
   3) “Nicanor requested that change.”
   4) “Nobody from outside read `2027-04.csv` that day: no read appears.”
   5) “From 08:12:05 on, the log recorded nothing else.”

**The contract says this, and nothing more on these subjects:** the provider maintains the machines and the systems where it keeps the files; the customer decides who has access to them. The virtual machine is delivered with no administration. An external auditor reviews the data centers every year; the latest report covers 2026.

5. **The provider.** (a) For each task, say whose it is, whether it is checked or asked for, with what evidence, and something that evidence does not show. If a fact is missing, write the question you would ask: 1) installing the updates of the virtual machine's operating system; 2) destroying a disk that breaks; 3) making sure nobody from outside can reach `2027-04.csv`; 4) having a copy of the files in another city. (b) Nicanor says: “The report shows that everything is fine today, our files included”. Answer that.
6. **Two earlier stages.** **(a)** From *System security and identity*: on a workshop computer running Debian, the service `etiquetero` (labeller) shows the labels on port 80. Its unit has these lines:

   ```ini
   [Service]
   CapabilityBoundingSet=CAP_NET_BIND_SERVICE
   ExecStart=/usr/bin/python3 /opt/zuecos/etiquetero.py
   ```

   Which account does it run as? They add `User=etiquetero` and nothing else: can it open port 80? Which line is missing, and what does the one already there do? **(b)** From *Software and web development*: each customer signs in to the site and sees their orders at `/pedidos/<numero>`. A customer asks for 312, which is someone else's, and receives a 403 with the text “That order belongs to someone else”. What does that answer tell them? What should it answer, and why is it not enough not to show them the link?

### To compare (A)

**Data for questions 1 and 2.** It came from writing these policies in files and running the evaluator from the class 8 lab.

```text
Request  Today, and what decides it          With everything fixed
1        allowed, ALaVenta                   allowed, ALaVenta
2        there is no permission              there is no permission
3        allowed, Contestar                  there is no permission
4        there is no permission              there is no permission
5        there is no permission              there is no permission
6        it is forbidden, NoBorrar           it is forbidden, NoBorrar
7        allowed, CopiarPedidos              allowed, CopiarPedidos
8        allowed, the access list            there is no permission

If the agent then sets the tag estado of notas.txt to a-la-venta:
no account, read catalogo/notas.txt          allowed, ALaVenta
```

Were you right? For each difference, write which line you misread. **Do it before reading on.**

- **Decide the requests.** **(a)** In 3, `a-la-*` compares letters: `a-la-espera` starts that way too. In 4, `StringLike` is not met if the tag is not there. In 5, saving does not give permission to read. In 6 there is an `Allow` and a `Deny`: the `Deny` wins. Number 7 is allowed by the bucket, although the policy of `role/resguardo` does not say so. Number 8 does not go through any policy: the list opens it, because the block is off. **(b)** Number 5 would go through: today nobody allows it. Number 6 would still be rejected: `NoBorrar` forbids it. Classes 2 and 5.
- **Go back to what was decided.** **(a)** There are five. The list of `2027-04.csv`: it goes back, nobody requested it. The condition of `role/publicar`: it goes back, C-2 is under review. `Contestar`: it goes back to `StringEquals` with `a-la-venta`, nobody requested it. The log: it goes back to recording the reads of `pedidos`, nobody requested it. The 480 minutes: **they stay** until 30 June, because C-1 is approved, still valid, says exactly that and does not break another decision; what changes is what was decided, with its date. **(b)** No. Besides breaking D3, it brings two pieces together: `ALaVenta` shows anyone whatever has a certain tag, and the agent would be the one deciding what has it. If it puts it on `notas.txt`, the phone numbers are in full view of everyone. **(c)** First the list: today anyone can read April's orders. Then `role/publicar`: with a change nobody accepted, someone can write in the catalogue. Then `Contestar`: the agent reads, and can tell, what has not been announced. The log opens nothing by itself; it can go last, or second, so that whatever happens while you fix the rest is written down. Another order is valid with its reason, if what is open to anyone goes first. **(d)** Numbers 3 and 8 change. **(e)** Every row, including the ones that were already right: a fix can break something else. The result says nothing about what has no row, about whether anyone read the orders while they were open, or about what the provider does. Classes 3, 4, 5 and 8.
- **The container and an agent's code.** **(a)** Three. **The files:** the machine's `/etc` is mounted, and without `:ro`. The program reads whatever configuration its account can read, and changes whatever that account can change. The mount is removed: seeing the time does not need it. **The system call filter:** `seccomp=unconfined` turns it off and lets the program ask more things of the kernel, which is shared. That option is removed. **The memory:** at 0 there is no cap, and it can leave the other programs without memory. One is set above the 170 MB measured, with some margin. The account, the network and the capabilities are fine. **(b)** No. `ReadonlyRootfs` guards the image's files, and `/etc` is a mount. What stops it today, in part, is that the program runs with account 10001 and not as root. **(c)** It is not enough. It is code nobody read, and a container shares the kernel with the machine: a microVM, with its own kernel, is a better fit. That does not protect the payroll folder: if it is given to the program, the program reads it all the same. You fix that by not mounting it. Class 6.
- **The log.** **1)** The log contradicts it: the event at 10:31:18 has `errorCode: AccessDenied`. It asked, and nothing was saved. **2)** The log shows it: the `PutObjectAcl` at 10:05:33, with its request and no `errorCode`. **3)** It can't be known. The event says `administra/turno`, and at that time there were two sessions with that name: one from `user/telma` and another from `user/nicanor`, from the same address. Each person would need to use their own session name. **4)** It can't be known. Reads of `pedidos` stopped being recorded at 08:12:05, and the file was opened afterwards. “It was open from 10:05:33, and we don't know whether anyone read it.” **5)** The three events that follow contradict it. What it stopped recording are the reads of `pedidos`. Class 7.
- **The provider.** **(a)** **1)** The factory's: the machine is delivered with no administration. It is checked by looking at which updates are missing; that does not show whether anyone took advantage of one earlier. **2)** The provider's. It is asked for, and a written answer arrives; it shows what the provider states, not the disk. **3)** The factory's. It is checked: the list, the policy and the block, and opening the address with no session; that does not show whether anyone downloaded it earlier. **4)** A fact is missing. “Does what we contracted include a copy in another city? Where does it say so?” Until they answer, it is not taken as done. **(b)** The report covers 2026, not today. And it is about the data centers: who reads the files is decided by the factory, and today one is open. Class 1.
- **Two earlier stages.** **(a)** Today it runs as root, because it does not say `User=`. With `User=etiquetero` it can't open 80: ports below 1024 need a capability. `AmbientCapabilities=CAP_NET_BIND_SERVICE` is missing, which gives it that. The line already there sets a ceiling and gives nothing. Using a high port, such as 8080, is also valid. System security and identity, class 6. **(b)** It tells them that order 312 exists. It should answer 404, with the same text as if it did not exist, because they can't see it. Not showing the link closes nothing: the request can be sent all the same, and the server decides it, every time, by looking at whose 312 is. Software and web development, class 10.

---

## Case A2 · Variant (another day) · The ocarina workshop

A workshop makes ocarinas, a kind of ceramic flute, and teaches people to play them. Ruperta, who runs it, and Zenón, who looks after the systems, work there. A site shows sheet music. An AI agent answers questions about the timetable. Today is 14 April 2027.

**Words:** `partituras`, sheet music; `alumnos`, students; `respaldo`, backup; `cartelera`, noticeboard; `preguntas`, questions; `guardia`, guard; `montaje`, set-up; `horarios`, timetables; `docentes`, teachers; `prensa`, press; `salud`, health; `egresados`, graduates; `tipo`, type; `publica`, public; `interna`, internal; `gratuita`, free of charge.

**What was decided**, written in February:

| | Decision |
|---|---|
| **D1** | Nobody from outside reads a file directly: everything goes through the site. The block is on |
| **D2** | `role/cartelera`, the site, reads from `partituras` only what has the tag `tipo` set to `publica` |
| **D3** | `role/preguntas`, the agent, reads only the folder `partituras/horarios/` and changes nothing |
| **D4** | `role/guardia`, the backup program, reads `alumnos`, except the folder `salud/`, and saves in `respaldo`. It does not delete |
| **D5** | Ruperta takes `role/direccion`, which can do everything, with two limits: it does not read `salud/`, and in `respaldo` it only saves. No identity uses long-lived keys |
| **D6** | The log records the reads of `alumnos` |

**Today's policies:**

| Line | Placed on | Says |
|---|---|---|
| `Mostrar` | `role/cartelera` | `Allow`, read, `partituras/*`, if `StringNotEquals` tag `tipo`: `interna` |
| `Horarios` | `role/preguntas` | `Allow`, read, `partituras/horarios*` |
| `LeerFichas` | `role/guardia` | `Allow`, read, `alumnos/*` |
| `LeerPartituras` | `role/guardia` | `Allow`, read, `partituras/*` |
| `GuardarRespaldo` | `role/guardia` | `Allow`, save, `respaldo/*` |
| `SubirFotos` | `user/montaje` | `Allow`, save, `partituras/fotos/*` |
| `Todo` | `role/direccion` | `Allow`, `s3:*`, `*` |
| `Prensa` | Bucket `partituras` | `Allow`, `"*"`, read, `partituras/prensa/*` |
| `SinSalud` | Bucket `alumnos` | `Deny`, `"*"`, read, `alumnos/salud/*` |
| `SoloGuardar` | Bucket `respaldo` | `Deny`, `"*"`, `NotAction`: save, all its files |

**Some files:**

| File | Tag `tipo` | Something else |
|---|---|---|
| `partituras/vals.pdf` | `publica` | |
| `partituras/borrador.pdf` | It has none | An unfinished piece |
| `partituras/horarios-docentes/abril.csv` | `interna` | Timetables and phone numbers of the people who teach |
| `partituras/prensa/contactos.pdf` | `interna` | Journalists' phone numbers |
| `alumnos/ficha-12.json` and `alumnos/salud/9.pdf` | They have none | |
| `alumnos/egresados.csv` | It has none | Its access list gives `READ` to `AllUsers` |
| `respaldo/2027-03.zip` | It has none | |

1. **Decide the requests.** (a) For each one, write the result and the line or the list that decides it, or what stops the answer:

   | No. | Who | What they ask for |
   |---|---|---|
   | 1 | No account | Read `partituras/prensa/contactos.pdf` |
   | 2 | `role/cartelera` | Read `partituras/vals.pdf` |
   | 3 | `role/cartelera` | Read `partituras/borrador.pdf` |
   | 4 | `role/preguntas` | Read `partituras/horarios-docentes/abril.csv` |
   | 5 | `role/preguntas` | Read `alumnos/ficha-12.json` |
   | 6 | `role/guardia` | Read `alumnos/salud/9.pdf` |
   | 7 | `role/direccion` | Delete `respaldo/2027-03.zip` |
   | 8 | No account | Read `alumnos/egresados.csv` |

   (b) Numbers 5 and 6 are rejected today. If tomorrow those two identities are given an `Allow` for exactly that, what happens with each one?

**What else there is today.** `user/montaje` has a long-lived access key, and used it yesterday. The block is on and the log records the reads of `alumnos`. These are **all** the change requests since February:

- **C-1.** Let `role/cartelera` also read what has `tipo` set to `gratuita`. No end date. **Approved.**
- **C-2.** A long-lived key for `user/montaje`, which uploads photos to `partituras/fotos/` from a machine that accepts nothing else. Until 31 March 2027. **Approved.**
- **C-3.** Let `role/guardia` also read `partituras`, to back it up. No end date. **Approved.**
- **C-4.** Turn off the block, so that the site can link to sheet music without going through the server. **Waiting for your answer.**

2. **Go back to what was decided.** (a) Name each difference between what was decided and what is there. For each one, say whether it goes back or stays, and why. (b) Answer C-4: if the block is turned off, which files in the table can anyone reach, and why not today? (c) In what order do you make the fixes? Say, at each place, who reaches what because of it. What do you do with the key of `user/montaje`? (d) **Before comparing, predict:** with the differences fixed and the block on, which of the eight requests change their result, and to what? (e) The command says “0 different, 1 unchecked”. Which row can it be, and what do you write in the report?

**The container.** The site runs on a virtual machine. It reads `/srv/ocarinas/afiches` (posters) and listens on port 8080. It changes nothing about the network. On the same machine, the payments program listens on `127.0.0.1` and asks for no password:

```json
{
  "Name": "cartelera",
  "User": "",
  "Binds": ["/srv/ocarinas/afiches:/afiches:ro"],
  "NetworkMode": "host",
  "Privileged": false,
  "CapAdd": ["NET_ADMIN"],
  "CapDrop": [],
  "SecurityOpt": [],
  "ReadonlyRootfs": false,
  "Tmpfs": {},
  "Memory": 402653184,
  "PidsLimit": 80
}
```

`NET_ADMIN` allows changing the network configuration. Zenón says: “`SecurityOpt` is empty, so the system call filter is off”.

3. **The container and an agent's code.** (a) Which limits were lost? For each one, say what comes within reach and which option you change. (b) Is what Zenón says true? (c) Every afternoon, an agent writes a new program that draws the next day's timetable, and runs it on that machine without anyone reading it. It was given a key that can delete `respaldo`. Is a container with just enough enough? What does another kind of separation fix, and what does it not?

**The log for 13 April.** It is complete. Reads of `alumnos` were recorded all day; those of `partituras` were not. Each question to the agent opens a session with its number (`consulta`, enquiry):

| Time | Who | From | Request | `errorCode` |
|---|---|---|---|---|
| 07:30:12 | `assumed-role/guardia/nocturna` | 198.51.100.31 | `GetObject`: read `alumnos/egresados.csv` | |
| 08:02:50 | `user/ruperta` | 203.0.113.65 | `AssumeRole`: role `direccion`, session `ruperta` | |
| 08:06:19 | `assumed-role/direccion/ruperta` | 203.0.113.65 | `PutAccountPublicAccessBlock`: turn off the block | |
| 08:21:45 | no account (`accountId: anonymous`) | 192.0.2.88 | `GetObject`: read `alumnos/egresados.csv` | |
| 08:40:02 | `assumed-role/direccion/ruperta` | 203.0.113.65 | `PutAccountPublicAccessBlock`: turn on the block | |
| 09:15:27 | `assumed-role/preguntas/consulta-118` | 198.51.100.31 | `GetObject`: read `alumnos/ficha-12.json` | `AccessDenied` |

4. **The log.** Give each sentence a verdict, with the event and the field that show or contradict it, or with the missing fact. Rewrite the ones that do not hold:

   1) “At 08:21:45, someone with no account read the list of graduates.”
   2) “While the block was off, nobody without an account read `prensa/contactos.pdf`: it does not appear.”
   3) “The agent read record 12.”
   4) “Zenón wrote enquiry 118.”
   5) “At 08:30:00, the block was on.”

**The contract says this, and nothing more on these subjects:** enrolments are kept in a ready-made spreadsheet service. The provider maintains the systems it runs on; the workshop creates and closes the accounts and decides what it writes down. An external auditor reviews the data centers every year; the latest report covers 2026.

5. **The provider.** (a) For each task, say whose it is, whether it is checked or asked for, with what evidence, and something that evidence does not show. If a fact is missing, write the question you would ask: 1) updating the systems the spreadsheet runs on; 2) closing the account of a teacher who left in March; 3) controlling who enters the data center; 4) handing over the data in a file that can be used, if the workshop leaves the service. (b) The spreadsheet's panel says “Systems: up to date”. Zenón says: “We already checked that ourselves, I looked at it today”. Answer that.
6. **Two earlier stages.** **(a)** From *System security and identity*: Ivo has to restart the service `horno` (kiln) on a Debian computer, and nothing else. Someone writes this rule, and `visudo -c` answers `parsed OK`:

   ```text
   ivo ALL=(root) /usr/bin/systemctl
   ```

   What does it let Ivo do? What does `parsed OK` mean? Write the rule with just enough and two tests: one that must go through and one that must be rejected. **(b)** From *Software and web development*: each workshop session has room for 12 people. `hay_lugar(anotadas)` (is there room, enrolled) answers whether one more can be enrolled, with `return anotadas < 12`. Someone changes it to `anotadas <= 12`. The two existing tests, with 5 and with 20 people enrolled, still pass. What broke for the people using the site? Which test is missing, and how do you check that this test is any good?

### To compare (A2)

**Data for questions 1 and 2.** It came from writing these policies in files and running the evaluator from the class 8 lab.

```text
Request  Today, and what decides it          With the differences fixed
1        there is no permission              there is no permission
2        allowed, Mostrar                    allowed, Mostrar
3        allowed, Mostrar                    there is no permission
4        allowed, Horarios                   there is no permission
5        there is no permission              there is no permission
6        it is forbidden, SinSalud           it is forbidden, SinSalud
7        I can't evaluate this, NotAction    I can't evaluate this, NotAction
8        there is no permission              there is no permission

If the block is also turned off:
1        allowed, Prensa
8        allowed, the access list
```

Were you right? For each difference, write which line you misread. **Do it before reading on.**

- **Decide the requests.** **(a)** In 1 and 8, the block covers what `Prensa` and the list open to anyone. In 3, `StringNotEquals` is met if the tag is not there: `borrador.pdf` gets through. In 4, `horarios*` lacks the slash, and `horarios-docentes/` starts the same; the tag does not matter, because `Horarios` does not look at it. In 6 there is an `Allow` and a `Deny`: the `Deny` wins. In 7, `NotAction` is not among the things the evaluator reads. The `Allow` in `Todo` is not enough: that line might forbid it. **(b)** Number 5 would go through: today nobody allows it. Number 6 would still be rejected: `SinSalud` forbids it. Classes 2 and 5.
- **Go back to what was decided.** **(a)** There are four, plus two that do not show today. `Mostrar`: it goes back. C-1 approves adding `gratuita`, and the line lets through everything that is not `interna`; that is not the same. It becomes `StringEquals` with `publica` and `gratuita`, and what was decided gains `gratuita`. `Horarios`: it goes back to `horarios/*`, nobody requested it. The key of `user/montaje`: it goes back, C-2 expired on 31 March. `LeerPartituras`: **it stays**, because C-3 is approved, still valid, says exactly that and does not break another decision; what was decided is updated. The two that do not show today, because the block covers them, are `Prensa` and the list of `egresados.csv`. **(b)** No, not as things are. Turning it off uncovers both: anyone could read `contactos.pdf`, even though its tag says `interna`, and `egresados.csv`. It also breaks D1. First those two rules are closed; if it is later decided to link to sheet music, you think about which files and with which line. **(c)** Today nothing is open to anyone. First `Horarios`, because the agent reads phone numbers and can tell them. `Mostrar` can also go first, because the site can show an unfinished piece to everyone. Then the key, which lasts until someone withdraws it. And `Prensa` and the list are removed, since they are waiting for the next change. The key was used yesterday: some work depends on it. You let whoever uploads the photos know, deactivate it, watch what stops working and then delete it; if it is still needed, it is requested again, with a reason and a date. **(d)** Numbers 3 and 4 change. **(e)** The one about who deletes in `respaldo`: `SoloGuardar` uses `NotAction`. It is neither “it's fine” nor “it's wrong”. You write that it could not be checked, why, and that the line has to be looked at some other way. Classes 3, 4, 5 and 8.
- **The container and an agent's code.** **(a)** Three. **The account:** `User` is empty, it runs as root. Another one is chosen. **The network:** with `host` it uses the machine's, and reaches the payments program, which asks for no password. It is removed. **The powers:** `NET_ADMIN` allows changing the network, and with `host` that is the whole machine's. It is removed, because the site does not use it. The mount is one of its own folders, read-only, and memory has a cap. Adding `CapDrop` with `ALL` and `ReadonlyRootfs` leaves it better. **(b)** No. Docker sets its filter if nobody turns it off: empty is fine. It would be off with `seccomp=unconfined`, or with `Privileged`. **(c)** It is not enough. It is code that an agent writes and nobody reads, and a container shares the kernel: a microVM is a better fit. That does not protect the backups: with the key inside, the program deletes them all the same. You fix that by removing it, because drawing a timetable does not need it. Class 6.
- **The log.** **1)** The log shows it: the event at 08:21:45, with `accountId: anonymous` and no `errorCode`. **2)** It can't be known: reads of `partituras` are not recorded. “It was open between 08:06:19 and 08:40:02, and we don't know whether anyone read it.” **3)** The log contradicts it: the event at 09:15:27 has `AccessDenied`. It asked for it and did not receive it. **4)** It can't be known. The log shows the session `consulta-118` of the agent's role. Who wrote the enquiry would be in the agent's own log, if it keeps one. **5)** Two events contradict it: it was turned off at 08:06:19 and turned back on at 08:40:02, with no other change in between. Class 7.
- **The provider.** **(a)** **1)** The provider's. It is asked for: the panel or an answer shows what the provider reports, not the system. **2)** The workshop's: the provider does not know that person left. It is checked in the list of accounts, and by testing that the account no longer gets in; that does not show what it looked at before. **3)** The provider's. You ask for the auditor's report; it does not show what the auditor did not look at, or what happened after 2026. **4)** A fact is missing. “If we leave the service, will you hand over our data? In what format, and until when?” Until they answer, it is not taken as given. **(b)** Looking at the panel is reading what the provider tells you. Nobody at the workshop gets into those systems or has any way to test them. You write “the provider reports that it is up to date”, with the date. Class 1.
- **Two earlier stages.** **(a)** It lets Ivo run `systemctl` as root with any argument: stop other services or shut down the machine. `parsed OK` says it is well written, not that it is prudent. The right one: `ivo ALL=(root) /usr/bin/systemctl restart horno.service`. Tests: `sudo systemctl restart horno.service` goes through; `sudo systemctl stop horno.service` is rejected. It has to be typed just as in the rule: without `.service` it is rejected too. System security and identity, class 5. **(b)** With 12 enrolled it says there is room, and a 13th person gets in. A test right at the edge is missing: `hay_lugar(12)` has to give `False`, worked out by hand from the rule. With `hay_lugar(11)` at `True` you guard the other side. To know whether it is any good, you try it with both versions: it passes with `<` and fails with `<=`. Software and web development, class 8.

---

## Case B · The barrel workshop

At a workshop that makes barrels work Benicia, who runs it, and Delfor, who looks after the systems. A site shows photos of the barrels. An AI agent helps to answer enquiries. Today is 22 September 2027.

**Words:** `toneles`, barrels; `muestrario`, showcase; `muestras`, samples; `presupuestos`, quotes; `copias`, backups; `galeria`, gallery; `ayudante`, helper; `copiador`, copier; `oficina`, office; `horno`, kiln; `subir`, upload; `respuestas`, answers; `etapa`, stage of work; `borrador`, draft; `para`, for; `estudio-contable`, accounting firm.

**What was decided**, written in June:

| | Decision |
|---|---|
| **D1** | From outside, only `muestrario` can be read. That is why the block is off |
| **D2** | `role/galeria`, the site, reads `muestrario/muestras/` and nothing else |
| **D3** | `role/ayudante`, the agent, reads `muestrario` and changes nothing |
| **D4** | `role/copiador` reads `presupuestos`, saves in `copias` and reads `copias` |
| **D5** | `role/oficina` reads and saves quotes. Nobody reads one with the tag `etapa` set to `borrador` |
| **D6** | `role/subir` saves photos in `muestrario/muestras/`. Only the job `publicar`, on the `main` branch of the workshop's own repository, receives it |
| **D7** | `user/horno` uses a long-lived key, because the machine that measures the kiln accepts nothing else. It saves its measurements in `copias/horno/`. The key is changed at least every 90 days |
| **D8** | If a quote is lost, it has to be possible to fetch its backup the same day. Only `role/copiador` fetches it |

**Today's policies:**

| Line | Placed on | Says |
|---|---|---|
| `Muestras` | `role/galeria` | `Allow`, read, `toneles-ejemplo-*/muestras/*` |
| `Mirar` | `role/ayudante` | `Allow`, read, `muestrario/*` |
| `Respuestas` | `role/ayudante` | `Allow`, save, `muestrario/respuestas/*` |
| `LeerPresupuestos` | `role/copiador` | `Allow`, read, `presupuestos/*` |
| `GuardarCopia` | `role/copiador` | `Allow`, save, `copias/*` |
| `Mediciones` | `user/horno` | `Allow`, save, `copias/horno/*` |
| `SubirMuestra` | `role/subir` | `Allow`, save, `muestrario/muestras/*` |
| `Presupuestos` | `role/oficina` | `Allow`, read and save, `presupuestos/*` |
| `Vidriera` | Bucket `muestrario` | `Allow`, `"*"`, read, all its files |
| `SinGaleria` | Bucket `presupuestos` | `Deny`, `role/galeria`, read, all its files |
| `SinBorradores` | Bucket `presupuestos` | `Deny`, `"*"`, read, all its files, if `StringEquals` tag `etapa`: `borrador` |
| `Traspaso` | Bucket `copias` | `Allow`, `"*"`, read, all its files, if `StringLike` tag `para`: `estudio-*` |

**Some files:**

| File | Tags |
|---|---|
| `muestrario/muestras/roble.jpg` | It has none |
| `presupuestos/muestras/capilla.pdf` | It has none |
| `presupuestos/2027/bodegon.pdf` | It has none |
| `presupuestos/2027/torre.pdf` | `etapa` set to `borrador` |
| `copias/2027-08.zip`, with August's quotes | `para` set to `estudio-contable` |
| `copias/2027-09.zip` | It has none |

1. **Decide the requests.** (a) For each one, write the result and the line or the list that decides it:

   | No. | Who | What they ask for |
   |---|---|---|
   | 1 | No account | Read `muestrario/muestras/roble.jpg` |
   | 2 | No account | Read `copias/2027-08.zip` |
   | 3 | No account | Read `copias/2027-09.zip` |
   | 4 | `role/galeria` | Read `presupuestos/muestras/capilla.pdf` |
   | 5 | `role/ayudante` | Read `presupuestos/2027/bodegon.pdf` |
   | 6 | `role/ayudante` | Save `muestrario/respuestas/42.html` |
   | 7 | `role/copiador` | Read `copias/2027-09.zip` |
   | 8 | `role/oficina` | Read `presupuestos/2027/torre.pdf` |

   (b) Numbers 5 and 8 are rejected today. If tomorrow those two identities are given an `Allow` for exactly that, what happens with each one?

**What else there is today.** The key of `user/horno` was last changed on 3 June 2027. `role/subir` is handed over if `StringEquals` meets all three: `repository_id`, that of the workshop's own repository; `ref`, `refs/heads/main`, and `workflow`, `publicar` or `fotos`. The block is off. These are **all** the change requests since June:

- **C-1.** Let `role/ayudante` save in `muestrario/respuestas/`, for the fair. Until 31 August 2027. **Approved.**
- **C-2.** Take the reading of `copias` away from `role/copiador`: it has not used it in 60 days. No end date. **Approved.**
- **C-3.** Let the job `fotos`, on the `main` branch of the workshop's own repository, also receive `role/subir`. No end date. **Approved.**
- **C-4.** Remove `SinGaleria`, which is not needed: the site has no permission over `presupuestos`. **Waiting for your answer.**

2. **Go back to what was decided.** (a) Name each difference between what was decided and what is there. For each one, say whether it goes back or stays, and why. (b) Answer C-4: if `SinGaleria` is removed today, which request changes, and which two pieces come together? (c) In what order do you make the fixes? Say, at each place, who reaches what because of it, or which work is cut off. (d) **Before comparing, predict:** with the differences fixed and `SinGaleria` in place, which of the eight requests change their result, and to what? (e) After fixing, the command says “0 different, 0 unchecked”. What did you run again, and what does that result not tell you?

**The container.** On the counter computer, at the workshop, `mostrador` (counter) is running. It shows on a screen the photos in `/srv/toneles/muestras`: it reads them and never changes them. It also prints labels on `/dev/usb/lp0`, and that is why it was launched with `--privileged`:

```json
{
  "Name": "mostrador",
  "User": "0",
  "Binds": ["/srv/toneles/muestras:/muestras"],
  "NetworkMode": "bridge",
  "Privileged": true,
  "CapAdd": [],
  "CapDrop": [],
  "SecurityOpt": [],
  "ReadonlyRootfs": true,
  "Tmpfs": {"/tmp": "size=32m"},
  "Memory": 268435456,
  "PidsLimit": 60
}
```

Delfor says: “`SecurityOpt` is empty, so the system call filter is in place”.

3. **The container and an agent's code.** (a) Which limits were lost? For each one, say what comes within reach and which option you change. (b) Is what Delfor says true? (c) Every day, an agent writes and runs a different program that works out how much wood to buy. It reads `/srv/toneles/medidas` (measurements), and it was given the whole of `/srv/toneles`, which also holds the quotes. Is a container with just enough enough? What does another kind of separation fix, and what does it not?

**The log for 21 September.** It is complete. Reads of `presupuestos` and of `copias` were recorded all day; those of `muestrario` were not:

| Time | Who | From | Request | `errorCode` |
|---|---|---|---|---|
| 06:00:08 | `assumed-role/copiador/diaria` | 198.51.100.72 | `PutObject`: save `copias/2027-09.zip` | |
| 09:12:44 | `user/benicia` | 203.0.113.140 | `PutObjectTagging` on `copias/2027-08.zip`: `para` set to `estudio-contable` | |
| 09:40:31 | no account (`accountId: anonymous`) | 192.0.2.77 | `GetObject`: read `copias/2027-08.zip` | |
| 11:03:09 | `assumed-role/ayudante/charla-9` | 198.51.100.72 | `PutObject`: save `muestrario/respuestas/41.html` | |
| 11:04:56 | `assumed-role/ayudante/charla-9` | 198.51.100.72 | `GetObject`: read `presupuestos/2027/bodegon.pdf` | `AccessDenied` |

4. **The log.** Give each sentence a verdict, with the event and the field that show or contradict it, or with the missing fact. Rewrite the ones that do not hold:

   1) “The accounting firm downloaded the August backup.”
   2) “When the August backup was read without an account, it had already been given the tag `para`.”
   3) “The agent read the quote `bodegon.pdf`.”
   4) “That day, nobody without an account read a file in `presupuestos`.”
   5) “Nobody has read `respuestas/41.html` yet.”

**The contract says this, and nothing more on these subjects:** the site runs on a virtual machine, which is delivered with no administration. The provider answers for the building, the power and the physical machines of its data centers. The machine that measures the kiln is at the workshop and belongs to the workshop.

5. **The provider.** (a) For each task, say whose it is, whether it is checked or asked for, with what evidence, and something that evidence does not show. If a fact is missing, write the question you would ask: 1) updating the virtual machine's operating system; 2) keeping the data center running if the power goes out; 3) updating the machine that measures the kiln; 4) rebuilding the virtual machine if its disk is lost. (b) The provider was asked whether there were power cuts in August, and did not answer. Delfor says: “Then there were”. Answer that.
6. **Two earlier stages.** **(a)** From *System security and identity*: the agent also uses a file of enquiries kept at the workshop, behind a door that decides each request. Benicia lent it this permission:

   ```text
   iss    https://permisos.example/toneles
   sub    benicia
   act    {"sub": "ayudante"}
   aud    consultas
   scope  consultas:leer respuestas:borrador
   iat    11:00
   exp    11:20
   ```

   The signature is right, the door is `consultas` (enquiries) and whoever calls also shows their own credential. What does the door answer, and which field decides it? At 11:08, `ayudante` asks to read an enquiry (`consultas:leer`). At 11:12, `galeria` brings the same permission and asks for the same. At 11:15, `ayudante` asks to publish an answer (`respuestas:publicar`), something Benicia can do. At 11:20, `ayudante` asks to read another enquiry. **(b)** From *Software and web development*: the site has a control that runs before each request. It rejects routes that are not on a list and requires the person to have signed in. They add `/presupuestos/<numero>/imprimir` (print), put it on the list with the action `ver` (view), and its function fetches the quote and shows it. A customer who signed in asks for 88, which is someone else's. What happens? Why does the control not stop it, what is missing and which test would show it?

### To compare (B)

**Data for questions 1 and 2.** It came from writing these policies in files and running the evaluator from the class 8 lab.

```text
Request  Today, and what decides it          With the differences fixed
1        allowed, Vidriera                   allowed, Vidriera
2        allowed, Traspaso                   there is no permission
3        there is no permission              there is no permission
4        it is forbidden, SinGaleria         it is forbidden, SinGaleria
5        there is no permission              there is no permission
6        allowed, Respuestas                 there is no permission
7        there is no permission              allowed, the line that is put back
8        it is forbidden, SinBorradores      it is forbidden, SinBorradores

If SinGaleria is removed today, fixing nothing:   4   allowed, Muestras
If it is removed with everything fixed:           4   there is no permission
```

Were you right? For each difference, write which line you misread. **Do it before reading on.**

- **Decide the requests.** **(a)** In 2, `Traspaso` names `"*"`: the tag says `estudio-contable`, and the line does not ask anyone whether they are from the firm. In 3, the tag is not there and `StringLike` is not met. In 4 there is an `Allow` and a `Deny`: `toneles-ejemplo-*/muestras/*` also reaches `presupuestos/muestras/`, and `SinGaleria` stops it. In 7, saving does not give permission to read. In 8, `SinBorradores` reaches every identity. **(b)** Number 5 would go through: today nobody allows it, and `bodegon.pdf` is not a draft. Number 8 would still be rejected: `SinBorradores` forbids it. Classes 2 and 5.
- **Go back to what was decided.** **(a)** There are six. `Traspaso`: it goes back, it is removed; nobody requested it and it breaks D1. `Respuestas`: it goes back, C-1 expired on 31 August. The reading of `copias` for `role/copiador`: it goes back. C-2 is approved, still valid and says exactly that, and it breaks D8: without reading the backups they can't be restored. It is put back and whoever approved it is told. The job `fotos` in `role/subir`: **it stays**, C-3 is approved, still valid, says exactly that and does not break another decision; what was decided is updated. `Muestras`: it goes back to `muestrario/muestras/*`, nobody requested it. The key of `user/horno`: 111 days have passed and the limit is 90; it is changed. **(b)** Not today. Number 4 changes: the site would read `presupuestos/muestras/capilla.pdf`. The wildcard in `Muestras` gives it permission, and `SinGaleria` is the only thing covering that. C-4 says the site has no permission, and that is not true. With `Muestras` fixed, removing it opens nothing; it is still better to leave it, because it protects against the next wildcard. **(c)** First `Traspaso`: today anyone can read the August backup, with the quotes. Then `Respuestas`: the agent writes in a place everyone reads. Then the kiln's key: it opens nothing new today, and if someone copied it, it still works for them. And `Muestras`, which is covered. The reading of `copias` opens nothing: it cuts off some work, restoring; it can go earlier if a backup is needed now. **(d)** Numbers 2, 6 and 7 change. **(e)** Every row, including the ones that were already right. The result says nothing about what has no row, about whether anyone read the backup while it was open, or about what the provider does. Classes 3, 4, 5 and 8.
- **The container and an agent's code.** **(a)** **The account:** `User` is `0`, it runs as root. Another one is chosen. **The powers, the filter and the devices:** `Privileged` gives every capability, turns off the filter and lets it use the machine's devices, such as the disks. It is removed, and only the printer is given, with `--device`. **The folder:** it is mounted with write access, and the program never writes. `:ro` is added; otherwise, whoever takes it over can change the photos. The network, the memory and the processes are fine. **(b)** Not here. Empty means nobody turned the filter off with that option. `Privileged` turns it off. **(c)** It is not enough. It is code an agent writes and that changes every day, and a container shares the kernel: a microVM is a better fit. That does not protect the quotes: with the folder mounted, it reads them all the same. Only `medidas` is mounted, with `:ro`. Class 6.
- **The log.** **1)** It can't be known: `accountId: anonymous` and an address do not say who it was. “Someone with no account read it at 09:40:31, from 192.0.2.77.” It would help to ask the firm whether it was them, at what time and from which address. **2)** The log shows it: the `PutObjectTagging` is from 09:12:44, with no `errorCode`, and the read, from 09:40:31. **3)** The log contradicts it: the event at 11:04:56 has `AccessDenied`. It asked for it and did not receive it. **4)** The log shows it, by absence: reads of `presupuestos` were recorded all day, requests without an account appear too, and the log is complete. **5)** It can't be known: reads of `muestrario` are not recorded. “We don't know whether anyone read it, and it was in view of anyone.” Class 7.
- **The provider.** **(a)** **1)** The workshop's: the machine is delivered with no administration. It is checked by looking at which updates are missing; that does not show whether anyone took advantage of one earlier. **2)** The provider's. You ask for a written answer or the report of someone from outside; it shows what they state, or what that report looked at, up to its date. **3)** The workshop's, because the machine is there and belongs to it. It is checked on the machine; that does not show whether anyone got in earlier. **4)** A fact is missing. “If the virtual machine's disk is lost, do you have a copy, or do we have to make it?” Until they answer, it is not taken as done. **(b)** Their not answering does not prove there were power cuts, nor that there were not. You write “we asked and got no answer”, with the date, and ask again. Class 1.
- **Two earlier stages.** **(a)** 11:08, it goes through: `scope` has `consultas:leer`, and whoever calls is the one in `act`. 11:12, it is rejected because of the actor: `act` says `ayudante`, and `galeria` is calling. 11:15, it is rejected because of the permission: `respuestas:publicar` is not in `scope`. That Benicia can do it is not enough: it was not lent. 11:20, it is rejected because of the expiry: from the time in `exp` on, it is no longer valid. System security and identity, class 14. **(b)** They see it. The control knows which route it is and who signed in, and not whose 88 is. What is missing is for the function to ask whether that person can see that quote, and to answer 404 if not. The test: sign in as one customer, ask to print another's quote and expect 404. Testing only with their own would pass all the same. Software and web development, class 10.

---

## Case B2 · Variant (another day) · The parasol workshop

At a parasol workshop work Obdulia, who runs it, and Clodomiro, who looks after the systems. A site shows the designs. An AI agent guides the people who visit it. Today is 11 November 2027.

**Words:** `sombrillas`, parasols; `disenos`, designs; `contratos`, contracts; `archivo`, archive; `muestra`, exhibition; `guia`, guide; `baul`, trunk; `gestion`, management; `permiso`, permission; `difusion`, for release; `luces`, lights.

**What was decided**, written in August:

| | Decision |
|---|---|
| **D1** | From outside, only what is in `disenos` with the tag `permiso` set to `difusion` can be read. That is why the block is off |
| **D2** | `role/muestra`, the site, reads all of `disenos` and nothing else. Its credential lasts 60 minutes |
| **D3** | `role/guia`, the agent, reads the same as anyone and changes nothing |
| **D4** | `role/baul`, the backup program, reads `disenos` and `contratos`, and saves in `archivo`. It does not delete |
| **D5** | `role/gestion` reads and saves contracts. Only it and `role/baul` read them |
| **D6** | The log records the reads of `contratos` |

**Today's policies:**

| Line | Placed on | Says |
|---|---|---|
| `LeerDisenos` | `role/muestra` | `Allow`, read, `disenos/*` |
| `Contestar` | `role/guia` | `Allow`, read, `disenos/*`, if `StringEquals` tag `permiso`: `difusion` |
| `Leer` | `role/baul` | `Allow`, read, `disenos/*` and `contratos/*` |
| `Guardar` | `role/baul` | `Allow`, `s3:*`, `archivo/*` |
| `Contratos` | `role/gestion` | `Allow`, read and save, `contratos/*` |
| `Difusion` | Bucket `disenos` | `Allow`, `"*"`, read, all its files, if `StringEquals` tag `permiso`: `difusion` |
| `Reservados` | Bucket `disenos` | `Deny`, `"*"`, read, all its files, if `StringNotEquals` tag `permiso`: `difusion` |
| `Lectura` | Bucket `contratos` | `Allow`, `role/gestion` and `role/guia`, read, all its files |

**Some files:**

| File | Tag `permiso` | Something else |
|---|---|---|
| `disenos/playa.jpg` | `difusion` | |
| `disenos/patio.jpg` | It has none | |
| `contratos/hotel.pdf` | It has none | Its access list gives `READ` to `AuthenticatedUsers` |
| `archivo/2026.zip` | It has none | |

1. **Decide the requests.** (a) For each one, write the result and the line or the list that decides it:

   | No. | Who | What they ask for |
   |---|---|---|
   | 1 | No account | Read `disenos/playa.jpg` |
   | 2 | `role/muestra` | Read `disenos/patio.jpg` |
   | 3 | `role/guia` | Read `disenos/playa.jpg` |
   | 4 | `role/guia` | Read `contratos/hotel.pdf` |
   | 5 | `role/baul` | Read `disenos/patio.jpg` |
   | 6 | `role/baul` | Delete `archivo/2026.zip` |
   | 7 | No account | Read `contratos/hotel.pdf` |
   | 8 | `role/muestra` | Read `contratos/hotel.pdf` |

   (b) Numbers 5 and 8 are rejected today. If tomorrow those two identities are given an `Allow` for exactly that, what happens with each one?

**What else there is today.** The block is on. The credential of `role/muestra` lasts 90 minutes. The log records the reads of `contratos`. These are **all** the change requests since August:

- **C-1.** Let `role/baul` delete from `archivo` the backups that are more than a year old. No end date. **Approved.**
- **C-2.** Let nobody from outside read a design that is not for release. No end date. **Approved.**
- **C-3.** Turn on the block while the contracts are being reviewed. Until 31 October 2027. **Approved.**
- **C-4.** Let the credential of `role/muestra` last 90 minutes. No end date. **Approved.**

2. **Go back to what was decided.** (a) Name each difference between what was decided and what is there. For each one, say whether it goes back or stays, and why. (b) Clodomiro wants to start by turning off the block, because C-3 has already expired. If it is turned off today, touching nothing else, who reaches `hotel.pdf`, and which two pieces come together? (c) In what order do you make the fixes? Say, at each place, who reaches what because of it, or which work is cut off. (d) **Before comparing, predict:** with everything fixed, which of the eight requests change their result, and to what? (e) After fixing, the command says “0 different, 0 unchecked”. What did you run again, and what does that result not tell you?

**The container.** The site runs on a virtual machine and reads `/srv/sombrillas/disenos`. `contratos` is also in `/srv/sombrillas`. The Docker socket was mounted in it to show whether another container, `luces`, is running. On the machine, group 990 is the one that can use that socket:

```json
{
  "Name": "muestra",
  "User": "10001:990",
  "Binds": ["/srv/sombrillas:/datos:ro", "/var/run/docker.sock:/var/run/docker.sock"],
  "NetworkMode": "bridge",
  "Privileged": false,
  "CapAdd": [],
  "CapDrop": ["ALL"],
  "SecurityOpt": ["no-new-privileges"],
  "ReadonlyRootfs": true,
  "Tmpfs": {"/tmp": "size=64m"},
  "Memory": 0,
  "PidsLimit": 100
}
```

Obdulia says: “It doesn't run as root and has no capabilities: it can't do anything serious with the socket”.

3. **The container and an agent's code.** (a) Which limits were lost, and what was mounted that should not be? For each thing, say what comes within reach and which option you change. (b) Is what Obdulia says true? (c) An agent writes programs that put together quotes, and nobody reads them before running them. They are already run in a microVM, with the folder `contratos` mounted, although they use only the price list. Clodomiro says: “With the microVM it's all sorted”. What does it solve and what does it not? Would a container be enough?

**The log for 10 November.** It is complete. Reads of `contratos` are recorded from the request at 09:30:00 on; before that, they were not. Each chat with the agent opens a session with its number (`charla`, chat):

| Time | Who | From | Request | `errorCode` |
|---|---|---|---|---|
| 08:47:13 | `user/clodomiro` | 203.0.113.211 | `PutBucketPolicy` on `contratos`: `Lectura` also names `role/guia` | |
| 09:30:00 | `user/clodomiro` | 203.0.113.211 | `PutEventSelectors`: record the reads of `contratos` | |
| 10:12:36 | `assumed-role/guia/charla-77` | 198.51.100.93 | `GetObject`: read `contratos/hotel.pdf` | |
| 10:14:02 | `assumed-role/guia/charla-77` | 198.51.100.93 | `GetObject`: read `contratos/feria.pdf` | |
| 10:50:41 | `assumed-role/baul/semanal` | 198.51.100.93 | `DeleteObject`: delete `archivo/2025.zip` | |

4. **The log.** Give each sentence a verdict, with the event and the field that show or contradict it, or with the missing fact. Rewrite the ones that do not hold:

   1) “Between 10:12 and 10:15, the agent's session `charla-77` read two contracts.”
   2) “Before 09:30:00, the agent had not read any.”
   3) “The backup program tried to delete `2025.zip` and could not.”
   4) “At 08:47:13, with the identity `user/clodomiro`, the policy of `contratos` was changed.”
   5) “Obdulia asked the agent for those two contracts.”

**The contract says this, and nothing more on these subjects:** the workshop sells through a ready-made online shop. The provider maintains the systems it runs on and the data centers; the workshop decides which customer data it keeps and who has an account.

5. **The provider.** (a) For each task, say whose it is, whether it is checked or asked for, with what evidence, and something that evidence does not show. If a fact is missing, write the question you would ask: 1) deciding whether to keep the address of someone who has already received their parasol; 2) updating the systems the shop runs on; 3) controlling who enters the data center; 4) letting the workshop know, within a set time, if someone gets into the shop's systems. (b) Clodomiro says: “To check number 2, let's try to get into their servers”. Answer that.
6. **Two earlier stages.** **(a)** From *System security and identity*: on a workshop computer, the service `boletin` (newsletter) sends emails with a key. Its unit has this line, and it has been in a public repository for a week:

   ```ini
   SetCredential=clave-correo:som_7c…
   ```

   Someone deletes the line from the repository and says: “Done”. Why is that not enough? Which line goes in its place, and who can read the file it names? Write the steps to change the key, in order, and the two tests at the end. **(b)** From *Software and web development*: the site takes orders. The test sends one for 6 parasols and checks that it answers 303. Someone touches the code and now it always saves 1. The test still passes. Why? What do you add to it, and how do you check that it is now any good?

### To compare (B2)

**Data for questions 1 and 2.** It came from writing these policies in files and running the evaluator from the class 8 lab.

```text
Request  Today, and what decides it          With everything fixed
1        there is no permission              allowed, Difusion
2        it is forbidden, Reservados         allowed, LeerDisenos
3        allowed, Contestar and Difusion     allowed, Contestar and Difusion
4        allowed, Lectura                    there is no permission
5        it is forbidden, Reservados         allowed, Leer
6        allowed, Guardar                    there is no permission
7        there is no permission              there is no permission
8        there is no permission              there is no permission

If the block is turned off today, touching nothing else:
1        allowed, Difusion
8        allowed, the access list
Anyone with an account can reach hotel.pdf. Without an account, no.
```

Were you right? For each difference, write which line you misread. **Do it before reading on.**

- **Decide the requests.** **(a)** In 1, the block covers what `Difusion` opens to anyone. In 2 and 5, `StringNotEquals` is met if the tag is not there, and `Reservados` names everyone: the `Deny` wins. In 3, either of the two lines supports the answer; the block does not stop the account's identities. In 4 the bucket decides: the agent's policy does not name the contracts, and `Lectura` does name the agent. In 6, `s3:*` includes deleting. In 7 and 8, the block covers the list. **(b)** Number 5 would still be rejected: `Reservados` forbids it. Number 8 would go through: today nobody allows it. Classes 2 and 5.
- **Go back to what was decided.** **(a)** There are five, plus one that does not show today. `Lectura`: it goes back, nobody requested adding `role/guia`, and it breaks D3 and D5. `Guardar`: it goes back to saving and nothing else. C-1 approves deleting backups more than a year old, and the line allows everything on all of them; it has to be requested again, with a way to tell the old ones apart. `Reservados`: it goes back, it is removed. C-2 is about people from outside, and the line reaches everyone: it leaves the site and the backups without the designs. What C-2 asks for is already met by `Difusion`. The block: it goes back to off, C-3 expired on 31 October. The 90 minutes: **they stay**, C-4 is approved, still valid, says exactly that and does not break another decision; what was decided is updated. The one that does not show is the list of `hotel.pdf`, which the block covers. **(b)** Anyone with an AWS account, from any organization, and also all the workshop's identities, such as `role/muestra`. The list gives read access to `AuthenticatedUsers`, and the block is the only thing covering it. Taking the lid off uncovers it. **(c)** Today nothing is open to anyone. First `Lectura`: the agent reads contracts and can tell what they say. Then `Guardar`: a program can delete the backups. The other way round is valid, with its reason. Then `Reservados`, which cuts off the work of the site and of the backups. Last, the block, and **only after** cleaning the list of `hotel.pdf`. **(d)** Numbers 1, 2, 4, 5 and 6 change. **(e)** Every row, including the ones that were already right. The result says nothing about what has no row, about what was read while the agent had permission, or about what the provider does. Classes 3, 4, 5 and 8.
- **The container and an agent's code.** **(a)** **The orders:** the socket is mounted, and the program's group can use it. The whole machine comes within reach: Docker runs as root and carries out what it is asked. It is removed; if the site needs to know about `luces`, a program on the machine writes it to a file, and that file is mounted read-only. **The memory:** at 0 there is no cap. One is set, based on what is measured. **Too much:** the whole of `/srv/sombrillas` is mounted, so the site can read the contracts. Only `disenos` is mounted, with `:ro`. **(b)** No. The orders are carried out by Docker, outside the container, and neither the program's account nor its capabilities stop it. **(c)** It solves the program sharing the kernel with the machine, which is what a container does not solve: for code an agent writes and nobody reads, a container is not enough. It does not solve what the program was given: it reads the contracts all the same. Only the price list is mounted. Class 6.
- **The log.** **1)** The log shows it: the events at 10:12:36 and 10:14:02, both with `guia/charla-77` and no `errorCode`. **2)** It can't be known: until 09:30:00, reads of `contratos` were not recorded, and the permission was there from 08:47:13. **3)** The log contradicts it: the event at 10:50:41 has no `errorCode`. The request was carried out. **4)** The log shows it: `PutBucketPolicy`, with that identity and no `errorCode`. It says the identity, not who was at the keyboard. **5)** It can't be known: the log shows the agent's session, not who wrote to it. The agent's own log would be needed, if it keeps one. Class 7.
- **The provider.** **(a)** **1)** The workshop's: it decides what it keeps and until when. It is checked by looking at what is in the shop; that does not show who saw it before or whether it remains in the provider's copies. **2)** The provider's. It is asked for; it shows what the provider states, not the system. **3)** The provider's. It is asked for, for example an outside auditor's report; that does not show what the report did not look at or what happened afterwards. **4)** A fact is missing. “If someone gets into the shop's systems, will you tell us? How soon, and by what means?” Until they answer, it is not taken as given. **(b)** No. You test only what is yours: the workshop's files, accounts and machines. Getting into the provider's systems is not checking. You ask the provider, and write down who answered and when. Class 1.
- **Two earlier stages.** **(a)** The line is still in the history and in the copies others downloaded, and the key still works. In its place goes `LoadCredential=clave-correo:/etc/boletin/clave-correo`, or a similar path, with a file that only root reads. The steps: issue a new one; put it in the file and restart the service; withdraw the old one, without waiting days, because it was exposed. Withdrawing it first and leaving the emails stopped for a while is valid. The tests: `boletin` sends with the new one, and the old one is rejected. System security and identity, class 10. **(b)** Because it looks at what was answered and not at what was saved. You add reading the database and checking that the order says 6. To know whether it is any good, it is run with the good code, and passes, and with the change, in a copy, and fails. Software and web development, class 8.
