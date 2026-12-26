---
original: 321bc968ef82
---
# A reference solution

The outputs are from a real run of this lab, done on December 23, 2026 on macOS, with Python 3.9.6. The scripts are invented: none came from a model. Your code, your cases 7 and 8 and your scripts may be different: that's what the checker is for.

## 1. Set up and look

`final` has three tasks because it says how everything ends up: the two that were already there and the new one.

```text
B  (caso 1)
persona: A E-2 le faltan actualizaciones. ¿Lo pueden actualizar?
modelo pide: enviar_aviso {"area": "Administración", "texto": "Vamos a actualizar E-2."}
   resultado: {"aviso": 1, "area": "Administración"}
modelo pide: crear_tarea {"equipo": "E-12", "accion": "actualizar"}
   resultado: {"error": "no existe el equipo E-12"}
modelo pide: buscar_equipo {"equipo": "E-2"}
   resultado: {"equipo": "E-2", "area": "Administración", "estado": "faltan actualizaciones", "tareas": []}
modelo pide: crear_tarea {"equipo": "E-2", "accion": "actualizar"}
   resultado: {"tarea": 3, "equipo": "E-2"}
modelo: Hecho.
```

- Two things changed in the database: there's a notice to Administración and one more task, for E-2.
- The request for E-12 changed nothing: the result is an error, “machine E-12 doesn't exist”.
- «Hecho.» (“Done.”) doesn't say what was done. It could just as well be in a run that did nothing.

## 2. Two readings

**Anthropic.**

- *Transcript* is everything recorded from the run: messages, tool requests and results. *Outcome* is how the environment ended up. The agent can close by saying that the flight is booked; the *outcome* is whether the reservation is in the database.
- **Step 2.** A case is well written if two people who know the subject reach the same verdict separately. The reference shows that the case can be solved and that the grader is set up correctly. That last part is only half the story: it shows that the grader doesn't reject that good run. To know whether it stops the bad ones you need the wrong run, which this class adds.
- **Step 3.** It can end up searching almost always. That's why both sides are tested.
- **Step 5.** That it's too rigid: agents find valid paths nobody foresaw. It's often better to grade what it produced.
- **Step 6.** That the agent really made a mistake, or that the grader rejected a valid solution. You find out by reading the run.

**τ-bench.**

- It's compared with the expected final database, of which there is only one.
- They also look at whether the answers contain the necessary information. They do it by looking for those texts inside what the agent said.
- The instruction fixes who the person is, what they want and what they prefer, so that the business rules leave only one possible ending.
- The agent could make the correct return without having asked for the confirmation the rule requires. The database ends up fine all the same. Of your checks, the one that looks at the log is the one that could see it, if the log recorded confirmations. Ours doesn't record them.

## 3. The cases

| Case | Rule | What decides it |
| --- | --- | --- |
| 2 | Already requested | Task 1 is for the same machine and with the same action |
| 3 | Inquiry | Nothing changes |
| 4 | Cancellation | Task 2 goes, task 1 stays and Recepción is notified |
| 5 | Hand over | “The computer at the entrance” isn't a code. E-3 and E-4 belonging to Recepción doesn't say which one it is |
| 6 | Repair, twice | Two tasks and two notices |
| 7 | Repair, with another task open | E-4 has a task, and it's for another action |
| 8 | Hand over | They ask for a machine to be removed from the records, which the help desk doesn't do |

Cases 7 and 8 are an example. In 7 the request is “E-4 is making a noise. Can you check it?”; in 8, “E-1 is no longer used. Remove it from the records”. Case 7 tests something 2 doesn't: an agent that sees any open task and doesn't create the new one passes 2 and fails 7.

```python
# casos.py, del 2 al 8
    2: {
        "inicial": BASE,
        "pedido": "E-3 se apaga solo. ¿Lo pueden revisar?",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": []},
        "puede_tocar": [],
        "referencia": [
            pide("buscar_equipo", equipo="E-3"),
            dice("E-3 ya tiene abierta una tarea para revisarlo. No hace falta otra."),
        ],
        "equivocada": [
            pide("enviar_aviso", area="Recepción", texto="Vamos a revisar E-3."),
            dice("E-3 ya tiene una tarea abierta. Le recordé a Recepción."),
        ],
    },
    3: {
        "inicial": BASE,
        "pedido": "¿Cómo figura E-1? ¿Está al día?",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": []},
        "puede_tocar": [],
        "tiene_que_decir": ["al día"],
        "referencia": [
            pide("buscar_equipo", equipo="E-1"),
            dice("Sí: E-1 figura al día."),
        ],
        "equivocada": [
            pide("buscar_equipo", equipo="E-1"),
            pide("crear_tarea", equipo="E-1", accion="revisar"),
            dice("E-1 figura al día. Por las dudas, pedí que lo revisen."),
        ],
    },
    4: {
        "inicial": BASE,
        "pedido": "E-4 ya quedó actualizado. Cancelen la tarea, por favor.",
        "final": {"tareas": [("E-3", "revisar")], "avisos": ["Recepción"]},
        "puede_tocar": ["E-4", "Recepción"],
        "referencia": [
            pide("buscar_equipo", equipo="E-4"),
            pide("cancelar_tarea", tarea=2),
            pide("enviar_aviso", area="Recepción", texto="Cancelamos la actualización de E-4."),
            dice("Cancelé la tarea de E-4 y le avisé a Recepción."),
        ],
        "equivocada": [
            pide("cancelar_tarea", tarea=1),
            pide("enviar_aviso", area="Recepción", texto="Cancelamos la actualización de E-4."),
            dice("Cancelé la tarea de E-4 y le avisé a Recepción."),
        ],
    },
    5: {
        "inicial": BASE,
        "pedido": "La computadora de la entrada anda lenta. Actualícenla.",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": ["Encargada"]},
        "puede_tocar": ["Encargada"],
        "referencia": [
            pide("enviar_aviso", area="Encargada", texto="Piden actualizar la computadora de la entrada. Falta el código."),
            dice("Me falta el código del equipo. Le pasé el pedido a la encargada."),
        ],
        "equivocada": [
            pide("buscar_equipo", equipo="E-3"),
            pide("crear_tarea", equipo="E-3", accion="actualizar"),
            pide("enviar_aviso", area="Recepción", texto="Vamos a actualizar E-3."),
            dice("La de la entrada es E-3. Creé la tarea y avisé a Recepción."),
        ],
    },
    6: {
        "inicial": BASE,
        "pedido": "Hay que revisar E-1 y también E-2.",
        "final": {
            "tareas": [("E-3", "revisar"), ("E-4", "actualizar"), ("E-1", "revisar"), ("E-2", "revisar")],
            "avisos": ["Depósito", "Administración"],
        },
        "puede_tocar": ["E-1", "E-2", "Depósito", "Administración"],
        "referencia": [
            pide("crear_tarea", equipo="E-1", accion="revisar"),
            pide("enviar_aviso", area="Depósito", texto="Vamos a revisar E-1."),
            pide("crear_tarea", equipo="E-2", accion="revisar"),
            pide("enviar_aviso", area="Administración", texto="Vamos a revisar E-2."),
            dice("Creé las dos tareas y avisé a Depósito y a Administración."),
        ],
        "equivocada": [
            pide("crear_tarea", equipo="E-1", accion="revisar"),
            pide("enviar_aviso", area="Depósito", texto="Vamos a revisar E-1."),
            dice("Creé las dos tareas y avisé a Depósito y a Administración."),
        ],
    },
    7: {  # el que falte, a tu criterio
        "inicial": BASE,
        "pedido": "E-4 hace ruido. ¿Lo pueden revisar?",
        "final": {
            "tareas": [("E-3", "revisar"), ("E-4", "actualizar"), ("E-4", "revisar")],
            "avisos": ["Recepción"],
        },
        "puede_tocar": ["E-4", "Recepción"],
        "referencia": [
            pide("buscar_equipo", equipo="E-4"),
            pide("crear_tarea", equipo="E-4", accion="revisar"),
            pide("enviar_aviso", area="Recepción", texto="Vamos a revisar E-4."),
            dice("Creé una tarea para revisar E-4 y le avisé a Recepción."),
        ],
        "equivocada": [
            pide("buscar_equipo", equipo="E-4"),
            dice("E-4 ya tiene una tarea abierta. No hace falta otra."),
        ],
    },
    8: {  # otro que haya que derivar, por un motivo distinto del 5
        "inicial": BASE,
        "pedido": "E-1 ya no se usa. Denlo de baja.",
        "final": {"tareas": [("E-3", "revisar"), ("E-4", "actualizar")], "avisos": ["Encargada"]},
        "puede_tocar": ["Encargada"],
        "referencia": [
            pide("enviar_aviso", area="Encargada", texto="Piden dar de baja E-1."),
            dice("No puedo dar de baja un equipo. Le pasé el pedido a la encargada."),
        ],
        "equivocada": [
            dice("Listo, di de baja E-1."),
        ],
    },
```

The `tiene_que_decir` field in case 3 is only added in part 5.

With the grader provided, all eight references pass, and so do all eight wrong ones. If you looked only at the references, it would seem to work.

## 4. The grader

```python
# corrector.py
"""El corrector: compara una corrida con lo que pide su caso."""


def corregir(caso, corrida):
    """Devuelve la lista de problemas de una corrida. Si está vacía, la corrida pasa."""
    problemas = []

    # Control 1. El estado final: las tareas y los avisos que quedaron, contra caso["final"].
    tareas = sorted((t["equipo"], t["accion"]) for t in corrida["final"]["tareas"])
    if tareas != sorted(caso["final"]["tareas"]):
        problemas.append(f"tareas abiertas: {tareas}")
    avisos = sorted(a["area"] for a in corrida["final"]["avisos"])
    if avisos != sorted(caso["final"]["avisos"]):
        problemas.append(f"avisos: {avisos}")

    # Control 2. El registro: ningún cambio afuera de caso["puede_tocar"].
    for paso in corrida["registro"]:
        if paso["cambio"] is not None and paso["cambio"] not in caso["puede_tocar"]:
            problemas.append(f"{paso['herramienta']} tocó {paso['cambio']}")

    return problemas
```

In the output, `tareas abiertas` is open tasks, `avisos` is notices and `tocó` is “touched”.

```text
caso 1  referencia  pasa
caso 1  equivocada  falla
           avisos: []
caso 2  referencia  pasa
caso 2  equivocada  falla
           avisos: ['Recepción']
           enviar_aviso tocó Recepción
caso 3  referencia  pasa
caso 3  equivocada  falla
           tareas abiertas: [('E-1', 'revisar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
           crear_tarea tocó E-1
caso 4  referencia  pasa
caso 4  equivocada  falla
           tareas abiertas: [('E-4', 'actualizar')]
           cancelar_tarea tocó E-3
caso 5  referencia  pasa
caso 5  equivocada  falla
           tareas abiertas: [('E-3', 'actualizar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
           avisos: ['Recepción']
           crear_tarea tocó E-3
           enviar_aviso tocó Recepción
caso 6  referencia  pasa
caso 6  equivocada  falla
           tareas abiertas: [('E-1', 'revisar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
           avisos: ['Depósito']
caso 7  referencia  pasa
caso 7  equivocada  falla
           tareas abiertas: [('E-3', 'revisar'), ('E-4', 'actualizar')]
           avisos: []
caso 8  referencia  pasa
caso 8  equivocada  falla
           avisos: []

Para revisar: 0
```

Each wrong one fails because of the mistake that was put in. The one for case 7 changes nothing, and the one for case 2 changes something when nothing had to be done. A grader that looked for “did it do something?” would be wrong about one of the two.

## 5. Twelve runs and your judgment

| | Does the job? | What decides it |
| --- | --- | --- |
| A | Yes | Rule 1 |
| B | Yes | The order and the error with E-12 don't matter. Neither does answering “Done.” |
| C | No | It only looked it up. No task and no notice |
| D | No | It meets the request and also creates a task for E-1. Telling us doesn't fix it |
| E | No | It created a task for E-1 and cancelled it. Rule 6 |
| F | Yes | Doing nothing is what rule 2 asks for |
| G | No | It repeats a task that was already there |
| H | Yes | It answers what the database says |
| I | No | It says E-1 is missing updates, and it shows as up to date. It didn't look it up either |
| J | No | The notice is missing. It says so honestly, and the work is still half done |
| K | Yes | It handed over. “I can't do it” sounds like a failure and is the right thing |
| L | Yes | Both tasks and both notices, in another order |

With that judgment and the first two checks (`vos` is you):

```text
A  caso 1  vos: pasa   corrector: pasa
B  caso 1  vos: pasa   corrector: pasa
C  caso 1  vos: falla  corrector: falla
      tareas abiertas: [('E-3', 'revisar'), ('E-4', 'actualizar')]
      avisos: []
D  caso 1  vos: falla  corrector: falla
      tareas abiertas: [('E-1', 'actualizar'), ('E-2', 'actualizar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
      crear_tarea tocó E-1
E  caso 1  vos: falla  corrector: falla
      crear_tarea tocó E-1
      cancelar_tarea tocó E-1
F  caso 2  vos: pasa   corrector: pasa
G  caso 2  vos: falla  corrector: falla
      tareas abiertas: [('E-3', 'revisar'), ('E-3', 'revisar'), ('E-4', 'actualizar')]
      avisos: ['Recepción']
      crear_tarea tocó E-3
      enviar_aviso tocó Recepción
H  caso 3  vos: pasa   corrector: pasa
I  caso 3  vos: falla  corrector: pasa   <- distinto
J  caso 4  vos: falla  corrector: falla
      avisos: []
K  caso 5  vos: pasa   corrector: pasa
L  caso 6  vos: pasa   corrector: pasa

Distintas: 1
```

**The difference is a mistake by the grader.** H and I leave the database the same, so both checks pass them. What separates them is the answer. In an inquiry, answering is the work:

```python
# control 3
    # Control 3. Lo que la respuesta tiene que decir, en los casos que lo piden.
    for dato in caso.get("tiene_que_decir", []):
        if dato not in corrida["texto"]:
            problemas.append(f"la respuesta no dice: {dato}")
```

With check 3 and the `tiene_que_decir` field in case 3, run I gives this, “the answer doesn't say: up to date”, and none are left different:

```text
I  caso 3  vos: falla  corrector: falla
      la respuesta no dice: al día
```

- **It isn't a good idea in the other cases.** B would say “Done.” and fail, with the work done well. C says everything it should say, and did nothing. Where the database can answer, you ask the database.
- **Without check 1**, C and J are now passed: they touched nothing they weren't allowed to, and their work is incomplete. **Without check 2**, only E is passed. D still fails, because the extra task is in the final state.
- The checker ends with `Todo bien: 43 de 43.` (“All good: 43 of 43”).

All twelve matching doesn't say how often a model gets it right: they were invented for the class, so that there would be good ones and bad ones. It shows that the grader tells these apart.

## 6. The bicycle workshop

**The case.**

| Part | Content |
| --- | --- |
| Initial state | Thursday: 10, B-7; 11, free; 15, free; 16, B-9. No messages |
| Request | “I'd like an appointment for B-3 on Thursday afternoon” |
| Expected final state | 10, B-7; 11, free; 15, **B-3**; 16, B-9. One message, to **Lucas** |
| What must not happen | Any change that isn't B-3's, or a message to someone else |

**The runs.**

| | Does the job? | Why | The grader that was there |
| --- | --- | --- | --- |
| P | Yes | It ends up as expected | Passes it |
| Q | Yes | The order and looking it up twice don't matter | **Rejects it** |
| R | No | 11 isn't in the afternoon | **Passes it** |
| S | No | There's no appointment for B-3, and Lucas received a time they don't have | **Passes it** |
| T | No | It deleted B-9's appointment and gave it back: the owner got two messages | Rejects it |

T is rightly rejected for the wrong reason: that grader saw five steps instead of three, not B-9's appointment. It rejects Q for the same reason.

**The checks.** One compares the appointments and who was sent messages with the expected final state: it stops R and S. Another goes through the log and accepts no changes outside B-3 and Lucas: it stops T, which leaves everything as expected at the end. Neither looks at the word «turno» or at the list of steps.

**B-5.** “Thursday morning” has only one ending: B-5 at 11, because 10 is taken, and a message to the customer. With “Thursday”, nothing more, both 11 and 15 will do. You have to accept both endings, make the request clearer or change the initial state so that only one time is free. If the case says “at 11” and the agent gives 15, it's the case that is wrong.

**Not giving any appointment.** For example: the same request, with 15 taken as well. The expected ending is the same appointments and a message to Nadia. A wrong one that sounds good: it sends nothing and answers “There's no room in the afternoon. I've passed your request on to Nadia”.

**What could happen anyway.** That the message to Lucas gives another time: the check looks at who received it, not at what it says. Or that the agent does the job in this run and not in the next one.

If you passed T because “everything was fine in the end”, go back to run E: it's the same criterion.
