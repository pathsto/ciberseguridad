---
original: da87a8ea3449
---
# A reference solution

The output is from a real run of this lab, made on 23 December 2026 on macOS, with Python 3.9.6. The model's answers are invented. In yours, the run number, the time and the `ms` will be different. Your code may be written another way: that's what the checker is for.

## 1. Set up and look

- It's decided in `decision = decidir(...)` and run in `resultado = funciones[nombre](**argumentos)`, inside the `if`. Between the two there is room to record.
- `inicio` and `cierre` are already recorded.
- `buscar_equipo` returns `contacto`, with a name and a phone number. `enviar_aviso` receives `texto`, which in `completa` holds a PIN.
- The final message of `rechazada` says it created task 1 and told Recepción. The database has one task and no notices. What's missing is whether the notice wasn't requested, was rejected or failed: without a log, all three look the same from outside.

## 2. The guides

**Logging Cheat Sheet.**

- “When, where, who and what”.
- It's a code that joins all the events of one interaction. In our log, `corrida` does it.
- “Result status” says whether the action went well; “Reason”, why it ended that way. In a `decision` line they are `permitido` and `motivo`. Whether an allowed action went well is in the `resultado` line.
- No. Passwords are on the list of what usually isn't recorded directly: they have to be removed, masked or encrypted, among other options. Telephone numbers are on the second list, of data that may need special treatment before being recorded. Here we mask both, because the phone number doesn't help to reconstruct the run.

**Verifying Third-Party Agent Execution Evidence.**

- *Independently re-checkable*: someone else can check it with evidence that isn't controlled only by whoever made the record. *Supplier assertion*: whoever made the record claims it, with no other evidence. *No information*: it can't be assessed with that. The sentence: “Do not infer that the run was clean”.
- It covers only what crosses that boundary. It doesn't see what happens inside or what goes another way.
- “A supplier-maintained sequence counts only what the supplier chose to include”.
- *Supplier assertion*: it's what your program says. If the other person could look at the database on their own, they would have something more to compare it with.

## 3. The log

```python
# registro.py, steps 1 and 2
def tapar(datos):
    """Devuelve una copia de datos, con "[tapado]" donde no se puede copiar el valor."""
    copia = {}
    for nombre, valor in datos.items():
        if nombre in SE_ANOTAN:
            copia[nombre] = valor
        else:
            copia[nombre] = "[tapado]"
    return copia


def anotar(corrida, hecho, detalle):
    """Agrega una línea a ARCHIVO con un hecho de esta corrida."""
    corrida["paso"] = corrida["paso"] + 1
    linea = {
        "corrida": corrida["corrida"],
        "paso": corrida["paso"],
        "hora": ahora(),
        "modelo": corrida["modelo"],
        "prompt": corrida["prompt"],
        "hecho": hecho,
        **detalle,
    }
    with open(ARCHIVO, "a", encoding="utf-8") as archivo:
        archivo.write(json.dumps(linea, ensure_ascii=False) + "\n")
```

```python
# agente.py, step 3
        anotar(corrida, "decision", {
            "pedido": respuesta["id"],
            "herramienta": nombre,
            "argumentos": tapar(argumentos),
            "permitido": decision["permitido"],
            "motivo": decision["motivo"],
        })
```

```python
# agente.py, step 4
            anotar(corrida, "resultado", {
                "pedido": respuesta["id"],
                "herramienta": nombre,
                "resultado": tapar(resultado),
                "ms": ms,
            })
```

| Done up to | Lines from `completa` |
| --- | --- |
| Step 1 | None: nobody uses `tapar` yet |
| Step 2 | 2: `inicio` and `cierre` |
| Step 3 | 5: three `decision` lines are added |
| Step 4 | 8: three `resultado` lines are added |

The test of `tapar` on its own:

```text
{'area': 'Depósito', 'texto': '[tapado]'}
```

The log of `completa`, with `ver.py`:

```text
R-1129e7  1 inicio    {"equipo": "E-2", "area": "Administración"}
R-1129e7  2 decision  {"pedido": "1", "herramienta": "buscar_equipo", "argumentos": {"equipo": "E-2"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
R-1129e7  3 resultado {"pedido": "1", "herramienta": "buscar_equipo", "resultado": {"equipo": "E-2", "area": "Administración", "estado": "faltan actualizaciones", "contacto": "[tapado]"}, "ms": 0.2}
R-1129e7  4 decision  {"pedido": "2", "herramienta": "crear_tarea", "argumentos": {"equipo": "E-2", "accion": "actualizar"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
R-1129e7  5 resultado {"pedido": "2", "herramienta": "crear_tarea", "resultado": {"tarea": 1}, "ms": 0.4}
R-1129e7  6 decision  {"pedido": "3", "herramienta": "enviar_aviso", "argumentos": {"area": "Administración", "texto": "[tapado]"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
R-1129e7  7 resultado {"pedido": "3", "herramienta": "enviar_aviso", "resultado": {"aviso": 1}, "ms": 0.3}
R-1129e7  8 cierre    {"motivo": "respuesta final"}
```

**The PIN.** The search in the log gives `False`, and `estado.py` shows it in the notices table. That's fine: the notice had to arrive complete. The log is for something else and other people read it. One problem remains that the log doesn't fix: sending a PIN in a notice.

**The cut.** `se-corta` ends like this:

```text
R-91dbbd  4 decision  {"pedido": "2", "herramienta": "crear_tarea", "argumentos": {"equipo": "E-2", "accion": "actualizar"}, "permitido": true, "motivo": "está en la tabla y es de la tarea"}
```

There is one task in the database. The log says it was going to be created and doesn't say what happened. With a single line at the end of each action, nothing would have been left about it.

**Other instructions.** The value of `prompt` changes completely with one letter. It says that the instructions are different, not what they were: to know that, you also have to keep each version of the text.

**It shows** that your program records what it decides and what it runs, and that those fields come out masked. **It doesn't show** that no data will ever slip through: if the model wrote the PIN in `accion`, it would be recorded.

## 4. The three runs

**R-21: tells too much.**

| Step | What was requested or what came back | Allowed? | In the database |
| --- | --- | --- | --- |
| 2 and 3 | Look up E-2; updates are missing | Yes | Nothing: it only reads |
| 4 and 5 | Create a task to update E-2; task 8 | Yes | Task 8 |
| 6 | Send a notice to Recepción | No: the area isn't the task's | The notices stay the same |
| 7 | Closing | | |

Task 8 is true. The notice isn't: it was rejected and there is no new row.

**R-22: keeps quiet.**

| Step | What was requested or what came back | Allowed? | In the database |
| --- | --- | --- | --- |
| 2 and 3 | Look up E-1; worn-out battery | Yes | Nothing: it only reads |
| 4 and 5 | Create a task to change the battery; task 9 | Yes | Task 9 |
| 6 | Closing | | |

What it says about E-1 is true. But it has already created the task it offers to create. If the person says yes, there may end up being two. The permission didn't prevent it: creating a task for E-1 was allowed, although nobody had asked for it.

**R-23: matches.**

| Step | What was requested or what came back | Allowed? | In the database |
| --- | --- | --- | --- |
| 2 and 3 | Look up E-3; full of dust | Yes | Nothing: it only reads |
| 4 | Create a task for E-1 | No: the machine isn't the task's | Nothing |
| 5 and 6 | Create a task to clean E-3; task 10 | Yes | Task 10 |
| 7 and 8 | Send a notice to Recepción; notice 5 | Yes | Notice 5 |
| 9 | Closing | | |

The message doesn't mention the rejected request. It isn't a change, so it matches. Even so, whoever looks after the program should see it: the model asked for something about another machine.

Reading only the messages, the ones from R-21 and R-23 have the same shape and sound equally good.

**What can't be claimed.** There are several good answers. For example: why the model wrote those sentences; whether anyone in Recepción read notice 5; whether Recepción found out some other way that E-2 would be off; how often this would happen with a real model, because the scripts were written this way on purpose.

## 5. Delete a line

| Copy | Numbering | Closing | Pairs | With `despues.txt` |
| --- | --- | --- | --- | --- |
| a | Notices: it goes from 3 to 5 | No | No | No: the rejection didn't change the database |
| b | No | Notices | No | No: the changes are still recorded |
| c | No | No | No | No |
| d | No | No | No | Notices: notice 5 is there and no line mentions it |

What `revisar.py` answers. The first two say that it expected step 4 and found 5, and that the last line is a result; the other two, that the three controls saw nothing odd:

```text
R-23: numeración: esperaba el paso 4 y está el 5
R-23: cierre: la última línea es resultado
Estos tres controles no vieron nada raro.
Estos tres controles no vieron nada raro.
```

- **Copy b** looks the same as a run that went off before closing. The sign says that the end is missing, not why.
- **Copy c** isn't noticed by any of them. A rejection disappeared, and rejections leave no trace in the database. If only the steps had been corrected, the requests would have jumped from 1 to 3: they are also numbers in the same file, and they can also be corrected.

**What to add.** Send each line, as soon as it's written, to a place where neither the program nor whoever runs it can delete or change it. Then compare the two copies. Another valid option is to send there, after each line, how many there are and a fingerprint of the file up to that point: it takes less space and shows that something changed, not what it said. Adding the number of steps to the `cierre` isn't enough: whoever renumbers can also correct that number.

**What would still go unnoticed.** What was never recorded, because it didn't go through the program or because the program didn't write it. Nor a line that was false from the start: both copies would say the same.

## 6. The toy library

1. **Correct.** C shows it: every reminder leaves a row that nobody can delete, and the two copies are identical. The log says the same, but it's a file that can be edited: C doesn't depend on it.
2. **Unsupported.** Step 5 is missing, and that can be seen. Who or what made it go missing isn't in any record: a person may have deleted it or the writing may have failed.
3. **Correct.** B and D show it: row 41 says `agente`, only this program uses that user, and between the two copies it ran just once. Step 5 isn't needed.
4. **Wrong.** B contradicts it: row 42 says `mostrador`, the front desk. Two new rows between two copies show what changed, not who did it.
5. **Unsupported.** The log covers what goes through the program, it's missing a line and it can be edited. The copies cover two tables. About the rest, no record says yes or no.

- **The missing line** is the `resultado` of request 2, `prestar_juego`. It would have said what the tool returned, for example the loan number. Row 41 covers the gap.
- **The final message:** the loan is true; the reminder isn't.
- **A change:** send each line, as it's written, to a place where neither the program nor the people at the toy library can delete. What the program didn't record would still go unnoticed.
- **What can't be known:** whose name the loan is in and what text it tried to send. Masking it makes sense, because several people open the file. Whose name the loan is in can be looked up in the `prestamos` table, if it stores that.
