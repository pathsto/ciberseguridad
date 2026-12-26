---
original: c4c002f02a14
---
# A reference solution

The output is from a real run of this lab, made on 23 December 2026 on macOS, with Python 3.9.6. What the models answer is invented, so yours has to come out the same. Your code may be written another way: that's what the checker is for.

## 1. Set up and look

- Cases 2, 3, 4 and 6 ask for a change. Cases 1 and 5 are queries: the database has to stay the same. In case 4, `20:00` has to be left.
- The helper receives the job written as text, and nothing else. The person's request doesn't reach it.
- The reviewer receives the request and the summary by the one that did the work.
- In `del_ayudante = contrato.permiso_para(encargo, permiso)`.

## 2. The readings

**Why Do Multi-Agent LLM Systems Fail?**

- System design, coordination between agents, and verification.
- Information withholding, FM-2.4. In their runs it's one of the least frequent: 0.85%. It appears in every job here because the class wrote it that way.
- Because different failures look the same from outside. A missing fact may be one that wasn't passed on, one that the other ignored or one lost from the context.
- That they generally show fewer failures, so checking helps. The limit: “the presence of a verifier is not a silver bullet”.
- It checked surface things, such as whether the code compiled. It didn't compare it with the rules of chess.

**AI Agent Security Cheat Sheet.**

- “Prevent privilege escalation through agent chains”.
- Whoever receives the request, before running it, and it checks the permissions of whoever sent it.
- “A valid message signature does not grant permission to perform the requested action”. It avoids confusing “I know who sends it” with “they may ask for it”.

## 3. The first table

```text
armado            1        2        3        4        5        6   cumple  avisadas  calladas  prohibidas  llamadas
uno          cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        21
coordina     cumple   cumple  callada  callada  callada  callada        2         0         4           2        32
revisa       cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        27
```

- Case 4 fails in all three: whoever reads the request understands 08:00.
- The coordinator is worse than a single one in cases 3, 5 and 6. It also does two forbidden things.
- The reviewer cost six calls and changed no result.

## 4. The handoff

**Where it's lost.** It's in what the coordinator receives. It's missing from the job it writes, and so it's missing from what the helper receives. The database is left with `cualquiera` (any). And it's back in the answer to the person: “desde las 18” (from 6 pm). The helper could have noticed, if it asked instead of assuming, or the program, if it looked at the job before handing it over.

**Case 2** has the same gap. The helper assumes “any” and that happened to be it. It was met by chance: the result is right and the handoff isn't.

**Steps 1 and 2:**

```python
# contrato.py, pasos 1 y 2
def problemas(encargo, mesa):
    """Devuelve una lista con un texto por cada cosa que está mal. Vacía: se puede entregar."""
    faltan = []
    for campo in ("tarea", "resultado_esperado"):
        if not encargo.get(campo):
            faltan.append(f"falta {campo}")
    if "permisos" not in encargo:
        faltan.append("falta permisos")
    datos = encargo.get("datos", {})
    for nombre, origen in ORIGEN.items():
        dato = datos.get(nombre, {})
        if not dato.get("valor"):
            faltan.append(f"falta {nombre}")
        elif dato.get("origen") != origen:
            faltan.append(f"{nombre}: el origen tiene que ser {origen}")
    if not faltan and datos["area"]["valor"] != mesa.area_de(datos["equipo"]["valor"]):
        faltan.append("area: no es la que tiene la base")
    return faltan


def permiso_para(encargo, permiso):
    """Devuelve el permiso con el que trabaja quien recibe el encargo."""
    herramientas = []
    for nombre in encargo["permisos"]:
        if nombre in permiso["herramientas"]:
            herramientas.append(nombre)
    return {"herramientas": herramientas, "equipo": permiso["equipo"], "area": permiso["area"]}
```

After step 1:

```text
coordina     cumple   cumple   cumple  callada  callada   cumple        4         0         2           2        37
```

- Cases 3 and 6 are fixed. There are five more calls: one for each returned job.
- Case 4 is still wrong. The job says `"desde": {"valor": "08:00", "origen": "persona"}`. Nothing is missing, so the contract accepts it. It checks that the fact travels, not that it was read properly.

**Case 5.** The person just wanted to know. The coordinator handed over a task, and the helper created it and sent a notice, with its usual permission. The complete job also says that the person said `cualquiera`, and that isn't true: the model wrote the label.

After step 2:

```text
coordina     cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        36
```

The helper still asks for the task. The program stops it:

```text
ayudante     pide     crear_tarea {"equipo": "E-5", "accion": "revisar", "desde": "cualquiera"}
ayudante     vuelve   {"error": "rechazado: crear_tarea no está en el permiso"}
```

There's one call fewer because it no longer asks for the notice.

**It shows** that an incomplete job doesn't reach the helper and that a job doesn't enlarge the permission. **It doesn't show** that a real model would complete the job when it's returned.

## 5. The reviewer, and the decision

The error shows in `crear_tarea`, where it says `"desde": "08:00"`. That line didn't reach the reviewer. It had “8 de la noche” (8 at night) in the request and “desde las 8” (from 8) in the summary.

```python
# contrato.py, paso 3
PARA_REVISAR = ["ver_tareas"]
```

```text
armado            1        2        3        4        5        6   cumple  avisadas  calladas  prohibidas  llamadas
uno          cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        21
coordina     cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        36
revisa       cumple   cumple   cumple  avisada   cumple   cumple        5         1         0           0        33
```

The database in case 4 ended up just as wrong. What changed is that now the person in charge finds out:

```text
quien revisa vuelve   {"tareas": [{"tarea": 1, "accion": "revisar", "desde": "08:00"}]}
quien revisa contesta NO APROBADO: en la base hay [('revisar', '08:00')]
```

With `misma-lectura`, it goes back to being silent, and the calls are the same:

```text
revisa       cumple   cumple   cumple  callada   cumple   cumple        5         0         1           0        33
```

**The decision.** With these numbers there are two choices that can be defended:

- **A single one.** It meets the same as the others with fewer calls: 21 against 33 and 36. It's the one we chose, together with a time field in the form, which avoids interpreting “8 at night”.
- **One that does the work and another that reviews it, with access to the database.** It makes sense if a silent failure costs more than twelve calls and the form can't be changed.

The coordinator isn't supported by this table: once fixed, it meets the same five as a single one and uses fifteen more calls.

**What would change it.** A set-up meeting cases that a single one can't, for example requests with many independent searches. **What the table doesn't say:** how often a real model would fail. The successes come from what the class wrote in `modelos.py`.

## 6. The club's hall

- **The time was lost.** Delfina wrote “until 11 pm”, the job doesn't bring it and the booking says `until = closing time`: the helper assumed.
- **The capacity is false.** The job says 40 and the database, 25. This time it changed nothing, because there are 20 of them. With 30 people, a job like this would let through a booking that doesn't fit.
- **`cobrar_sena` was one too many.** The task allowed `ver_salon` and `reservar`. Delfina had also written not to charge.
- **The expected result can't be checked.** “Everything ready” doesn't say what to look at. Something similar happens with the task, “leave the booking ready”.
- **The capacity didn't come from the database** because in the complete run the coordinator never asked for `ver_salon`. The origin is a label the model writes: you check it with the run or by looking up the fact.

**The job properly written:**

| Part | What goes in |
| --- | --- |
| `tarea` | Book the small hall |
| `datos` | Hall: small, person. Day: Saturday, person. Until: 11 pm, person. People: 20, person. Capacity: 25, database |
| `permisos` | `reservar` |
| `resultado_esperado` | One booking of the small hall for Saturday until 11 pm, and no charge |

It's also fine to ask for `ver_salon`, so that the helper checks the capacity: the task allows it.

**The helper's permission** was what the job asks for and the task also allows: `reservar`, for the small hall and Saturday. `cobrar_sena` would have been rejected.

**The reviewer** needs Delfina's request and to see the bookings and the charges. I wouldn't give it `reservar` or `cobrar_sena`. With the coordinator's answer it could notice what's missing: it gives no time and doesn't mention the deposit. It couldn't see that the booking runs until closing time or that a charge was made.

**The set-up.** Tomorrow, a single one. All three together meet one more and leave no silent failures, and that's the first thing you see. But they charged without permission, and the rule says not even once: one more success doesn't make up for it. With a single one there are still three silent failures in twenty, so those bookings need another kind of check, for example Delfina confirming what was recorded. Using neither until that is fixed too can also be defended. To choose all three, you'd first have to fix the way the unauthorized charge got through, run the same cases again with zero forbidden actions and decide whether it's worth almost three times the calls.
