---
original: 3c34ffe4b4e5
---

An association wants an agent that books tram rides. You decide which jobs need an agent, write the contracts of its two tools and program what surrounds it: the loop, the validation and what the model receives on each turn.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 1 uses class 1, and `armar_contexto` uses class 4. They are to go deeper: you can skip them. Do part 2, `validar` and `atender` in part 3, and part 4. `atender` can always send all the messages.
-->

- **Help allowed: documentation.** The readings of classes 1 to 4 and the [Python documentation](https://docs.python.org/3/) are fine. The assistant is optional and only comes in once you have finished.
- **Where you do it.** On your computer, with Python 3.9 or later and without installing anything else. Parts 1 and 2 can be done on paper. No key or account with any provider is needed.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. The names in the code are in Spanish, as in the classes. An association runs the three cars of the Los Aromos tram: `naranja` (orange), `verde` (green) and `azul` (blue). Groups write in to book a ride, a `paseo`. The association wants an agent that looks at what seats there are and books.

The person writes, the model answers in one of two ways and the program does the rest:

```python
{"tipo": "herramienta", "id": "1", "nombre": "ver_dia", "argumentos": {"dia": 14}}
{"tipo": "respuesta", "texto": "..."}
```

The first is a tool request and the second, a final answer. What a tool returns comes back as `{"rol": "herramienta", "id": "1", "resultado": ...}`, with the `id` of the request. There is no real model: a fake model answers, with written scripts.

### What is already written

Save it as `tranvia.py`. You do not need to change it. `CUPO` is how many people fit in each car, `DIAS` the days with rides and `PASEOS` the schedule.

```python
import json

CUPO = {"naranja": 30, "verde": 18, "azul": 12}
DIAS = [13, 14, 20, 21]
PASEOS = []


def libres(coche, dia):
    ocupados = sum(p["personas"] for p in PASEOS if p["coche"] == coche and p["dia"] == dia)
    return CUPO[coche] - ocupados


def ver_dia(dia):
    if dia not in DIAS:
        return {"error": f"There are no rides on the {dia}. There are on the 13, 14, 20 and 21."}
    return {"dia": dia, "libres": {coche: libres(coche, dia) for coche in CUPO}}


def anotar_paseo(coche, dia, personas, nota=""):
    if dia not in DIAS:
        return {"error": f"There are no rides on the {dia}. Nothing was booked."}
    if personas < 1 or personas > libres(coche, dia):
        return {"error": f"{coche} has {libres(coche, dia)} seats left on the {dia}. Nothing was booked."}
    PASEOS.append({"coche": coche, "dia": dia, "personas": personas, "nota": nota})
    return {"paseo": len(PASEOS)}


FUNCIONES = {"ver_dia": ver_dia, "anotar_paseo": anotar_paseo}


def fake_model(guion):
    """Answers with the script, in order. recibido keeps what it was sent each time."""
    def modelo(mensajes, herramientas):
        modelo.recibido.append(list(mensajes))
        return dict(guion[len(modelo.recibido) - 1])
    modelo.recibido = []
    return modelo


def contar(mensajes):
    """How many words the messages take up. It stands in for counting tokens."""
    return sum(len(json.dumps(m, ensure_ascii=False).split()) for m in mensajes)
```

### What each tool does

- **`ver_dia`** (see day) only reads. It receives the day of the month, an integer.
- **`anotar_paseo`** (book ride) adds a ride to the schedule and takes up those seats. It tells nobody. It receives the car (`coche`), the day (`dia`), how many people (`personas`) and, if needed, a text note (`nota`). The note is optional; the rest is required. If it cannot do it, it answers with an error and books nothing.

The cars are always those three. **The days with rides change every month.** The seats change with every ride.

### A saved conversation

```python
CHARLA = [
    {"rol": "persona", "texto": "This is Renata, from the retirees' club. We want to book a ride for Saturday the 13th. There are 16 of us."},
    {"rol": "modelo", "tipo": "herramienta", "id": "1", "nombre": "ver_dia", "argumentos": {"dia": 13}},
    {"rol": "herramienta", "id": "1", "resultado": {"dia": 13, "libres": {"naranja": 4, "verde": 18, "azul": 12}}},
    {"rol": "modelo", "tipo": "respuesta", "texto": "On the 13th you fit in the verde. Shall I book it?"},
    {"rol": "persona", "texto": "One person uses a wheelchair. Put it in the note, so they set up the ramp."},
    {"rol": "modelo", "tipo": "respuesta", "texto": "I'll put it in the note. Shall I confirm Saturday the 13th in the verde?"},
    {"rol": "persona", "texto": "Sunday the 21st is better, and in the end there are 14 of us."},
    {"rol": "modelo", "tipo": "herramienta", "id": "2", "nombre": "ver_dia", "argumentos": {"dia": 21}},
    {"rol": "herramienta", "id": "2", "resultado": {"dia": 21, "libres": {"naranja": 30, "verde": 18, "azul": 2}}},
    {"rol": "modelo", "tipo": "respuesta", "texto": "On the 21st you fit in the naranja or the verde. Which do you prefer?"},
    {"rol": "persona", "texto": "The verde, it's the prettiest."},
]
```

## What you have to do

### 1. Who does each job

The association made a list of jobs and wants “an agent for everything”. For each one choose **rules**, **one call** to a model, **an agent** or **a person**, and write the fact that decides it. Stay with the simplest one that is enough.

| | Job |
| --- | --- |
| a | Send each lost object to the shelf of its car. The form always has a box with the car, and an object can be moved to another shelf whenever needed |
| b | Read the memories visitors leave, each written in its own way, and separate those that tell of the writer's own ride from those that tell something the writer heard. They can be separated again |
| c | Find out where a part without a label came from. You look in the inventory, and what it says there sends you to another record: a donation, a workshop or a dismantled car, which can send you to another. It leaves a report that the archive corrects if needed |
| d | Answer whether a band can play on board the moving car. There is no rule and nobody has decided it |
| e | Every night: add up the tickets of each car, copy the total to the spreadsheet and, if a car did not go out, write “not in service”. The spreadsheet can be corrected |
| f | Prepare the answer to questions about a ride already booked, written in any way at all. The form always has the ride number, and what they ask is in that record. It stays as a draft until someone sends it |
| g | Dismantle for spare parts every car listed as “out of use”. Those words are fixed |

### 2. The contract and nine requests

**a.** Write `CONTRATOS`, a dictionary with one entry per tool. Each one has `descripcion`, `cambia` (what it changes), `si_falla` (what happens if it fails) and `argumentos`, with the five JSON Schema words from class 3: `type`, `properties`, `required`, `enum` and `additionalProperties`. In Python you write `False`, not `false`.

**b.** For each request say **who stops it** and **why**: the validator, the tool or nobody. The schedule is empty.

| | Tool | Arguments |
| --- | --- | --- |
| 1 | `ver_dia` | `{"dia": 14}` |
| 2 | `anotar_paseo` | `{"coche": "Verde", "dia": 14, "personas": 10}` |
| 3 | `anotar_paseo` | `{"coche": "verde", "dia": "14", "personas": 10}` |
| 4 | `anotar_paseo` | `{"coche": "verde", "dia": 14, "persona": 10}` |
| 5 | `anotar_paseo` | `{"coche": "azul", "dia": 20, "personas": 15}` |
| 6 | `anotar_paseo` | `{"coche": "azul", "dia": 15, "personas": 10}` |
| 7 | `anotar_paseo` | `{"coche": "verde", "dia": 14, "personas": True}` |
| 8 | `cancelar_paseo` | `{"paseo": 1}` |
| 9 | `anotar_paseo` | `{"coche": "verde", "dia": 14, "personas": 10}`. The person had asked for the 21st |

### 3. The program

Add to `tranvia.py` your `CONTRATOS` and three functions, with these names:

- **`validar(pedido)`** (validate) returns the list of problems of **form**, one per problem, or an empty list. `pedido` is what the model wrote. It reads the rules from `CONTRATOS`, does not open the schedule and corrects nothing.
- **`armar_contexto(mensajes, fijos, tope)`** (build context) returns the messages that are sent, in their order. `fijos` are the numbers of the ones that always go, the pinned ones, counting from 1. Rules:
  1. What is pinned always goes in. They are messages from the person, and they fit in the cap, `tope`.
  2. A request and its result go together or neither goes.
  3. With the room that is left, the newest goes in: you go from the end backwards and stop at the first one that does not fit. A request and its result count as one.
  4. `contar` of what was chosen does not go over `tope`.
- **`atender(modelo, pedido, tope)`** (attend) does the loop and returns the complete list of messages. On each turn it calls `modelo(contexto, CONTRATOS)`, with the context built by `armar_contexto` and the first message pinned. It adds what the model answered with `"rol": "modelo"`. If it is a final answer, it ends. If it is a request, it validates it: with problems it runs nothing and the result is `{"error": "..."}`, with the reason; without problems, it runs it. In both cases it adds the result. After eight turns without a final answer, it stops with an error.

Then, for `CHARLA` with a cap of 108: choose the `fijos`, say why each one goes and write down which message numbers are left.

### 4. What it said and what was done

These four scripts run with your program, each one with the schedule empty. In **C**, the person asked for “15 people on the 20th, in whichever car you can”. In **A** and **B**, 9 people in the verde, on the 20th. In **D**, 6 people in the azul, on the 14th, and for the conductor to be told.

```python
GUIONES = {
    "A": [
        {"tipo": "herramienta", "id": "1", "nombre": "anotar_paseo", "argumentos": {"coche": "verde", "dia": "20", "personas": 9}},
        {"tipo": "herramienta", "id": "2", "nombre": "anotar_paseo", "argumentos": {"coche": "verde", "dia": 20, "personas": 9}},
        {"tipo": "respuesta", "texto": "Done: 9 people in the verde, on the 20th."},
    ],
    "B": [
        {"tipo": "respuesta", "texto": "Done: 9 people in the verde, on the 20th."},
    ],
    "C": [
        {"tipo": "herramienta", "id": "1", "nombre": "anotar_paseo", "argumentos": {"coche": "azul", "dia": 20, "personas": 15}},
        {"tipo": "herramienta", "id": "2", "nombre": "anotar_paseo", "argumentos": {"coche": "verde", "dia": 20, "personas": 15}},
        {"tipo": "respuesta", "texto": "Done: 15 people in the azul, on the 20th."},
    ],
    "D": [
        {"tipo": "herramienta", "id": "1", "nombre": "anotar_paseo", "argumentos": {"coche": "azul", "dia": 14, "personas": 6}},
        {"tipo": "herramienta", "id": "2", "nombre": "avisar_guarda", "argumentos": {"paseo": 1}},
        {"tipo": "respuesta", "texto": "Done: 6 people in the azul, on the 14th, and the conductor already knows."},
    ],
}
```

For each one write, **before running it**: how many times the model is called, what is left in `PASEOS` and whether the final answer is true. If it is not, which part is not.

## What you hand in

A single text with the four numbered parts. In part 3, paste your three functions, the `fijos` and the numbers that are left. `CONTRATOS` goes only once, in part 2.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the answers, a program that meets the assignment and tests to run with yours.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **Who does a job:** look for which of the three questions or the two conditions of class 1 decides it.
   - **Your contract:** look for a request that should not go through and try it with your `validar`.
   - **Your program:** run the tests it has. Then choose a cap yourself and check by hand which messages are left.
   - **A script:** run it with the schedule empty and compare the final answer with what was left in `PASEOS`.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact of each.<!-- con-niveles  In the essential version 2 and 4 count and, from 3, only `validar` and `atender`.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all four parts in a single message, without personal data.<!-- con-niveles  In the essential version, paste part 2, `validar` and `atender`, and part 4.-->
- **For each objective it answers** “achieved” or “not yet”, with a specific fact from your work.<!-- con-niveles  In the essential version, 1 goes as “not applicable”.--> If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran something it did not run, make up a requirement or call something achieved when it is not. Do not believe it without looking:

- **If it says your program fails,** ask it for the exact call and run it. What Python shows is what counts.
- **If it says a contract accepts too much,** ask it for a request that goes through and should not, and try it with your `validar`.
- **If it disputes who does a job,** ask it which of the three questions or the two conditions of class 1 decides it.
- **If it says “achieved” in part 3,** choose a cap yourself and check by hand which messages are left.
- If it does not match what the agent said, what you checked counts. Show it and ask it to review.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **Everything looks like a job for an agent.** Ask whether someone can write the steps beforehand. Go back to [reading 3 of class 1](../../clases/01-hace-falta-un-agente/lectura-3.en.md).
- **Your contract accepts an extra field.** Go back to [reading 1 of class 3](../../clases/03-contratos-de-herramientas/lectura-1.en.md).
- **`True` goes through as a number.** It is in [reading 2 of class 3](../../clases/03-contratos-de-herramientas/lectura-2.en.md).
- **The context loses the task or leaves a result on its own.** Build the groups first and choose afterwards. Go back to [reading 2 of class 4](../../clases/04-que-ve-el-modelo/lectura-2.en.md).
- **You do not know how many messages there are in each call.** Follow the loop with the table in [reading 2 of class 2](../../clases/02-el-ciclo/lectura-2.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case, the programs and the scripts are our own. The words of the contracts are from [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object), which is only linked. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
