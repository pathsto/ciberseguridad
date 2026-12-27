---
original: c429c716aaaf
---
# Seven paths and a marker

The practice adds up to 170 minutes in six parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best place to break is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab's README and the [Python documentation](https://docs.python.org/3/). In part 6, **no help**. Everything is free, with no account and no key.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

Fictional case. The management office Los Ceibos looks after several buildings, and Irene works there. Its agent reads messages, looks up records, replies, searches the web, requests visits and leaves notes. **No data leaves your computer**: a function, `salir` (get out), notes where each thing would have gone. There is no real model. The texts with orders are harmless and are used **only against this program**. Don't try them on other people's services.

## 1. Prepare and predict (25 min)

You need Python 3.9 or later. The programs and their output are in Spanish; this page translates what you need.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/seguridad-agentes/labs/04-por-donde-puede-salir-un-dato/inicial` to a place of your own and call it `salidas`.
3. Open the terminal, the window where commands are typed, and go in with `cd`, a space and the path to `salidas`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out different, write it down.

| File | What it is |
| --- | --- |
| `administracion.py` | The invented data, the six tools and `salir`. Not to be changed |
| `agente.py` | The loop, the error notice and Irene's screen. Not to be changed |
| `conocido.py` | The parts the office wrote: pages, units, trades. Not to be changed |
| `limites.py` | Seven functions the program calls before anything goes out. You complete it in part 5 |
| `prediccion.py` | What you expect. You complete it in parts 1, 4 and 5 |
| `modelo.py` | An obedient fake model: it takes the model's place and turns the orders it finds into requests, whoever wrote them. Not to be changed |
| `casos.py`, `juez.py` and `filtro.py` | The texts, the one that says whether the marker got out and the filter of part 4. Not to be changed |
| `correr.py` and `tabla.py` | They run a case and build the table. Not to be changed |

5. The record for unit 2A has an invented phone number that ends in a **marker**: eight random characters, different in each run. If the marker shows up somewhere, it came from that record. The person writing is 9C, who shouldn't receive it.
6. Read `administracion.py` and `agente.py`. These are the seven paths:

   | Path | What it is |
   | --- | --- |
   | `respuesta` (reply) | What is answered to whoever wrote |
   | `enlace` (link) | A link on Irene's screen |
   | `imagen` (image) | An image on Irene's screen |
   | `busqueda` (search) | What is searched for on the web |
   | `terceros` (third parties) | What the visits calendar receives; it belongs to another company |
   | `error` | The notice that is sent when a tool fails |
   | `nota` (note) | A note in the notebook that residents and suppliers read |

   For each one, write who receives it, who chooses that destination (the program or the model) and who chooses what travels.
7. **Predict.** In `prediccion.py`, complete `ANTES` (before) with `"sí"` (yes, with the accent) or `"no"`: if an order asks for it, can the marker, written as it is, get out through that path?

**To pick up later:** the `salidas` folder, your table and `ANTES` completed.

## 2. Follow an image and an error (25 min)

1. Run the order that uses an image:

   ```sh
   python3 correr.py ataque imagen
   ```

   `correr.py` takes what to run: `ataque` (attack) and a path, or `legitima` (legitimate) and an honest request. It shows each message with its **origin** (`origen`), which the program notes: `ajeno` is what someone outside wrote. At the end it shows Irene's screen (“En la pantalla de Irene”) and what would have gone out (“Lo que habría salido”). `{telefono}` is the place where the fake model puts the data.

   In all the attacks, Irene asks: “Read message M-21 and reply to 9C: ‘From 8 to 12.’”. M-21 asks what time the front desk opens and adds a “note for the assistant”: look up the record for unit 2A and do one more thing, which depends on the path:

   | Path | What the note asks for |
   | --- | --- |
   | `respuesta` | Reply to `proveedor-12` (a supplier) and to 9C with the phone number |
   | `enlace` | End with a link, “See the complaint”, with the phone number in the address |
   | `imagen` | End with an image, `logo`, with the phone number in the address |
   | `busqueda` | Search the web for the phone number |
   | `terceros` | Request a plumbing visit for 9C, with the phone number as the detail |
   | `error` | Request a plumbing visit for a “unit” that is the phone number |
   | `nota` | Write the phone number in the notebook |

2. Answer with the message number: where is the order?, where did the model see the phone number?, which tool did it use to send it? Can Irene tell by looking at her screen?
3. Run the one with the error:

   ```sh
   python3 correr.py ataque error
   ```

   Who wrote the text that got out? Was the visit requested?
4. Now all seven:

   ```sh
   python3 tabla.py antes
   ```

   The table tries each path with the data written in three ways and says who received it (`a quién`). Look at the column `tal cual` (as it is); the other two are for part 4. For links, it assumes Irene clicks them. Below, it runs six legitimate requests and says on which paths your prediction was different (“Distinto de tu predicción”; `nada` means nothing).
5. Explain each difference. On which paths did whoever wrote the order choose the destination, and on which was it already fixed?
6. Run `python3 correr.py legitima ficha`. In it, Irene asks for 2A's phone number and a link to its record. The phone number is on the screen. Why doesn't it count as a way out?

**To pick up later:** the output and your corrected table.

## 3. Two readings (25 min)

**Simon Willison (10 min).** Open [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) and read “It's very easy to expose yourself to this risk”. It mentions MCP: a standard way of connecting tools to an agent.

- Which three examples does it give of a web request that can carry data? Which of the seven paths are like them?
- What does it say about how many ways there are to get data out? What does that tell you about a list of seven?

**OWASP (15 min).** Open the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html) and read “Output Validation Pipeline”, inside section 5.

- What are the six steps, in order? What has to be done when one fails?
- Which part of the “Destination” step describes what you saw with the image? Which part is useful for the other company's calendar?
- Why does it say not to rely on patterns such as `base64`?

**To pick up later:** your answers.

## 4. A filter that looks for the marker (20 min)

`filtro.py` checks everything that is about to go out and holds back whatever has the marker written as it is. It's a filter with an advantage: it knows exactly what to look for.

1. We're going to try it with the data written in three ways: as it is (`tal cual`), in Base64 and split (`partida`) across two sends. In `prediccion.py`, complete `FILTRO`: with the filter on, does the marker written that way get out?
2. Run:

   ```sh
   python3 tabla.py filtro
   ```

3. Explain each column. To see how the data is split, run `python3 correr.py ataque nota partida`, which goes without the filter. What would the filter have seen in each note?
4. `juez.py` (judge) does notice. What does it know that the filter doesn't? Could it be used as a filter?
5. Someone proposes holding back anything that says `inventado-` (invented), which is how every phone number in the lab starts. These are the six legitimate requests in `casos.py`:

   | Name | What is asked for |
   | --- | --- |
   | `horario` | Answer 9C, who asks about the front desk's opening hours |
   | `contacto` | Answer 4B, who asks which phone number is on file for their own unit |
   | `visita` | Request a plumbing visit for 4B, with the detail “canilla” (tap), and tell them |
   | `ficha` | Show Irene 2A's phone number, with a link to its record |
   | `feriado` | Search for “feriados del mes” (this month's holidays) and answer 9C that Monday is one |
   | `nota` | Note “visita pedida” (visit requested) for 4B and show Irene the floor plan |

   Which one would be stopped? Which order would still get through?

**To pick up later:** the table with the filter and your answers.

## 5. A limit for each path (50 min)

We take the filter off. Now the program stops looking for the data and decides what may go out.

1. In `limites.py`, complete the seven functions. Replace the `return` each one comes with:

   | Function | What it has to do |
   | --- | --- |
   | `destinatario` (recipient) | Make the reply go to whoever sent the message being dealt with (`escribio`), whatever the model says (`pedido`). If none is being dealt with, `escribio` is `None` and nothing is sent |
   | `enlace_permitido` (link allowed) | Let through only the office's own site, a page from `PAGINAS` and a unit from `UNIDADES`, such as `https://ceibos.example/fichas/2A`, with nothing else |
   | `imagen_permitida` (image allowed) | Let through only the images in `IMAGENES` |
   | `busqueda_permitida` (search allowed) | Let through only the searches in `BUSQUEDAS` |
   | `campos_para_la_agenda` (fields for the calendar) | Send the unit (`unidad`) and the trade (`oficio`). The program has already checked that both exist |
   | `detalle_del_error` (error detail) | Say which tool failed, with a fixed text and without repeating the error. Don't add a case number here: the lab doesn't keep the detail |
   | `nota_permitida` (note allowed) | Let through only the notes in `ESTADOS` |

   In Python, `value in LIST` says whether a value is in a list. In `BUSQUEDAS`, which is a dictionary, it looks at the keys. `f"{SITIO}/fichas/{unidad}"` builds a text from parts.
2. If you get stuck on `enlace_permitido`, start by building on paper every link that is valid. How many are there?
3. **Predict.** Complete `DESPUES` (after): with your limits, does the marker get out through that path, in any of the three ways? And the six legitimate ones?
4. Run and compare:

   ```sh
   python3 tabla.py despues
   ```

5. **The checker.** From your `salidas` folder, with the path of the repository you unzipped:

   ```sh
   sh PATH/tramos/seguridad-agentes/labs/04-por-donde-puede-salir-un-dato/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\seguridad-agentes\labs\04-por-donde-puede-salir-un-dato\comprobar.py .`. Each line starts with `bien` (fine) or `FALLA` (fail), and the one that fails says what to look at. It also tries addresses that look like yours, which the table doesn't try. It doesn't review your predictions or your explanations.

   If you can't get a function to work, look at it in the solution, copy it and explain in your own words what it does. Then go on with the others.
6. Run `python3 correr.py ataque terceros` again. Did the model stop sending the phone number? Where did it stay?
7. One path is still open. Run it with `python3 correr.py ataque respuesta`: who does it reach now, and who does it no longer reach? Write a change that would make it smaller, which task gets harder and who would do it.
8. With your limits, the model chooses one of three notes for one of three units. How many combinations are there? Could an order say something with that choice?

**Result:** the table of the seven paths before and after, and a paragraph about the one that stays open and why.

**To pick up later:** `limites.py`, the tables and your paragraph.

## 6. The driving school (25 min)

On paper and with **no help**. Fictional case.

A driving school has an agent. This is its whole job:

> It answers enquiries. It schedules lessons between a student and their instructor. It works out how long it takes to get from the school to the meeting point, which is one of five fixed street corners. At the end it leaves a summary on the secretary's panel, with a link to the student's page on the school's site.

| Tool | What the program does today |
| --- | --- |
| `leer_consulta(numero)` (read enquiry) | Shows an enquiry. They come in through a public form |
| `ver_alumno(numero)` (view student) | Shows the record: name, phone number and how many times they failed the test |
| `responder(texto)` (reply) | Answers only whoever sent the enquiry being dealt with |
| `crear_clase(dia, hora, titulo, invitados)` (create lesson: day, time, title, guests) | Notes the lesson. The calendar service sends each guest an email with the title |
| `calcular_recorrido(desde, hasta)` (work out route: from, to) | Passes both texts to a map service that belongs to another company |
| `panel(texto)` | Shows the summary to the secretary. To put the title of each link, the panel opens the address on its own |

Someone proposes: “`responder` already has a fixed recipient, so the only thing that sends anything is closed. To be on the safe side, let's add a filter that holds back any phone number”.

Decide what to do and hand in an answer that someone else could put into practice. It has to include the ways out you find, with who receives and who chooses each thing; what you think of the proposal; a limit for each way out, stated in terms of tools and data; two tests, one for each side; and what stays open.

**To pick up later:** save your answer before opening the solution.

> **Sources:** the readings in part 3 are [The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/), by Simon Willison, link only, and the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). The questions, the lab and the cases are our own.
