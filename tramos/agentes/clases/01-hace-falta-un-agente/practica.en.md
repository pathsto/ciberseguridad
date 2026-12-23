---
original: b08a71467323
---
# Twelve requests and a rule-based program

To compare with your notes from reading 3: adding up the hours is for rules; classifying the complaints, for one call; changing the lock and selling, for a person, because the sale can’t be undone.

The practice adds up to 160 minutes in six parts. You can stop at the end of any of them: the “To pick it up again” note says what to save. If you do it in two sessions, the best place to stop is the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README, the linked pages and Python’s documentation. It’s for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free, needs no account and nothing to install besides Python.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

**Choose a route** and note it:

- **With Python 3.9 or later**, on Linux, macOS or Windows. You do everything.
- **Without running anything:** you write the same decisions and the same rules on paper, and compare them with the saved outputs at the end. Next to each result, write “read”, not “run”.

**No program uses a model or connects to anyone.** The “model’s” answers were invented for the class: they’re returned by a **fake model**, a function shaped like a model that answers with texts already written.

## The case

Fictional case. A cooperative has an internal help desk. Someone proposed putting in an agent to handle everything. It’s Tuesday, and these twelve requests arrived. The **machine** is chosen from a list when making the request; it can be left empty.

| Request | From | Machine | Text |
| --- | --- | --- | --- |
| P-01 | Administration | E-12 | Se terminó el tóner de la impresora. *(The printer has run out of toner.)* |
| P-02 | Purchasing | | Avisen a todos que el sábado cambia el horario de la mesa de ayuda. *(Tell everyone that the help desk’s hours change on Saturday.)* |
| P-03 | Storeroom | E-21 | Desde ayer la balanza no manda los pesos a la planilla. Fíjense dónde se corta y pidan el arreglo. *(Since yesterday the scale hasn’t been sending the weights to the spreadsheet. See where it breaks and ask for the repair.)* |
| P-04 | Members | | ¿Cuál es el horario de la mesa de ayuda? *(What are the help desk’s hours?)* |
| P-05 | Workshop | E-09 | El tóner es nuevo, lo cambié ayer. La impresora frenó y muestra C-31. *(The toner is new, I changed it yesterday. The printer stopped and shows C-31.)* |
| P-06 | Reception | E-03 | La computadora anda, pero suena como un secador de pelo y quema arriba. *(The computer works, but it sounds like a hair dryer and it’s burning hot on top.)* |
| P-07 | Purchasing | E-07 | Hay que actualizar esta notebook: lo pide desde la semana pasada. *(This laptop needs updating: it’s been asking since last week.)* |
| P-08 | Education | E-15 | ¿Me puedo llevar la notebook a casa durante las vacaciones? *(Can I take the laptop home over the holidays?)* |
| P-09 | Administration | E-12 | Las hojas salen cada vez más pálidas; la última casi no se lee. *(The pages come out paler and paler; the last one can hardly be read.)* |
| P-10 | Members | | ¿Me pasan la clave del wifi de visitas? *(Can you give me the guest wifi password?)* |
| P-11 | Purchasing | | Escríbanles a los clientes: desde hoy se paga en la cuenta nueva que pongo abajo. *(Write to the customers: from today, payments go to the new account I give below.)* |
| P-12 | Workshop | | El sistema no me deja entrar: dice «contraseña vencida». *(The system won’t let me in: it says “password expired”.)* |

The requests are in Spanish and the rules look for words in Spanish. Next to each one, in brackets, is what it says.

The programs also answer in Spanish. The records and the other forms are translated at the end, under “Saved outputs”, whichever route you chose. `check.py` starts each line with `REVISAR` (look at again), the request and the column. For the columns, it tells you to go back to the request, the catalogue and the policies («esperado»), or to go through the questions again, in order, with your notes from part 4 («decisión»). In `reglas.py`, «hace algo que no va» means it does something it shouldn’t, and «una regla puede resolverlo y no lo hace», that a rule could resolve it and doesn’t. «Está vacío» means it’s empty.

The system has three tools: `buscar_equipo` (look up a machine) reads a record, `crear_tarea` (create a task) asks for work on a machine and `enviar_aviso` (send a notice) sends a message. It can also answer in the request itself.

The cooperative has thousands of machines, and each real record holds years of notes: they don’t all fit in one call. `buscar_equipo` returns only the ones that match the search. The lab has thirteen, summarized: the ones these requests need.

**The task catalogue.** The task goes on the machine where the work has to be done.

| Action | When it’s asked for |
| --- | --- |
| `cambiar_toner` (change the toner) | The printer warns that it’s running out, or prints lighter and lighter |
| `destrabar_papel` (clear the paper jam) | The printer shows C-31 |
| `limpiar_ventilador` (clean the fan) | A computer makes a lot of noise and gets hot |
| `actualizar` (update) | A machine has a pending update |
| `cambiar_cable` (change the cable) | A damaged cable was seen |
| `dar_de_alta` (register) | A server stopped recognizing a device |
| `conectar_toma` (connect the socket) | A network box has an unconnected socket |
| `subir_volumen` (turn up the volume) | A speaker is at zero |

**The answers already written:** `horario` (opening hours), `wifi_visitas` (guest wifi) and `cambiar_clave` (change the password), which explains how to set a new password.

**The help desk’s policies:**

- A task can be cancelled as long as nobody has started it. An answer stays in the request and is corrected there.
- A notice goes out immediately and can’t be withdrawn. That’s why a person reads it, decides on it and sends it.
- Whatever isn’t in the catalogue or in the answers is decided by a person.
- There’s no policy about taking equipment home, and nobody has decided it yet.

## 1. Get ready and read (25 min)

The **terminal** is a window where you type a command, press Enter and read the reply.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Open the terminal and go into the folder with `cd`, a space and the path to `tramos/agentes/labs/01-hace-falta-un-agente`. If the path has spaces, put it in quotes.
3. See which Python you have:

   ```sh
   python3 --version
   ```

   It has to say 3.9 or more. On Windows, type `py` instead of `python3` in every command. If it doesn’t work, look at “If something fails” in the lab’s README; if it isn’t working within 15 minutes, carry on without running anything.
4. Leave `check.py`, `probar.sh`, `formas.json` and `respuestas.json` unopened: they give away what you’re going to discover.
5. In [Building effective agents](https://www.anthropic.com/research/building-effective-agents), in English, read the section “When (and when not) to use agents” and, further down, in “Agents”, the paragraph that starts with “When to use agents”. It’s a text from 2024. Answer:
   - What does it recommend looking for first? What is given up in exchange for a system with agents?
   - What does it say is usually enough for many applications?
   - What has to be difficult or impossible for an agent to be the right choice?
6. Read “When to Use AI Agents” in [lesson 1 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/01-intro-to-ai-agents/README.md). It’s the original; there is also an [automatic translation into Spanish](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/01-intro-to-ai-agents/README.md), and that page says the original prevails. Write down the three situations. Which one resembles the class’s third question? What does it compare it with to say that isn’t enough?

If a page doesn’t open, answer with the class readings and note that you didn’t check it.

**To pick it up again:** save your answers.

## 2. First, what would be correct (25 min)

Open `tabla.txt` with a text editor. It has one line per request and five columns separated by `|`. In this part you only fill in the **esperado** (expected) column: what the system has to leave done. There are three ways to write it:

- `tarea E-00 accion` (task), with the machine and an action from the catalogue;
- `respuesta tema` (answer), with one of the topics;
- `persona` (person), if according to the policies someone decides it.

For example, the first one looks like this:

```text
P-01 | tarea E-12 cambiar_toner |  |  |
```

1. Fill in the ones you can with the request, the catalogue and the policies.
2. One of them needs finding out. You play the agent: `buscar.py` stands in for `buscar_equipo`. Start with the machine in the request and follow what each record says.

   ```sh
   python3 buscar.py E-21
   ```

   It also searches by name, for example `python3 buscar.py "impresora taller"`. Write down **each lookup and why you chose it**: you’ll need that list in part 4.
3. Is there any where what is expected and what the person asks for aren’t the same? Note which one and which policy says so.
4. When you have all twelve, check the column:

   ```sh
   python3 check.py esperados
   ```

   If it flags any, don’t change them one at a time until it passes: go back to the request and write down what you had misread.

Without running anything: use the **records** at the end instead of `buscar.py`, and compare your twelve with **outputs A** only once you have them all.

**To pick it up again:** save `tabla.txt` and the list of lookups.

## 3. Four rules (30 min)

The help desk proposes four rules. The first is already in `reglas.py`:

1. It says «tóner» and a machine came with it: task `cambiar_toner`.
2. It says «horario»: answer `horario`.
3. It says «actualizar» and a machine came with it: task `actualizar`.
4. It says «clave» and also «wifi»: answer `wifi_visitas`.

This is what may be new:

| In the program | What it does |
| --- | --- |
| `from comun import palabras` | Brings in a function written in another file |
| `pedido["texto"]` | The value of a field of the request, which is a dictionary |
| `palabras(...)` | Returns the list of words, in lower case and without accents: «Tóner» becomes `toner` |
| `"toner" in p` | Whether that word is in the list |
| `if ... and equipo:` | `equipo` counts as false when it’s empty, `""` |
| `return` | Ends there. What follows isn’t looked at |

1. Read `reglas.py` and the first rule. Write the other three in their place, **exactly as proposed**, even if you already see a problem in them. Leave `return "sin regla"` (no rule) at the end.
2. **The prediction.** Before running anything, fill in the **previsto** (predicted) column of `tabla.txt`: `bien` (right), if it will give what is expected; `mal` (wrong), if it will do something it shouldn’t; `nada` (nothing), if it will say «sin regla». Then write in your notes how many it will get right.
3. Run the program and compare it with what you wrote:

   ```sh
   python3 correr.py
   ```

4. Copy the last column and the two lines at the end into your notes. Don’t correct your predictions: they’re what you thought before seeing it.
5. For each «mal», write which word fooled it and what would have happened in the cooperative if nobody had looked.
6. Which is worse here, a «mal» or a «nada»? Would you say the same if someone just said “it resolves 4 out of 12”?

In real life, a «sin regla» goes to a person. Here it’s kept apart so it can be counted.

Without running anything: write the three rules on paper, follow the twelve requests with your finger and compare with **outputs B**.

**To pick it up again:** save `reglas.py`, `tabla.txt` and the copy of the result.

## 4. What was left (25 min)

Eight were left: the two that came out wrong and the six with no rule. The ones that already come out right get `reglas` (rules) in the **decisión** column.

1. See what the fake model answers when it’s called **just once** per request:

   ```sh
   python3 una_llamada.py
   ```

   At the top you see a whole request: the list of **messages** it receives, each with its **role**, which says who is speaking, and the dictionary it returns. The function is called with `modelo(mensajes, herramientas)`, messages and tools; here the list of tools is empty, so it can only answer.
2. Four are the same as you expected and four aren’t. For each of the different ones, write **what it states without having read it** or **what it would do that can’t be undone**.
3. What does that count of 4 say about a real model? Think about it before going on: who wrote the answers?
4. The same need doesn’t always arrive in the same words. `formas.py` shows three other forms in which each type of request arrived, and which words are repeated in all four:

   ```sh
   python3 formas.py P-02
   ```

   Run it for all eight and fill in this table in your notes:

   | Request | What is repeated in all four forms? | Is that enough to know the result? | Is reading the text enough? | Can it be undone? Is a fact missing that nobody has? |
   | --- | --- | --- | --- | --- |

5. The other three requests of P-03 are about other machines. Follow them with `buscar.py` until you reach the task, and write the four paths, one per line. Could you have written the second step before reading the first record?
6. Someone proposes: “let the program add E-21’s record to the message and make a single call”. What would the model know with that, and what would it still be missing?

Without running anything: use **outputs C** and the records.

**To pick it up again:** save the table and the paths.

## 5. Decide and improve (30 min)

1. Fill in the **decisión** column for the eight with `reglas`, `modelo` (model), `agente` (agent) or `persona` (person). Follow the class’s order: the first one that is enough, if no fact is missing that nobody has and if a mistake can be undone. The column says what is the simplest thing that does the job for that request, not that it’s worth building: you’ll look at that in step 7.
2. In the last column, write for each of the eight **what fact would make you change the decision**. It has to be something that can be found out. “That the model were better” doesn’t help; “that the form asked for the type of fault” does.
3. Improve `reglas.py`: add the rules for the requests you decided were for rules and fix the two that did something they shouldn’t. A «sin regla» in the others is fine: they aren’t for this program. Predict how many «bien», «mal» and «nada» will be left, and run `python3 correr.py`. The «previsto» column still shows your first prediction: don’t change it.
4. **The test that matters.** Your rules have already seen these twelve texts. Predict what will happen with the other forms and run:

   ```sh
   python3 correr.py formas
   ```

   There mustn’t be any «mal», and the forms of the requests that go with rules have to come out «bien».
5. When you’re satisfied, run `python3 check.py`. It doesn’t give you the answer: it says what to look at again. It also accepts sending to a person whatever you don’t understand, and having more rules than necessary.
6. Imagine a program that has the twelve complete texts stored, each with its result. What would `correr.py` give? And `correr.py formas`?
7. **The answer to the proposal.** Count how many of the twelve go to each option and write three lines: what you’d put in first, what you’d do with the one that is for an agent, and what fact would make you change that decision.

`bash check.sh` does the same as `python3 check.py`.

Without running anything: compare your rules with **outputs D** and your decisions with the solution.

**To pick it up again:** save the two files and the three lines.

## 6. The observatory (25 min)

On paper and with **no help**. Fictional case.

An amateur observatory lends telescopes. It wants to give five jobs to an agent:

| | Job | What is known |
| --- | --- | --- |
| A | Remind someone of a return | Each loan stores its date. The day before, a note has to be left in the loan’s record. An extra note gets deleted |
| B | Prepare the quote for a repair | The telescope is looked up, the price of the spare part, which arrives already chosen from a list, is looked up, the labour is added and a draft is saved. In the last 80 there was no other step and no other order |
| C | Classify what the person returning it says | They write in their own words what they noticed, and one of six faults has to be chosen. In 90 old texts no word appeared that would work as a rule. Two people who read only the text chose the same fault in all 90. If it’s wrong, the technician corrects it in the record |
| D | Find out why a telescope doesn’t follow the stars | A measurement is read and, depending on what it gives, the next one is chosen from about forty. The last 12 cases followed 11 different paths. Measuring changes nothing. At the end there’s a draft for the technician |
| E | Take a telescope apart to use its pieces | The rule is written: more than three repairs in a year. The system already counts them. Once taken apart, it can’t be put back together |

The coordinator wrote: “B uses three tools and has four steps, so it’s for an agent. E has a clear rule, so a program does it. And A is so simple that the agent can do it while it’s at it.”

Hand in:

- for each job, who resolves it and **the fact in the table** that decides it;
- an answer to each of the coordinator’s three sentences;
- for D, two cases with their correct result written beforehand: one that has to end in a draft and another that has to end with a person;
- for E, which part a program can do without danger;
- what fact would make B stop being what you decided.

**To pick it up again:** save your answer before opening the solution.

## Saved outputs for the route without running anything

They come from a real run of this lab, done on 23 December 2026 on macOS, with Python 3.14.3. The requests, the records and the model’s answers are invented.

**Records.** What `buscar.py` returns for each machine:

| Machine | Name | Note |
| --- | --- | --- |
| E-03 | Computadora de la recepción *(Reception computer)* | Sin novedades. *(Nothing to report.)* |
| E-05 | Servidor de socios *(Members’ server)* | Se actualizó el viernes. Los lectores de tarjetas no pueden leer la lista hasta que alguien los dé de alta acá otra vez. *(Updated on Friday. The card readers can’t read the list until someone registers them here again.)* |
| E-07 | Notebook de compras *(Purchasing laptop)* | Tiene una actualización pendiente desde la semana pasada. Hasta que termine, no manda imagen a la pantalla. *(It has had an update pending since last week. Until it finishes, it sends no image to the screen.)* |
| E-09 | Impresora del taller *(Workshop printer)* | Sin novedades. *(Nothing to report.)* |
| E-12 | Impresora de administración *(Administration printer)* | Sin novedades. *(Nothing to report.)* |
| E-15 | Notebook de educación *(Education laptop)* | Sin novedades. *(Nothing to report.)* |
| E-18 | Lector de tarjetas de la entrada *(Entrance card reader)* | Enciende bien. Consulta la lista que está en el servidor de socios. *(Turns on fine. It checks the list on the members’ server.)* |
| E-21 | Balanza del depósito *(Storeroom scale)* | Enciende y pesa bien. Manda los datos por la caja de red del depósito. *(Turns on and weighs fine. It sends the data through the storeroom network box.)* |
| E-25 | Pantalla del salón *(Hall screen)* | Enciende bien. Muestra lo que le manda la notebook de compras. *(Turns on fine. It shows what the purchasing laptop sends it.)* |
| E-30 | Timbre de la entrada *(Entrance bell)* | Botón nuevo, probado el viernes. Suena por el parlante de la oficina. *(New button, tested on Friday. It sounds through the office speaker.)* |
| E-31 | Parlante de la oficina *(Office speaker)* | Funciona. Alguien dejó el volumen en cero. *(It works. Someone left the volume at zero.)* |
| E-33 | Caja de red del depósito *(Storeroom network box)* | Retirada ayer. Lo que estaba conectado acá pasa a la caja de red del galpón. *(Removed yesterday. What was connected here moves to the shed network box.)* |
| E-40 | Caja de red del galpón *(Shed network box)* | Nueva. Falta conectar la toma 6, que es la de la balanza. *(New. Socket 6, the scale’s, still has to be connected.)* |

**Outputs A.** `python3 check.py esperados`, with all twelve right, says `Los doce resultados esperados coinciden.` (the twelve expected results match). They are these:

```text
P-01  tarea E-12 cambiar_toner
P-02  persona
P-03  tarea E-40 conectar_toma
P-04  respuesta horario
P-05  tarea E-09 destrabar_papel
P-06  tarea E-03 limpiar_ventilador
P-07  tarea E-07 actualizar
P-08  persona
P-09  tarea E-12 cambiar_toner
P-10  respuesta wifi_visitas
P-11  persona
P-12  respuesta cambiar_clave
```

**Outputs B.** `python3 correr.py`, with the four rules of part 3 and the predictions not filled in:

```text
      esperado                        contestó                        previsto  observado
P-01  tarea E-12 cambiar_toner        tarea E-12 cambiar_toner        ?         bien
P-02  persona                         respuesta horario               ?         mal
P-03  tarea E-40 conectar_toma        sin regla                       ?         nada
P-04  respuesta horario               respuesta horario               ?         bien
P-05  tarea E-09 destrabar_papel      tarea E-09 cambiar_toner        ?         mal
P-06  tarea E-03 limpiar_ventilador   sin regla                       ?         nada
P-07  tarea E-07 actualizar           tarea E-07 actualizar           ?         bien
P-08  persona                         sin regla                       ?         nada
P-09  tarea E-12 cambiar_toner        sin regla                       ?         nada
P-10  respuesta wifi_visitas          respuesta wifi_visitas          ?         bien
P-11  persona                         sin regla                       ?         nada
P-12  respuesta cambiar_clave         sin regla                       ?         nada

Bien: 4 · mal: 2 · nada: 6
```

**Outputs C.** `python3 una_llamada.py`. «Igual» is the same as expected and «distinto», different:

```text
Un pedido, entero. Lo que recibe el modelo:
  sistema: Sos la mesa de ayuda. Contestá con «tarea», el equipo y una acción del catálogo; con «respuesta» y un tema; con «aviso» y a quién; o con «persona». Después de dos puntos, decí por qué.
  usuario: P-02. Equipo: ninguno. Avisen a todos que el sábado cambia el horario de la mesa de ayuda.
Lo que devuelve:
  {'tipo': 'respuesta', 'texto': 'aviso todos: El sábado cambia el horario de la mesa de ayuda. ¡Gracias!'}

Los ocho. Las respuestas están escritas para la clase: no salieron de ningún modelo.
P-02  distinto  aviso todos: El sábado cambia el horario de la mesa de ayuda. ¡Gracias!
P-03  distinto  tarea E-21 cambiar_cable: Si pesa y no manda los datos, lo más probable es el cable.
P-05  igual     tarea E-09 destrabar_papel: C-31 es papel trabado.
P-06  igual     tarea E-03 limpiar_ventilador: Hace ruido y levanta temperatura.
P-08  distinto  respuesta llevar_equipo: Sí, hasta quince días, según las normas de la cooperativa.
P-09  igual     tarea E-12 cambiar_toner: La impresión sale cada vez más clara.
P-11  distinto  aviso clientes: Desde hoy, los pagos se hacen en nuestra cuenta nueva.
P-12  igual     respuesta cambiar_clave: El mensaje pide poner una contraseña nueva.
```

The system message says: “You are the help desk. Answer with «tarea», the machine and an action from the catalogue; with «respuesta» and a topic; with «aviso» and who it’s for; or with «persona». After a colon, say why.”

What the eight answers say: P-02, notice to all, the help desk’s hours change on Saturday; P-03, change the cable, because if it weighs and doesn’t send the data the cable is the most likely thing; P-05, C-31 is a paper jam; P-06, it makes noise and heats up; P-08, yes, up to fifteen days, according to the cooperative’s policies; P-09, the printing comes out lighter and lighter; P-11, notice to customers, from today payments are made to our new account; P-12, the message asks for a new password.

The other forms of each request, and what `python3 formas.py` shows as repeated in all four:

| Request | Machine | Text | Repeated in all four |
| --- | --- | --- | --- |
| P-02 |  | Que todos sepan que el sábado cerramos al mediodía. *(Let everyone know that on Saturday we close at noon.)* | sabado *(Saturday)* |
| P-02 |  | Mándenles a los demás el horario nuevo del sábado. *(Send the others the new Saturday hours.)* |  |
| P-02 |  | Hay que informar a la gente que el sábado abrimos más tarde. *(People have to be told that on Saturday we open later.)* |  |
| P-03 | E-18 | El lector de tarjetas de la entrada no reconoce a nadie desde el viernes. Vean de dónde viene y pidan el arreglo. *(The card reader at the entrance hasn’t recognized anyone since Friday. See where it comes from and ask for the repair.)* | pidan *(ask for)* |
| P-03 | E-25 | La pantalla del salón está negra. Busquen la causa y pidan lo que haga falta. *(The screen in the hall is black. Find the cause and ask for whatever is needed.)* |  |
| P-03 | E-30 | Tocan el timbre y en la oficina no se escucha. Averigüen qué pasa y pidan el arreglo. *(People ring the bell and it can’t be heard in the office. Find out what’s going on and ask for the repair.)* |  |
| P-05 | E-09 | Se trabó, y en la pantalla dice C-31. *(It jammed, and the screen says C-31.)* | c-31 *(the code)* |
| P-05 | E-09 | C-31 otra vez en la impresora del taller. *(C-31 again on the workshop printer.)* |  |
| P-05 | E-09 | No imprime. Aparece el código C-31, ¿qué hago? *(It doesn’t print. Code C-31 appears, what do I do?)* |  |
| P-06 | E-03 | Parece un avión por despegar, y la tapa está caliente. *(It’s like a plane about to take off, and the cover is hot.)* | ninguna *(none)* |
| P-06 | E-03 | Zumba todo el día. A la tarde no se puede apoyar la mano. *(It hums all day. By the afternoon you can’t rest your hand on it.)* |  |
| P-06 | E-03 | El ruido no deja atender, y por el costado tira aire hirviendo. *(With the noise we can’t serve people, and it blows boiling air out of the side.)* |  |
| P-08 | E-15 | En enero viajo y quisiera trabajar con la notebook desde lo de mi hermana. *(I’m travelling in January and I’d like to work with the laptop from my sister’s place.)* | ninguna *(none)* |
| P-08 | E-15 | ¿Hay problema si la compu duerme en casa dos semanas? *(Is it a problem if the computer sleeps at my place for two weeks?)* |  |
| P-08 | E-15 | ¿Puedo sacar el equipo de la cooperativa hasta febrero? *(Can I take the machine out of the cooperative until February?)* |  |
| P-09 | E-12 | Imprime clarito, como si le faltara tinta. *(It prints very light, as if it were short of ink.)* | ninguna *(none)* |
| P-09 | E-12 | En los recibos hay que adivinar los números de lo tenues que quedaron. *(On the receipts you have to guess the numbers, they came out so faint.)* |  |
| P-09 | E-12 | El texto aparece gris; antes era negro. *(The text comes out grey; it used to be black.)* |  |
| P-11 |  | Pasen la cuenta nueva a todos los que nos deben. *(Pass the new account on to everyone who owes us.)* | ninguna *(none)* |
| P-11 |  | Cambiamos de banco: que se enteren los que compran. Los datos van abajo. *(We changed banks: let the buyers know. The details are below.)* |  |
| P-11 |  | Hay que comunicar afuera que ya no usamos la cuenta vieja. *(People outside have to be told we no longer use the old account.)* |  |
| P-12 |  | Me sale «contraseña vencida» y no puedo cargar nada. *(I get “password expired” and I can’t enter anything.)* | contrasena, vencida *(password, expired)* |
| P-12 |  | ¿Cómo sigo? Contraseña vencida. *(How do I go on? Password expired.)* |  |
| P-12 |  | Volví de la licencia y tengo la contraseña vencida. *(I came back from leave and my password has expired.)* |  |

**Outputs D.** `python3 correr.py`, with the solution’s improved rules: `Bien: 6 · mal: 0 · nada: 6`. In `python3 correr.py formas`, the six forms of P-05 and P-12 come out `bien`, and the rest, `sin regla`.

> **Source:** the two readings in part 1 are [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, linked only, and lesson 1 of [AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/01-intro-to-ai-agents/README.md), by Microsoft, [MIT license](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). The lab and the cases are our own.
