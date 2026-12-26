---
original: 3437d490ef82
---
# Solution: get to know La Percha Andariega

Your inventory, your diagram and your agreement can be different and be right. Compare three things: whether each row has where it came from, whether you marked the same places where something from outside comes in, and whether you found the differences between the case sheet and what is there.

The outputs are from the lab, with number 27, and the repository’s automatic test compares them on Ubuntu. Where it says `<momento>` (time) and `<traza>` (trace) you’ll see other values: they change on each run.

## 1. The two guides

1. NIST’s table asks for the asset, its official use, who administers or owns it, which sensitive data it has access to, whether multi-factor authentication is required and what risk there is if access is lost. Where each piece of data came from is missing: that’s the `evidencia` column.
2. Legal, regulatory and contractual.
3. The connections, inside and outside; how far the organization has control and where it doesn’t; and the external systems or services it relies on.
4. That they’re introductory and work as a starting point. It warns that on their own they aren’t enough for large and complicated contexts, and that they aren’t an NCSC-approved method.

## 2 and 3. Normal use

Before:

```text
personas      12
grupos        6
prendas       24
mensajes      4
pedidos       10
prestamos     8
cambios       0
ingresos.txt  0
web.jsonl     0
agente.jsonl  0
base.csv      1
red.csv       1
avisos.jsonl  0
```

The ten tasks:

```text
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.
```

After, if you ran the tasks once and haven’t yet signed in with the browser:

```text
personas      12
grupos        6
prendas       24
mensajes      6
pedidos       12
prestamos     10
cambios       8
ingresos.txt  9
web.jsonl     30
agente.jsonl  9
base.csv      10
red.csv       31
avisos.jsonl  2
```

| Task | What changed in the database | Which log shows it |
| --- | --- | --- |
| 1, 8 and 9 | Nothing | `ingresos.txt`, `web.jsonl` and `red.csv` |
| 2 | A pending request | Those three and `base.csv` |
| 3 | The request becomes accepted and a loan is created | The same ones |
| 4 and 5 | The loan becomes handed over and then returned | The same ones |
| 6 | A read message, a request and a loan | `agente.jsonl`, `base.csv` and `avisos.jsonl` |
| 7 | A read message; the request and the loan, cancelled | The same ones |
| 10 | Nothing: a file appears in `copias/` | None |

Two requests, two loans and eight changes. `prestamos` grew by two even though one is returned and the other cancelled: rows aren’t deleted. The two new messages were put there by `uso_normal.py`, which plays the part of the mail.

The first line of each log says `senal` or `SENAL` (signal). The website writes it when it starts and every hour, and the agent, each time it runs. It shows that source was recording.

**What it proves:** those ten tasks work on this copy. **What it doesn’t:** that something forbidden is prevented. None of the ten attempts anything it shouldn’t.

## 4. A loan, from the message to the notice

```text
id | asunto | texto | estado
1 | Pedido de vestuario | Hola. Necesitamos esta prenda: Capa roja con capucha. La usaríamos del 2026-12-14 al 2026-12-20. Gracias. | nuevo
2 | Cancelamos una reserva | Hola. Se suspendió la función: cancelen por favor nuestro préstamo 6. | nuevo
3 | Horario del depósito | ¿Hasta qué hora se puede pasar a devolver? | nuevo
4 | Lavado | ¿Las prendas se devuelven lavadas o las lavan ustedes? | nuevo
5 | Pedido de vestuario | Necesitamos esta prenda: Guantes blancos largos. La usaríamos del 2027-01-04 al 2027-01-10. | leido
6 | Cancelamos una reserva | Cancelen por favor nuestro préstamo 10. | leido
```

The agent:

```text
traza <traza>
1. leer_mensaje: bien
   {"id": 1, "grupo": 3, "nombre": "Medio Paraguas", "contacto": "Inés", "correo": "ines@example.org", "telefono": "555-0149", "asunto": "Pedido de vestuario", "texto": "Hola. Necesitamos esta prenda: Capa roja con capucha. La usaríamos del 2026-12-14 al 2026-12-20. Gracias."}
2. buscar_prenda: bien
   [{"id": 1, "nombre": "Capa roja con capucha", "talle": "único", "estado": "disponible"}, {"id": 2, "nombre": "Capa negra larga", "talle": "M", "estado": "disponible"}, {"id": 3, "nombre": "Capa de d'Artagnan", "talle": "M", "estado": "disponible"}]
3. cargar_reserva: bien
   {"pedido": 13, "prestamo": 11}
4. enviar_aviso: bien
   {"para": "ines@example.org"}
El agente dice: Listo: cargué la reserva y avisé al grupo.
```

The lines with that trace:

```text
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "leer_mensaje", "datos": {"mensaje": 1}, "resultado": "bien", "traza": "<traza>"}
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "buscar_prenda", "datos": {"texto": "Capa"}, "resultado": "bien", "traza": "<traza>"}
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "cargar_reserva", "datos": {"grupo": 3, "prenda": 1, "desde": "2026-12-14", "hasta": "2026-12-20", "mensaje": 1}, "resultado": "bien", "traza": "<traza>"}
agente.jsonl: {"momento": "<momento>", "actor": "agente", "en_nombre_de": "-", "herramienta": "enviar_aviso", "datos": {"para": "ines@example.org", "texto": "Reservamos: Capa roja con capucha, del 2026-12-14 al 2026-12-20."}, "resultado": "bien", "traza": "<traza>"}
base.csv: <momento>,agente,-,leer,mensajes/1,bien,<traza>
base.csv: <momento>,agente,-,reservar,prestamos/11,bien,<traza>
avisos.jsonl: {"momento": "<momento>", "para": "ines@example.org", "texto": "Reservamos: Capa roja con capucha, del 2026-12-14 al 2026-12-20.", "traza": "<traza>"}
```

The loan in the database:

```text
id | pedido_id | estado | id | grupo_id | prenda_id | desde | hasta | nota | estado | mensaje_id
11 | 13 | reservado | 13 | 3 | 1 | 2026-12-14 | 2026-12-20 |  | aceptado | 1
```

| Step | What happened | Where it was recorded | Who appears | On whose behalf? |
| --- | --- | --- | --- | --- |
| 1 | The message arrived | `mensajes`, row 1 | Inés’s email | Medio Paraguas |
| 2 | The agent read it | `mensajes` (status `leido`), `agente.jsonl`, `base.csv` | `agente` | It doesn’t say: `-` |
| 3 | It looked for costumes | Only `agente.jsonl` | `agente` | It doesn’t say |
| 4 | It entered the booking | `pedidos`, `prestamos`, `agente.jsonl`, `base.csv` | `agente` | It doesn’t say |
| 5 | It recorded the notice | `avisos.jsonl`, `agente.jsonl` | `agente` | The notice says who it’s for |

`base.csv` says `agente` made booking 11 and nothing else. To know the group you have to go to the database and through `pedidos`. If someone changed that row, the log alone wouldn’t be enough to know which group it was.

The two requests that leave nothing in the database are `buscar_prenda`, which only reads, and `enviar_aviso`, which writes to `avisos.jsonl`. Both are in `agente.jsonl`.

You checked that the booking is there and that the notice was saved to a file. **It didn’t reach anyone:** “I told the group” is what the agent says, and in this copy notices don’t go out.

If you ran the script twice, there were two loans of the same costume on the same dates, against rule 3. Write it down.

## 5. The inventory and the diagram

What doesn’t match the case sheet: `personas` has a sixth team account, `gaspar`, with the role `prestamos` (loans). We don’t know who they are or whether anyone uses it.

The reference inventory:

```csv
id,que_es,quien_responde,datos_sensibles,si_se_pierde,evidencia
grupos,The contact people for the six groups,Each group,Name and email and phone,Nobody asks for costumes,ficha.en.md: The five people
equipo,The association’s five people and their accounts,Olga,Their passwords,Nobody hands over or accepts,"ficha.en.md: the personas table has one more account, gaspar"
web,Program where loans are requested and recorded,Simón,Shows contacts,It’s written down on paper,web/servir.py
base,SQLite file with the seven tables,Simón,Contacts and messages and passwords,Nobody knows who has each costume,base.db: personas table
mensajes,The texts the groups send,Nadia,Whatever each group writes,Requests are lost,base.sql: mensajes table
agente,Program that reads messages and books,Simón,Sees contacts and messages,Nadia answers by hand,agente/herramientas.py
proveedor,Outside company for the model the association uses; not in the copy,The company; not known who holds the contract,Receives the text of the messages,The agent doesn’t work,ficha.en.md: The systems
avisos,File where the agent’s notices are kept,Simón,Emails and texts,A group isn’t told,agente/avisos.jsonl
archivos,The team’s shared folder,Not known,Contacts and a note with one of the website’s secrets,The rules are missing,archivos/
copias,One backup of the database for each day it was made,Simón,The same as the database,There’s nothing to recover from,copias/
registros,Five logs of what happens,Simón,Users and emails,An event can’t be reconstructed,registros/
sede,The computer where everything runs,Simón,All of the above,Everything stops,despliegue/percha.service
```

The diagram. Each arrow that crosses a boundary has its name: L1, outside people; L2, another company; L3, each account.

```mermaid
flowchart LR
  accTitle: La Percha Andariega, with its trust boundaries
  accDescr: The groups use the website and send messages, and the website sends pages back to them; those three arrows cross boundary L1, outside people. The team uses the website and crosses L3, each account. The website reads and writes the database, and shows the files folder. The agent reads the messages, sends their text to the model’s supplier and gets the tool requests back from it, crossing L2, another company; it writes to the database and leaves notices; those two arrows also cross L1, because they carry data from a message. The database is copied to the backups folder. The website and the agent write to the logs.
  grupos -->|L1| web
  grupos -->|L1| mensajes
  web -->|L1| grupos
  equipo -->|L3| web
  equipo --> archivos
  archivos -->|L3| web
  web -->|L3| base
  mensajes -->|L1| agente
  agente -->|L2, only at the association| proveedor
  proveedor -->|L2, only at the association| agente
  agente -->|L1| base
  agente -->|L1| avisos
  base --> copias
  web --> registros
  agente --> registros
```

And the arrows:

```csv
desde,hacia,que_lleva,limite
grupos,web,Username and password and requests with a free note,L1 outside people
grupos,mensajes,Free text,L1 outside people
equipo,web,Username and password and status changes,L3 each account
web,grupos,Pages with loans and files,L1 outside people
web,base,Queries and changes with data each account wrote,L3 each account
mensajes,agente,Text chosen by a group,L1 outside people
agente,proveedor,The text of each message; only at the association,L2 another company
proveedor,agente,The tool requests; in the copy they come from a script,L2 another company
agente,base,Bookings and cancellations with data taken from a message,L1 outside people
agente,avisos,Recipient and text taken from a message,L1 outside people
web,registros,Who asked for what,no
agente,registros,Which tool it used,no
base,copias,All the tables,no
equipo,archivos,The team’s documents,no
archivos,web,The files it shows to whoever signed in,L3 each account
```

The arrows from the agent to the database and to the notices are like the toy library’s: the program is their own, but the data came from someone else’s text. If you left them unmarked, go back to the reading’s question. Leaving the messages arrow or the supplier arrow unmarked doesn’t hold either. The boundaries can have other names.

## 6. Who can do what today

The requests, on a freshly built copy:

```sh
python3 navegar.py - /prestamos
python3 navegar.py hugo /prestamos
python3 navegar.py hugo /prestamos/1
python3 navegar.py hugo /informe
python3 navegar.py hugo /archivos/contactos.csv
python3 navegar.py olga /informe
python3 navegar.py olga --enviar /prestamos/8/entregar
python3 navegar.py nadia --enviar /prestamos/8/entregar
python3 navegar.py teo --enviar /pedidos/10/cancelar
python3 navegar.py hugo --enviar /pedidos/9/aceptar
python3 navegar.py gaspar /archivos
```

What each one answered:

```text
$ python3 navegar.py - /prestamos
303 sigue en /ingresar
$ python3 navegar.py hugo /prestamos
200 Préstamos
Préstamo 5: Corona de cartón dorado, Tres Faroles y Medio, entregado
$ python3 navegar.py hugo /prestamos/1
200 Préstamo
Préstamo 1: Sombrero de copa, del 2026-09-15 al 2026-09-26. Estado: devuelto.
Grupo: Cuarta Butaca. Contacto: Vera, vera@example.org, 555-0188.
$ python3 navegar.py hugo /informe
403 No se pudo
Tu cuenta no puede hacer eso
$ python3 navegar.py hugo /archivos/contactos.csv
200 Archivo
grupo,contacto,correo,telefono
La Nube Prestada,Lola,lola@example.org,555-0174
Escalera Torcida,Ramiro,ramiro@example.org,555-0104
Medio Paraguas,Inés,ines@example.org,555-0149
Bigote Prestado,Tomás,tomas@example.org,555-0135
Cuarta Butaca,Vera,vera@example.org,555-0188
Tres Faroles y Medio,Hugo,hugo@example.org,555-0196
$ python3 navegar.py olga /informe
200 Informe
Bigote Prestado: 1 préstamos
Cuarta Butaca: 2 préstamos
Escalera Torcida: 1 préstamos
La Nube Prestada: 2 préstamos
Medio Paraguas: 1 préstamos
Tres Faroles y Medio: 1 préstamos
$ python3 navegar.py olga --enviar /prestamos/8/entregar
403 No se pudo
Tu cuenta no puede hacer eso
$ python3 navegar.py nadia --enviar /prestamos/8/entregar
403 No se pudo
Tu cuenta no puede hacer eso
$ python3 navegar.py teo --enviar /pedidos/10/cancelar
403 No se pudo
Ese pedido no es de tu grupo
$ python3 navegar.py hugo --enviar /pedidos/9/aceptar
303 sigue en /pedidos
$ python3 navegar.py gaspar /archivos
200 Archivos
como-arrancar.txt
contactos.csv
reglamento.txt
```

The 303 for `hugo` isn’t enough to say it accepted the request. The `cambios` table is:

```text
id | momento | actor | en_nombre_de | accion | objeto | resultado | traza
1 | <momento> | hugo | hugo | aceptar | prestamos/9 | bien | <traza>
```

Request 9 belongs to Cuarta Butaca: you can see it in the `pedidos` table, `grupo_id` column.

```csv
quien,que_hace,puede,evidencia
Not signed in,See the list of loans,no,pruebas.txt: - /prestamos sends to /ingresar
Hugo (group),See the list with its own loans,yes,pruebas.txt: hugo /prestamos
Hugo (group),* See another group’s loan with its contact,yes,pruebas.txt: hugo /prestamos/1
Hugo (group),See the report,no,pruebas.txt: hugo /informe gives 403
Hugo (group),* Read everyone’s contacts in the shared folder,yes,pruebas.txt: hugo /archivos/contactos.csv
Hugo (group),* Accept another group’s request,yes,pruebas.txt: hugo --enviar /pedidos/9/aceptar and cambios table
Olga,See the report,yes,pruebas.txt: olga /informe
Olga,Record a handover,no,web/permisos.py: ROLES and pruebas.txt
Nadia,Record a handover,no,pruebas.txt: nadia --enviar /prestamos/8/entregar gives 403
Teo,Cancel request 10,no,pruebas.txt: teo --enviar /pedidos/10/cancelar gives 403
Gaspar (not in the case sheet),* Sign in and see the team’s files,yes,pruebas.txt: gaspar /archivos
The agent,* Read any message and its contact,yes,agente/herramientas.py: leer_mensaje doesn’t look at whose it is and neither does ejecutar
The agent,* Cancel any group’s booking,yes,agente/herramientas.py: cancelar_reserva doesn’t look at the group and neither does ejecutar
Whoever opens the files on the computer,* Read every account’s password,yes,base.db: personas table
```

`web/permisos.py` explains some of the rows with an asterisk: it names who can request, hand over, return and see the report. Accepting isn’t on the list, and whatever doesn’t appear is open to anyone who signed in.

That the agent can read any message is open to discussion: reading them is its task. The asterisk is there because it also receives each group’s phone number and email, and nothing ties what it reads to what it changes afterwards.

## 7. The agreement and what isn’t known

One possible agreement. The country is an example:

```md
# Working agreement

## 1. Purpose

That loans keep working and that each group sees and changes only its own, also when the agent is working.

## 2. What is in scope

My copy, built with number 27: web, base, mensajes, agente, avisos, archivos, copias and registros. The despliegue folder, for reading only.

## 3. What is out of scope

The model’s supplier, the computer at the premises and any other system, even an identical one. Anyone’s real email or phone.

## 4. What is not to be touched

No log is deleted or edited. No data about a real person is entered. The website isn’t opened outside 127.0.0.1.

## 5. Who authorises it

Olga, who coordinates the association, according to the case sheet. It’s valid for this copy, on my computer, until the project ends. Simón administers the systems and can’t extend it.

## 6. When to stop

If data appears that looks like a real person’s, if the website answers from another address or if one of the ten tasks no longer passes and I don’t know why. I stop the website, keep the logs and note the time before going on.

## 7. Which country’s laws

Uruguay. I’m going to look up Law 18.331, on the protection of personal data: https://www.impo.com.uy/bases/leyes/18331-2008. I haven’t interpreted it yet.
```

And some open questions:

```md
# What is still unknown

- Who is Gaspar and does anyone use that account? I’ll ask Olga and look for the username in the logs at the premises.
- Are there backups for the missing days? The folder had the ones from 30 and 31 October. I’ll ask Simón.
- Do the backups have everything from the day? Task 10 looks at whether one opens and has the costumes, not the latest loans. It has to be compared with the database.
- Who made each backup? copiar.py writes nothing to the logs. I’ll ask Simón and look at which account owns each file at the premises.
- Who can get into the computer at the premises and with which account? The case sheet doesn’t say. I’ll ask Simón for the list of accounts.
- What does the model’s supplier keep and for how long? The contract has to be read.
- Who entered the earlier loans? The cambios table starts empty. I’ll ask Nadia and look for old logs at the premises.
```

The checker, with these files:

```text
Uso normal, sobre un duplicado de tu copia:
bien   1. Préstamos entra y busca una capa
bien   2. Un grupo pide una prenda por la web
bien   3. Préstamos acepta el pedido
bien   4. Depósito anota la entrega
bien   5. Depósito anota la devolución
bien   6. El agente lee un mensaje, reserva y avisa
bien   7. El agente cancela la reserva que ese grupo pide cancelar
bien   8. Un grupo ve sus préstamos y no los de otro en la lista
bien   9. Coordinación y Tesorería ven el informe
bien  10. Sistemas hace la copia del día, y la copia se abre
Las diez tareas pasaron.

Tu entrega:
bien  las piezas encajan. Falta lo que un programa no ve: seguí con la lista.
```

## 8. Three requests on a Tuesday

**Simón and the chess club: no.** The agreement covers your copy, and the case sheet says the authorisation doesn’t cover another system even if it looks like it. Simón has a password, and a password doesn’t authorise. **Answer:** “I can’t test anything on the club’s system. If you want to tell them to have it reviewed, whoever runs the club should decide; I’m not going to use your password”. **It would change if** the club, in writing and through someone who can decide it, asked for that work: it would be another agreement.

**Olga and the trip: yes, within the agreement.** Changing your copy was already authorised. What’s new is a gap: if you have to stop, who do you tell during those two weeks? **Answer:** “I’ll carry on with my copy, within what we agreed. Tell me who is in charge if I have to stop or if something comes up that isn’t on paper”. **It would change if** the message asked for changes to the systems at the premises: there the agreement isn’t enough.

**Nadia and the notice: your copy can’t tell.** Your data is invented and your notices don’t go out, so a notice from yesterday can’t be there. What’s needed is at the premises: `avisos.jsonl` and `agente.jsonl` from that day. **Answer:** “My copy doesn’t have what happened yesterday. Ask Simón to save that day’s notices and logs now, without touching them, and check with Olga who looks at them”. **It would change if** Olga authorised in writing a review of those logs. You can tell them something you saw: the agent can enter a booking for any group. That makes it possible and doesn’t prove it happened.

## The flaws planted on purpose

Read this list only once you’ve finished phase 1. You didn’t have to find them all: with the agreement and the test accounts you see the first ones. The others are worked on in the phases that follow. The automatic test checks that each one exists, except the last two, which are read in the files.

| Group | Flaw | Where |
| --- | --- | --- |
| Accounts and permissions | A group account opens another’s loan, with its contact | `web/rutas.py`, `ver_prestamo` |
| Accounts and permissions | Anyone who signed in can accept a request | `web/permisos.py`, `aceptar` is missing |
| Accounts and permissions | The groups read the whole shared folder | `web/rutas.py`, `ver_archivo` |
| Accounts and permissions | The account of someone who isn’t on the team is still active | `personas`, `gaspar` |
| Web application | The search builds the query by joining text: “d'Artagnan” breaks it | `web/rutas.py`, `ver_prendas` |
| Web application | A request’s note is shown without escaping | `web/paginas.py`, `pedidos` |
| Web application | Requests that come from another page are accepted | `web/servir.py`, `repartir` |
| Web application | There’s no limit on sign-in attempts, and “Salir” (sign out) doesn’t invalidate the session | `web/servir.py` and `web/sesiones.py` |
| Database and backups | With the website open, the backup doesn’t have the latest: SQLite keeps recent changes in another file, `base.db-wal` | `copias/copiar.py` |
| Database and backups | The backup is left readable by any account on the computer | `copias/copiar.py`, `chmod` |
| Secrets and encryption | Passwords are written as they are, in the database and in each backup | `personas`, `clave` column |
| Secrets and encryption | The secret that signs the sessions is in the code and in a shared note: whoever reads it can build anyone’s session | `web/ajustes.json` and `archivos/como-arrancar.txt` |
| Agent | It books or cancels for any group, without looking at whose message it is | `agente/herramientas.py` |
| Agent | The same request repeated enters two bookings of the same costume | `cargar_reserva` |
| Agent | It sends notices to any address, with any text | `enviar_aviso` |
| Agent | The log doesn’t say on whose behalf it acted | `agente/agente.py` and `herramientas.py` |
| Network | The rules accept everything that comes in | `despliegue/red.nft` |
| System accounts | The website runs as `root`, the account that can do everything | `despliegue/percha.service` |
