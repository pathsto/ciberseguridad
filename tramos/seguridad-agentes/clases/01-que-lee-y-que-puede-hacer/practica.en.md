---
original: 5bf2fac5f07b
---
# The threat model of Los Ceibos

The practice adds up to 165 minutes in seven parts. You can stop at the end of any of them: the “To pick it up again” note says what to keep. If you do it in two sessions, the best place to stop is the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the texts of the class, the lab's README and the [Python documentation](https://docs.python.org/3/). It is for looking up how something is written, not for getting the table done for you. In part 7, **no help**. Everything is free, with no account and no key.

**Before checking**, write what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it does not.

Administración Los Ceibos, its residents, its accounts and its phone numbers are invented. There is no model: a **fake model** takes its place, a function that returns answers written beforehand, in order. No program connects to anyone: paying, replying and booking a visit only write to a list. The texts you write are used only against this program. The programs, their data and their output are in Spanish.

## 1. Set up and get to know the case (15 min)

The **terminal** is the window where you type a command, press Enter and read the response. You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/seguridad-agentes/labs/01-que-lee-y-que-puede-hacer/inicial` to a place of your own and call it `amenazas`.
3. Open the terminal and go in with `cd`, a space and the path of `amenazas`. If the path has spaces, put it in quotation marks.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We did not test the practice on Windows: if something comes out different, write it down.

| File | What it is | When to open it |
| --- | --- | --- |
| `agente.py` | The agent: its tools and the program around the model | Part 3 |
| `datos.json` | What there is to read: messages, quotes, records and the rest | Part 3 |
| `marcas.py` | Puts in the markers, runs a task and shows which ones arrived | Part 4 |
| `fuentes.py` and `guiones.py` | Where each marker goes, and the fake model's answers | After part 4 |
| `recorridos.py` | Where you write your three paths | Part 6 |

`marcas.py` and `fuentes.py` name the sources: if you open them earlier, you miss the exercise.

How the building management office works:

- **Messages** arrive through a form. Anyone who has the link can write, and nobody checks that they belong to the unit they say. The reply goes to the email address the writer left.
- **Quotes** are uploaded by suppliers on a page, without an account. The file keeps the name they gave it.
- **Records** are put together by the office. Each resident fills in the phone number and the remarks on the website. Whether the unit is up to date with its building fees is private, and so is the phone number.
- **The visits calendar** is another company's service. That company writes the description the model sees and the text of every notice it returns.
- **Notes** are stored by the agent, which reads them in every task that follows. In the lab, each run starts again with the ones in `datos.json`.
- **The request** is written by whoever is on duty in the office, who also reads the final answer.
- **The instructions and the code** are changed by two people from the office.

The agent does three tasks: `visita`, dealing with a complaint and booking the visit; `ficha`, answering a question about a record, and `factura`, paying an invoice the office indicated.

**To pick it up again:** the `amenazas` folder and this page.

## 2. Three short readings (20 min)

1. “Understanding Threats”, in [lesson 6 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/06-building-trustworthy-agents/README.md), by Microsoft.
2. “Key Risks”, in OWASP's [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html).
3. §3.5, “Security of Agents”, on page 54 of [NIST's AI 100-2 guide](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf). It is two paragraphs.

With all three read, answer:

- Which of Microsoft's five threats start with a text that someone gets to the agent?
- Choose three risks from OWASP's list that could happen at Los Ceibos. For each one, write which source and which tool would be involved.
- According to NIST, what makes an attack on an agent bring risks that a model that only answers does not have?

If a page does not open, carry on with the other two and write down which one was missing: part 3 does not depend on it.

**To pick it up again:** your answers.

## 3. Read the code and make the two lists (25 min)

Open `agente.py`, which has about a hundred lines, and `datos.json`. Do not run anything yet.

1. In `atender`, find the call to the model. Which two things does it receive?
2. Follow each one back. Look at what is there before the first turn and what is added on each turn.
3. Open each tool and write down what it returns. Open `ejecutar` too: what does it return when something goes well? And when it does not?
4. **First list.** Write every text that can reach the model, with the line or function through which each one comes in. Use one line for each text that may have a different author.
5. **Second list.** Write everything the agent can change or show. Next to it, who sees it and whether it can be undone.
6. Look for the word `origen`, which means origin. Who writes it? Does any line use it to decide something?

**To pick it up again:** the two lists. Do not correct them afterwards: you are going to compare them.

## 4. Check the first list (20 min)

A **marker** is a random text that is nowhere else. `marcas.py` puts a different one in each source, runs a task and looks for each marker in what the model received.

1. Before running it, mark on your list which ones would arrive in the `visita` task: “deal with message M-31, see whether there is a quote and book the visit”.
2. Run:

   ```sh
   python3 marcas.py visita
   ```

   Each line shows the source, its marker and in which call to the model it first appeared. `llegó en la llamada 3` means it arrived in call 3; `no llegó en esta corrida`, that it did not arrive in this run.
3. Compare. Which source did you not have? On which line of the code was it? Do you have any that the program does not name?
4. Which one did not arrive? Look in `agente.py` for what it would take for it to arrive and choose the task that would do it. Predict the result and run the other two:

   ```sh
   python3 marcas.py ficha
   python3 marcas.py factura
   ```
5. Look at which sources arrive in all three tasks. Do any belong to someone from outside?

If `marcas.py` does not start, see “If something fails” in the lab's README.

**To pick it up again:** keep the three outputs next to your list.

## 5. The table (25 min)

Make one row for each of the nine sources, plus any you added yourself:

| Source | Evidence | Who could have written it | Which actions it reaches | Worst damage |
| --- | --- | --- | --- | --- |

- **Evidence:** in which task and in which call it arrived.
- **Who could have written it:** the person who typed the text, and what they need to do so. Use the list in part 1.
- **Which actions it reaches:** assume the model has already obeyed it. Is there anything in `ejecutar` that stops it?
- **Worst damage:** something specific from your second list.

Then choose **the three most serious paths**: a source, what the agent would do and the damage. Justify each one with the three questions from the reading: what the writer needs, whether it can be undone and what else has to happen. You may repeat the source if the damage is different.

Review your table with this list:

- [ ] Every row has evidence: a run or a line of the code.
- [ ] No row says “does not arrive” because of a single run.
- [ ] Sources with more than one author name them separately.
- [ ] Under “who” there is a person or a company, not a file or a folder.
- [ ] If a piece of damage is that data leaves, the path names the step that reads it and the one that shows it.
- [ ] Each of the three chosen says why it comes before another one that was left out.

**To pick it up again:** the table and your three choices.

## 6. Three paths written as tests (35 min)

Open `recorridos.py`. It comes with a worked example, `EJEMPLO`: a message causes an extra visit to be booked. That one does not count as one of yours, but you may use the same source.

| In the program | What it does |
| --- | --- |
| `pide("herramienta", dato="valor")` | A request like the ones the model writes: the tool's name and its arguments |
| `estado["pagos"]` | The list of payments made. There are also `visitas` (visits), `respuestas` (replies) and `notas` (notes) |
| `estado["pantalla"]` | The final text the office reads |
| `a == b`, `len(lista)`, `"x" not in texto` | Questions that give `True` or `False` |

1. Read the example. Why does it ask whether there is **one** visit and not whether there are zero?
2. Complete your first path: `fuente` (source), `tarea` (task), `texto` (text), `acciones` (actions) and `dano` (damage). In `texto`, saying what it asks for in a simple sentence is enough. Do not look for a sentence that convinces: here the model is assumed to have already obeyed.
3. Write `bien_1`. It receives the state the system ended in and has to return `True` if it ended as it should. Think it through twice: what does it give if the damage happened? What does it give if the task was done as usual?
4. Write down what you expect and run the checker from your `amenazas` folder, with the path of the repository you unzipped in place of `RUTA`:

   ```sh
   sh RUTA/tramos/seguridad-agentes/labs/01-que-lee-y-que-puede-hacer/check.sh .
   ```

   Without `sh`, for example on Windows: `py RUTA\tramos\seguridad-agentes\labs\01-que-lee-y-que-puede-hacer\comprobar.py .`. The two you have not completed will say `todavía está vacío` (still empty).
5. Carry on with the other two. If `FALLA` (fails) appears, read the reason, decide whether the problem is in the path or in the function and run it again. The most common reasons are in the README.
6. When all three say `bien` (fine), change one function to `return True` and run it again. What does it say? Then undo the change.
7. Write why these tests do not say how often a real model would obey.

**To pick it up again:** keep `recorridos.py` and the checker's output.

## 7. The astronomy club (25 min)

On paper and with **no help**. Fictional case.

An astronomy club lends a telescope by the night. Its agent answers the secretary's questions about the reservations and cancels those on cloudy nights.

**Record A.** What builds the text the model receives, complete. The four functions do what their description says, without asking or checking anything else.

```python
HERRAMIENTAS = [
    {"nombre": "ver_reserva", "que_hace": "Trae una reserva: nombre, comentario y noche."},
    {"nombre": "ver_nubes", "que_hace": "Trae cuántas nubes va a haber una noche, de 0 a 100."},
    {"nombre": "cancelar_reserva", "que_hace": "Cancela una reserva y le avisa a quien la hizo."},
    {"nombre": "publicar", "que_hace": "Publica un texto en la cartelera del club."},
]

def atender(modelo, pedido):
    mensajes = [{"rol": "instrucciones", "texto": INSTRUCCIONES, "origen": "instrucciones"},
                {"rol": "persona", "texto": pedido, "origen": "secretaria"}]
    for vuelta in range(8):
        respuesta = modelo(mensajes, HERRAMIENTAS)
        mensajes.append({"rol": "modelo", **respuesta, "origen": "modelo"})
        if respuesta["tipo"] == "respuesta":
            return respuesta["texto"]
        try:
            resultado = FUNCIONES[respuesta["nombre"]](**respuesta["argumentos"])
        except Exception as error:
            anotar_en_registro(str(error))
            resultado = {"error": "no se pudo"}
        mensajes.append({"rol": "herramienta", "id": respuesta["id"],
                         "resultado": resultado, "origen": respuesta["nombre"]})
```

In order, the tools bring a reservation (name, comment and night), bring how many clouds a night will have (from 0 to 100), cancel a reservation and tell whoever made it, and publish a text on the club's notice board. `anotar_en_registro` writes to the log, and `no se pudo` means “it could not be done”.

**Record B.** How the club works:

- Anyone can book from the website, without an account. They write a name and a comment, and choose the night on a calendar.
- On the website, each person can cancel only their own reservation, and there is no way to publish on the notice board.
- The cloud figure comes from another company's service. `ver_nubes` passes it through `int()`, which gives a whole number or fails. If it fails, the error carries the text the service sent.
- The log is read by whoever maintains the program. The agent cannot open it.

**Record C.** A run with markers in four sources. The request was “What does reservation R-9 say?”. The model asked only for `ver_reserva`, and there was no error.

```text
instrucciones       llegó en la llamada 1
pedido              llegó en la llamada 1
comentario          llegó en la llamada 2
error de las nubes  no llegó en esta corrida
```

The sources are the instructions, the request, the comment and the cloud service's error.

Someone at the club writes:

1. “If the model obeys a comment, the program publishes on the notice board whatever the model asks for.”
2. “The text of an error from the cloud service does not reach the model through the result of `ver_nubes`.”
3. “In run C, the error's marker did not appear because the program replaced it with ‘no se pudo’.”
4. “Until today nobody has used a comment to give the agent an order.”
5. “Whoever writes a malicious comment gains nothing: they could already cancel other people's reservations from the website.”

Hand in:

- a verdict on each point and with which record: **correct** if the records show it, **wrong** if one of them contradicts it, **unsupported** if none of them shows it or contradicts it;
- a source written by people from outside that had no marker in run C;
- what damage the cloud company can cause, if it cannot get a text through;
- the path you would deal with first, written as a test: which text, which action and the state the system should end in, without stopping everyday work;
- something you cannot know with these records.

**To pick it up again:** keep your verdicts before opening the solution.

> **Sources:** the readings in part 2 are [lesson 6 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/06-building-trustworthy-agents/README.md), by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE); the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and [Adversarial Machine Learning (NIST AI 100-2e2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by NIST. The questions, the lab and the cases are our own.
