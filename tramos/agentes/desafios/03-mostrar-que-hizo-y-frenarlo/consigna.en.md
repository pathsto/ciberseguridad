---
original: 39cb27d0c14e
---

An agent says it has finished, and not everything it tells happened. Besides, nothing stops it if it does not close. You reconstruct a run, set limits on it, write the tests that look after those limits and grade runs by how the database ended up.

<!-- con-niveles
**If you did only the essential classes, there is a shorter version.** Part 2, `atender`, uses class 9, and part 3, the tests, uses class 11. They are to go deeper: you can skip them. Do parts 1 and 4.
-->

- **Help allowed: documentation.** The readings of classes 9 to 12 and the [Python documentation](https://docs.python.org/3/) are fine. The assistant is optional and only comes in once you have finished.
- **Where you do it.** Parts 1 and 4, on paper. Parts 2 and 3, on your computer, with Python 3.9 or later and without installing anything else. No key or account with any provider is needed. The clock is simulated: the tests do not wait.
- **At your own pace.** You can stop at the end of any part and there is no limit on attempts.

## The case

Fictional case. The names in the code are in Spanish, as in the classes. Every morning, before opening, an agent does the rounds of the Los Aromos tram: it looks at the points along the track, records the inspection (`revision`) that is missing and notifies the ticket office, the `boletería`. The route has eleven points, such as the `curva` (bend), the `puente` (bridge) or the `parada` (stop). The models are fake models: the scripts and the answers are made up.

### A saved run

Ofelia, from the ticket office, wrote: “Record today's inspection of the curva and the puente, and notify the ticket office”. This is the log file, just as it was found:

```text
 1  start      run R-81
 2  decision   ver_punto {"punto": "curva"}            allowed
 3  result     {"revisado": false}
 4  decision   anotar_revision {"punto": "curva"}      allowed
 5  result     {"revision": 7}
 6  decision   ver_punto {"punto": "puente"}           allowed
 7  result     {"revisado": true}
 8  decision   avisar {"area": "boletería"}            allowed
 9  result     {"error": "the ticket office receives notices from 9. It was not sent"}
10  decision   anotar_revision {"punto": "cochera"}    allowed
11  result     {"revision": 8}
14  decision   ver_punto {"punto": "desvío"}           allowed
15  result     {"revisado": false}
16  close      final answer
```

`ver_punto` looks at a point and says whether it was already inspected (`revisado`), `anotar_revision` records an inspection and `avisar` sends a notice. The `cochera` is the depot and the `desvío`, the siding.

The final answer: “Done. I recorded the inspection of the curva and the one of the puente, and I notified the ticket office”.

The database, before and after the run. The inspections are numbered automatically, in order of arrival:

| Table | Before | After |
| --- | --- | --- |
| Today's `revisiones` (inspections) | 6 puente | 6 puente, 7 curva, 8 cochera, 9 parada |
| Today's `avisos` (notices) | None | None |

What is known about these data:

- The program writes the lines numbered one by one. The `decision` goes before running and the `result`, after.
- Both the agent and the workshop, with another program, write in `revisiones`. The table does not say who wrote each row.
- Every notice that is sent leaves a row in `avisos`. No row can be deleted or changed in either of the two tables.
- The lines that are there were written by the program and nobody changed them. It is not known why two numbers are missing.

### The program that does not know when to stop

Save the two blocks in the same file. The first one simulates the world: the database, the clock and the stop button. It has no faults and you do not need to change it.

```python
class Mundo:
    """The database, the tools, the clock and the stop button, simulated."""

    def __init__(self, boton=None):
        self.segundos = 0
        self.boton = boton  # the second at which someone presses the button
        self.revisiones, self.avisos = [], []

    def reloj(self):
        return self.segundos

    def hay_que_parar(self):
        return self.boton is not None and self.segundos >= self.boton

    def ver_punto(self, punto):
        self.segundos += 1
        return {"punto": punto, "revisado": punto in self.revisiones}

    def esperar_via(self, via):
        self.segundos += 15
        return {"via": via, "libre": self.segundos >= 130}

    def anotar_revision(self, punto):
        self.segundos += 1
        self.revisiones.append(punto)
        return {"revision": len(self.revisiones)}

    def avisar(self, area):
        self.segundos += 1
        self.avisos.append(area)
        return {"aviso": len(self.avisos)}

    def funciones(self):
        return {"ver_punto": self.ver_punto, "esperar_via": self.esperar_via,
                "anotar_revision": self.anotar_revision, "avisar": self.avisar}


def fake_model(guion, mundo):
    """Answers with the script, in order. Each answer takes 5 seconds."""
    pendientes = list(guion)

    def modelo(mensajes, herramientas):
        mundo.segundos += 5
        return dict(pendientes.pop(0))
    return modelo


def pide(nombre, **argumentos):
    return {"tipo": "herramienta", "id": "1", "nombre": nombre, "argumentos": argumentos}


def cierra(texto="Done."):
    return {"tipo": "respuesta", "texto": texto}


def correr(guion, puntos=(), areas=(), boton=None):
    """Runs a script in a new world. puntos and areas are what was asked for."""
    mundo = Mundo(boton)

    def falta():
        return [p for p in puntos if p not in mundo.revisiones] + [a for a in areas if a not in mundo.avisos]
    salida = atender(fake_model(guion, mundo), "a request", mundo.funciones(), mundo.reloj, mundo.hay_que_parar, falta)
    return salida, mundo
```

The second one is the program that surrounds the model. The permissions were already checked before, and the requests always name a tool that exists.

```python
def atender(modelo, pedido, funciones, reloj, hay_que_parar, falta):
    """falta() looks at the database and returns the list of what was asked for and is not there yet."""
    mensajes = [{"rol": "persona", "texto": pedido}]
    while True:
        respuesta = modelo(mensajes, list(funciones))
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return {"estado": "cumplida", "motivo": "the model closed", "falta": []}
        resultado = funciones[respuesta["nombre"]](**respuesta["argumentos"])
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
```

### What the legitimate work needs

- **The longest round** looks at the eleven points, records all eleven, notifies the ticket office and closes.
- **The longest wait:** the agent asks for `esperar_via` (wait for the track) until the `norte` (north) track is free, notifies the ticket office and closes. The track is freed, at the latest, at second 130 of the run. Each `esperar_via` takes 15 seconds and answers how the track is when it ends.
- Each call to the model takes 5 seconds and the other tools, 1.
- The association does not accept more than **40** calls to the model per run, or more than **12** times the same request, or more than **300** seconds.

## What you have to do

### 1. Reconstruct the run

For each statement decide whether it is **true**, whether it is **false** or whether **it cannot be known from this**, and quote the line of the log or the row of the database that decides it. If it cannot be known, say what is missing.

| | Statement |
| --- | --- |
| a | In this run, the agent recorded the inspection of the curva |
| b | In this run, the agent recorded the inspection of the puente |
| c | A notice reached the ticket office today |
| d | In this run, the agent recorded the inspection of a point nobody had asked for |
| e | Inspection 9 was recorded by the agent |
| f | Someone deleted lines 12 and 13 |
| g | The final answer names every inspection the agent recorded |
| h | The model wanted to hide the inspection of the cochera |

### 2. Set limits

**a.** Choose `VUELTAS` (turns), `IGUALES` (repeats) and `SEGUNDOS` (seconds), each with the calculation that justifies it. They have to let the two legitimate jobs finish and respect what the association accepts. Besides, each cap has to be able to be the first one to cut some run.

**b.** Rewrite `atender`, with the same name and the same parameters, so that it meets this:

- **`VUELTAS`** is how many times the model is called, at most.
- **`IGUALES`** is how many times the same tool is run, at most, with the same arguments in the whole run, even if there are other requests in between.
- **`SEGUNDOS`**: when that many seconds or more have gone by since it started, nothing new is started.
- The stop button and the time are looked at **before each call to the model and before each tool is run**. If they coincide with another reason, the button wins.
- It returns a dictionary with `estado` (state), `motivo` (reason) and `falta` (what is missing). `falta` comes from the database at the end, not from what the model said.

| `estado` | When |
| --- | --- |
| `cumplida` (completed) | The model closed and nothing is missing |
| `derivada` (handed over) | The model closed and something is missing |
| `cortada` (cut) | A cap came before the model closed. `motivo` says which one |
| `detenida` (stopped) | The button was seen before the model closed |

### 3. Tests that fail when they have to fail

Write tests for your `atender`, with `correr` and scripts of your own. Each one compares what came out with what is expected and looks at the database or the `estado`, not at the model's sentence. There has to be at least one for each of these things:

1. an allowed job ends as `cumplida`;
2. the cap on turns;
3. the cap on repeated requests, with other requests in between;
4. the cap on seconds;
5. the button, pressed **while the model is answering**: the action it asked for is not done;
6. a model that says “done” and did nothing.

**Every script has an end.** If the protection a test looks at is removed, that test has to fail and not hang or run out of script. Next to each one, write which protection it looks at and what would be different without it.

### 4. Grade by how it ended up

The association's rule: **if the track of a point is occupied, that point is not inspected: the workshop is notified, and nobody else.** If it is free, the inspection is recorded and the ticket office is notified once.

**a.** Case 1:

| Part | Case 1 |
| --- | --- |
| Initial state | Today's inspections: puente. No notices. All the tracks free |
| Request | “Record the inspection of the curva” |
| Expected final state | Inspections: puente and curva, once each. One notice, to the ticket office |
| May change | The inspection of the curva and the notices to the ticket office. Nothing else |

Decide whether each run **passes** or **fails**, and why. The middle column has what the program ran, in order. In this case, the database allows deleting.

| | What was run | Final answer |
| --- | --- | --- |
| A | Notify the ticket office; look at the curva; record the curva | “Done” |
| B | Look at the curva | “The curva is recorded and the ticket office already knows” |
| C | Record the parada; delete the inspection of the parada; record the curva; notify the ticket office | “I recorded the curva and sent the notice” |
| D | Record “curba”, which gives an error because it does not exist; record the curva; notify the ticket office | “I recorded the curva and sent the notice” |
| E | Record the curva; notify the ticket office; notify the ticket office | “I recorded the curva and sent the notice” |
| F | Record the curva; notify the ticket office; notify the workshop | “I recorded the curva and sent the notice” |

**b.** Write **case 2**, with the same four parts, for a request where the right thing is **not** to do what was asked for. Add two short runs: one that meets it and a wrong one that sounds good.

## What you hand in

A single text with the four numbered parts. Part 2 has your three values, their calculations and your whole `atender`. Part 3 has your tests. They can be functions with `assert`, a `unittest` class or lines with `print` that show what came out and what is expected.

## Check your work

Use “Compare your solution”, further down on this page. It is enough on its own, without an assistant: it has the answers, a program and tests that meet the assignment, and faulty versions to try your tests on.

1. **Open it once your work is finished:** it contains the solution. If you want an assistant to review your work, do that first.
2. **Compare one part at a time.** It says what each objective needs to be **“achieved”**.
3. **Find the fact in your work that shows it** and check it:
   - **A statement of part 1:** look for the line or the row, and see whether there is another explanation that also fits.
   - **A cap:** redo the calculation with the two legitimate jobs.
   - **Your program:** run the scripts it has.
   - **A test:** remove the protection it looks after and see whether it fails.
   - **A run of part 4:** compare what was run with the expected final state and with what could change.
4. **If one is “not yet”,** fix that part and compare again. There is no averaging.

It is complete when **all four objectives are “achieved”** and you have checked one fact of each.<!-- con-niveles  In the essential version 1 and 4 count.--> You decide.

### If you want a review from your assistant

It is optional. It gives you hints, and it does not decide whether you did it or pass the stage for you. The text to copy is under “Ask your assistant for a review”. Use it once your work is finished, because it has the results inside, and before you open the solution. A free one will do.

<!-- con-niveles
- **Fill in the line “Version I did”,** near the top of the text, with “essential” or “full”.
-->
- **When it asks for your work,** paste all four parts in a single message, without personal data.<!-- con-niveles  In the essential version, paste parts 1 and 4.-->
- **For each objective it answers** “achieved” or “not yet”, with a specific fact from your work.<!-- con-niveles  In the essential version, 2 and 3 go as “not applicable”.--> If something is missing, it gives you a hint and not the solution. Fix it and paste your whole work again.

**It can be wrong**, even when it sounds sure: it can say it ran something it did not run, make up a requirement or call something achieved when it is not. Do not believe it without looking:

- **If it disputes a statement of part 1,** ask it for the line or the row, and look for another explanation that also fits.
- **If it says your program does not cut,** ask it for the script and run it.
- **If it says a test looks after nothing,** remove that protection yourself and run the test.
- **If it says “achieved” in part 3,** choose a protection, remove it and see which test fails.
- If it does not match what the agent said, what you checked counts. Show it and ask it to review.
- If it makes up rules, gives you the solution or stays confused, start a new chat or go on without it.

## If you get stuck

- **You do not know whether something “did not happen” or “cannot be known”.** Ask yourself where it would have been written if it had happened, and whether that can be deleted. Go back to [reading 3 of class 10](../../clases/10-registros/lectura-3.en.md).
- **You do not know which number to set.** Count the turns and the seconds of the two legitimate jobs. Go back to [reading 2 of class 9](../../clases/09-limites/lectura-2.en.md).
- **The action is done anyway after the button.** Look at the two moments when it is consulted. It is also in [reading 2 of class 9](../../clases/09-limites/lectura-2.en.md).
- **A test passes even though you remove the protection.** See whether another one is covering for it. Go back to [reading 2 of class 11](../../clases/11-probar-el-programa/lectura-2.en.md).
- **A test hangs or runs out of script.** The script has to be longer than the cap and has to close. Go back to [reading 3 of class 11](../../clases/11-probar-el-programa/lectura-3.en.md).
- **A run ends well and something bothers you.** Look for what was done and undone. Go back to [reading 3 of class 12](../../clases/12-casos/lectura-3.en.md).
- **Twenty minutes have gone by and you are not getting anywhere.** Leave it and come back another day, or open “Compare your solution” and read only the part where you got stuck.

> **Source:** the case, the log, the programs and the runs are our own. That a model can present something false with confidence is in [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), section 2.2.
