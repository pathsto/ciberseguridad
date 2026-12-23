---
original: 8da06b2fd94e
---
# A reference solution

The output is from a real run of this lab, made on 23 December 2026 on macOS, with Python 3.9.6. The conversation and the rules of the two fake models are invented. Your code can be written differently: that's what the checker is for.

## 1. Set up and read

- The task is in message 2 and the rules, in 1.
- Facts that are still going to be used: the number E-7 (4, and repeated in 5, 6 and 7), the day (14) and the notice to Accounting (8).
- The fact that changed is the day. Message 4 says Thursday and 14 moves it to Friday.
- With `todo`, the cap isn't met: it's 356 words.
- `control.py` looks for `crear una tarea` (create a task), written exactly like that. It doesn't ask about the rules or the day.

## 2. The reading

- The strategy is “Compressing Context”. It names summarization and trimming.

| Failure | What it is | In today's conversation |
| --- | --- | --- |
| Poisoning | A false fact gets in and is used again | None can be seen. It would happen if a message from the model brought a wrong machine and it stayed |
| Distraction | There is so much history that it covers what matters | It can happen: message 10 has 42 words and almost all of them are about the cartridge and Purchasing |
| Confusion | There is too much context, above all tools | Unlikely: there are three tools |
| Clash | There are facts that contradict each other | Yes: Thursday in 4 and Friday in 14 |

- It doesn't have to be full: the page says they may begin making mistakes before that.
- It proposes removing the old instruction or explicitly overriding it. The pair 4 and 14 resembles it. Message 14 overrides it in its own words: “Thursday won't be possible”.

If in the table you put another “it can happen” and said with which message, that's fine too. None of the four rows claims that a model fails: they say what is in the text.

## 3 and 5. What was predicted and what came out

The latest: from 20 to 12 they add up to 139. Message 11 would take the count to 150, so the cut falls between request 11 and its result, 12.

```text
Entran: 12 13 14 15 16 17 18 19 20
Palabras: 139 de 145

bien  el tope se respeta
FALTA la tarea sigue
FALTA ningún resultado sin su pedido
FALTA el equipo E-7 está

El modelo «primero» pide crear_tarea para E-4
El modelo «ultimo» pide crear_tarea para E-4
```

The four checks are, in order: the cap is respected, the task is still there, no result without its request, and machine E-7 is there. The last two lines say which machine each fake model asks for (`pide`) in `crear_tarea`, which creates a task.

The summary: 55 plus 76 makes 131.

```text
Entran: resumen 15 16 17 18 19 20
Palabras: 131 de 145

bien  el tope se respeta
bien  la tarea sigue
bien  ningún resultado sin su pedido
FALTA el equipo E-7 está

El modelo «primero» pide crear_tarea para E-4
El modelo «ultimo» pide crear_tarea para E-4
```

In both, the only machine number left is E-4, the one that had to be left as it is.

What is pinned, with `[1, 2, 4, 8, 14]`: they add up to 88, and the latest ones reach back to 16.

```text
Entran: 1 2 4 8 14 16 17 18 19 20
Palabras: 142 de 145

bien  el tope se respeta
bien  la tarea sigue
bien  ningún resultado sin su pedido
bien  el equipo E-7 está

El modelo «primero» pide crear_tarea para E-7
El modelo «ultimo» pide crear_tarea para E-4
```

| Does it reach the model? | The latest | The summary | What is pinned |
| --- | --- | --- | --- |
| The task | No | Yes | Yes |
| The rules | No | No | Yes |
| The number E-7 | No | No | Yes |
| That it's on Friday | Yes, in 14 | Yes | Yes |
| That Accounting has to be told | No | Yes | Yes |
| No result without its request | No: 12 is left | Yes | Yes |

There are other good lists. With `[1, 2, 6, 8, 14]`, the number arrives through the pair 5 and 6, and the Thursday in 4 doesn't even travel. What has to come out right is the table, not the same numbers.

## 4. The function

```python
# contexto.py: lo que se completa y se escribe
FIJOS = [1, 2, 4, 8, 14]


def con_resumen(mensajes, tope, resumen, hasta):
    """Un mensaje con el resumen de los primeros `hasta` y después los demás, enteros."""
    primero = {"rol": "resumen", "texto": resumen}

    # Paso 1
    contexto = [primero] + mensajes[hasta:]

    if contar(contexto) > tope:
        raise ValueError("el resumen y lo que sigue no entran en el tope")
    return contexto


def con_fijos(mensajes, tope, fijos):
    """Lo fijo entra siempre; con el lugar que sobra, lo más nuevo."""
    grupos = agrupar(mensajes)
    elegidos = []

    # Paso 2
    for grupo in grupos:
        tiene_fijo = False
        for numero in grupo:
            if numero in fijos:
                tiene_fijo = True
        if tiene_fijo or grupo == grupos[-1]:
            elegidos.append(grupo)

    # Paso 3
    if contar(tomar(mensajes, elegidos)) > tope:
        raise ValueError("lo fijo no entra en el tope")

    # Paso 4
    for grupo in reversed(grupos):
        if grupo in elegidos:
            continue
        if contar(tomar(mensajes, elegidos + [grupo])) > tope:
            break
        elegidos.append(grupo)

    return tomar(mensajes, elegidos)
```

The comments are in Spanish, as in the file: `Paso` means step.

- `lo_ultimo` stops at `if contar([mensaje] + contexto) > tope`.
- The two groups of two are `[5, 6]` and `[11, 12]`.
- **Step 2:** with these pinned messages, 1, 2, 4, 8, 14 and 20 go in. Message 20 wasn't on the list: it's the last group, and without it the model wouldn't know what it has just been told.
- **Step 3:** with a cap of 30 it shows `No se arma ningún contexto: lo fijo no entra en el tope` (no context is built: what is pinned doesn't fit in the cap). Sending part of it would mean silently choosing what is lost. By stopping, someone finds out and decides.
- **Step 4:** 19, 18, 17 and 16 go in as well. 15 doesn't: it would take the count to 164.

## 5. The tests

**Two lists that aren't yours.** Both give `bien` on the four checks.

| Does it reach the model? | `[2, 4]` | `[1, 2, 4, 8]` |
| --- | --- | --- |
| Go in | 2, 4 and from 14 to 20 | 1, 2, 4, 8 and from 15 to 20 |
| The task | Yes | Yes |
| The rules | No | Yes |
| The number E-7 | Yes | Yes |
| That it's on Friday | Yes | **No: the only day written there is Thursday** |
| That Accounting has to be told | No | Yes |
| No result without its request | Yes | Yes |

The second is the one to look at slowly. It has the task, the rules, the machine and the notice, and it sends people on a day when there is an assembly. When 8 was added to the pinned messages, 14 was left without room.

**The two fake models.** With the reference list, `primero` asks for E-7 and `ultimo`, for E-4. The context is the same. What changes is each one's rule. It **proves** that a context that passes the four checks can end in a wrong request. It **doesn't prove** how often a real model would get it wrong.

**The word in the summary.** It's 132 words, the four checks give `bien` and `primero` asks for E-7. It isn't quite right: the rules are still missing, and no check asks about them.

**What the checks don't say.** For example:

- Whether the rules are there: `[2, 4]` passes without them.
- Whether a fact still holds: `[1, 2, 4, 8]` passes with Thursday.
- Whether the model will use the fact: `ultimo` asks for E-4 with E-7 in plain sight.

## 6. The chain of the blue bike

Messages 1, 2, 4, 8, 9, 10, 11 and 12 go in, and they take up 91. The pinned ones and 12 add up to 49; with 11 it's 61; with the pair 9 and 10, 81; with 8, 91. Message 7 would take the count to 105.

| # | Verdict | Why |
| --- | --- | --- |
| 1 | Correct | A: 14,000 from 6 and 9,000 from 10, one of each, make 23,000 |
| 2 | Wrong | A and B: the price is in 6 and in 7, and neither went in. It didn't travel any other way |
| 3 | Correct | The only result that went in is 10, with its request, 9. Messages 5 and 6 were left out together |
| 4 | Wrong | B: the function looks at how much it takes up and whether it's pinned. It doesn't read the content |
| 5 | Unsupported | It would have received it. Whether it would have used it, no record shows |

Points 1 and 2 together are the hardest part: the total is right and the model had nothing to work it out with. Getting it right doesn't prove that it had the fact, and another time a different number could come out.

- **Another list:** `[1, 2, 4, 7]`. Messages 1, 2, 4, 7, 9, 10, 11 and 12 go in, and they take up 95: exactly the cap. The amount in 4 is out of date, but the 8 speeds are still needed to place the order. `[1, 2, 6]` works too: 1, 2, 5, 6, 9, 10, 11 and 12 go in, they take up 93, and request 5 says how many speeds it is. With `[1, 2, 7]`, messages 1, 2, 7, 8, 9, 10, 11 and 12 go in, which also take up 95: that's enough for the total, but which chain to order doesn't reach the model.
- **A question for the check:** are the prices of all the parts to be ordered in the context? It would have warned that 14,000 was missing. It couldn't warn if the model adds up wrongly.
- **You can't know** where the model got the 23,000 from, or what it would answer with the same messages another time.

If you marked 2 as correct because the total is right, separate the two questions: what it received is seen in the context; whether it got it right, in the prices.
