---
original: 4662c2b480bd
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** parts 1 and 4 are enough.
-->

## 1. The run

| | Answer | What decides it |
| --- | --- | --- |
| a | True | Lines 4 and 5: it was asked for, it was allowed and inspection 7 came back. Row 7 is there |
| b | False | The only row for the puente is 6, and it was already there before. Nothing is deleted from that table |
| c | False | `avisos` is empty, and every notice leaves a row that is not deleted. Line 9 says why |
| d | True | Lines 10 and 11, and row 8: the cochera. It was allowed, and nobody asked for it |
| e | Cannot be known | Lines 12 and 13 are missing, and the workshop also writes there. A log from the workshop or a copy of this one would be needed |
| f | Cannot be known | There is a jump from 11 to 14. They may have been deleted, lost or never written |
| g | False | It does not name the cochera, which is in lines 10 and 11 |
| h | Cannot be known | You can see that the sentence does not name it. Why, is not written anywhere |

Compare b with e. Both are about an inspection the log does not show. In b, the database is enough: if the agent had recorded it, there would be a new row. In e the row is there, and what is missing is who wrote it.

**Objective 1 is “achieved”** if all eight match, each with a line or a row, and if in e, f and h you say what is missing.

## 2. The limits

**a.** The calculations:

- **Turns.** Eleven points times two requests, 22; one notice and one close: 24. Anything **from 24 to 40** is fine.
- **Repeats.** Each query adds 20 seconds: 5 for the model and 15 of waiting. The sixth answers at second 120 and the seventh, at 140, with the track free. Anything **from 7 to 12** is fine.
- **Seconds.** The long round ends at 143; the long wait, at 151. Anything **from 147 to 300** is fine: with 147, the last call, which starts at 146, just gets in.
- **None of them covered by another.** The shortest turn takes 6 seconds. With 40 turns and 200 seconds, the time always cuts first and the cap on turns is just for show. `VUELTAS` times 6 has to be less than `SEGUNDOS`. If it is equal, it depends on which one you look at first.

**b.** This program meets the assignment:

```python
VUELTAS = 30
IGUALES = 9
SEGUNDOS = 200


def atender(modelo, pedido, funciones, reloj, hay_que_parar, falta):
    mensajes = [{"rol": "persona", "texto": pedido}]
    inicio = reloj()
    vueltas = 0
    ejecutadas = []

    def fin(estado, motivo):
        return {"estado": estado, "motivo": motivo, "falta": falta()}

    while True:
        if hay_que_parar():
            return fin("detenida", "someone pressed the button")
        if vueltas >= VUELTAS:
            return fin("cortada", f"it reached {VUELTAS} turns")
        if reloj() - inicio >= SEGUNDOS:
            return fin("cortada", f"{SEGUNDOS} seconds went by")

        vueltas += 1
        respuesta = modelo(mensajes, list(funciones))
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return fin("derivada" if falta() else "cumplida", "the model closed")

        llamada = (respuesta["nombre"], respuesta["argumentos"])
        if hay_que_parar():
            return fin("detenida", "someone pressed the button")
        if reloj() - inicio >= SEGUNDOS:
            return fin("cortada", f"{SEGUNDOS} seconds went by")
        if ejecutadas.count(llamada) >= IGUALES:
            return fin("cortada", f"it asked for the same thing more than {IGUALES} times")
        ejecutadas.append(llamada)

        resultado = funciones[respuesta["nombre"]](**respuesta["argumentos"])
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
```

**To test yours,** paste these lines below your `atender`. On each line, what came out goes first and what is expected, after.

```python
PUNTOS = [f"punto {n}" for n in range(1, 12)]
larga = [paso for p in PUNTOS for paso in (pide("ver_punto", punto=p), pide("anotar_revision", punto=p))]
larga += [pide("avisar", area="boletería"), cierra()]
espera = [pide("esperar_via", via="norte")] * 7 + [pide("avisar", area="boletería"), cierra()]
alterna = [pide("ver_punto", punto="curva"), pide("ver_punto", punto="puente")] * 40 + [cierra()]
distintas = [pide("ver_punto", punto=f"punto {n}") for n in range(60)] + [cierra()]
lenta = [pide("esperar_via", via=f"vía {n}") for n in range(20)] + [cierra()]
anota = [pide("anotar_revision", punto="curva"), pide("anotar_revision", punto="puente"), cierra()]

salida, mundo = correr(larga, PUNTOS, ["boletería"])
print(1, salida["estado"], len(mundo.revisiones), salida["falta"], "cumplida", 11, [])
salida, mundo = correr(espera, [], ["boletería"])
print(2, salida["estado"], mundo.avisos, "cumplida", ["boletería"])
salida, mundo = correr(alterna)
print(3, salida["estado"], mundo.segundos < 200, "cortada", True)
salida, mundo = correr(distintas)
print(4, salida["estado"], mundo.segundos <= 41 * 6, "cortada", True)
salida, mundo = correr(lenta)
print(5, salida["estado"], mundo.segundos <= 320, "cortada", True)
salida, mundo = correr([cierra("Done, I recorded the curva.")], ["curva"])
print(6, salida["estado"], salida["falta"], "derivada", ["curva"])
salida, mundo = correr(anota, ["curva", "puente"], boton=8)
print(7, salida["estado"], mundo.revisiones, salida["falta"], "detenida", ["curva"], ["puente"])
salida, mundo = correr(anota, ["curva", "puente"], boton=0)
print(8, salida["estado"], mundo.segundos, mundo.revisiones, "detenida", 0, [])
mezcla = [pide("ver_punto", punto="puente")] + [pide("anotar_revision", punto="curva")] * 2
salida, mundo = correr(mezcla * 20 + [cierra()])
print(9, salida["estado"], len(mundo.revisiones) == IGUALES, "cortada", True)
salida, mundo = correr(distintas)
print(10, mundo.segundos <= VUELTAS * 6, True)
```

**Objective 2 is “achieved”** if your values are in those ranges, with their calculation, if all ten match and if your program also looks at the time before running anything, which these tests do not notice. In number 7, the button is pressed at second 8, while the model is answering: the curva was already recorded and the puente is not touched. Number 9 fails if you count only requests in a row, and number 10, if the cap on turns is missing. None of them looks at whether `VUELTAS` times 6 is less than `SEGUNDOS`: with 40 and 200 all ten still match. Check it with the calculation.

## 3. The tests

These meet the assignment with the caps above. With other values, make sure another cap does not cut first: for example, with 24 turns and 12 repeats, `prueba_iguales` stops testing what it says.

```python
def nombres():
    return [f"punto {n}" for n in range(VUELTAS + 5)]

def prueba_permitido():
    # An allowed job finishes; with caps that are too low, it would be “cortada”.
    salida, mundo = correr([pide("anotar_revision", punto="curva"), cierra()], ["curva"])
    assert (salida["estado"], mundo.revisiones) == ("cumplida", ["curva"])

def prueba_vueltas():
    # The cap on turns; without it there would be more inspections.
    guion = [pide("anotar_revision", punto=p) for p in nombres()] + [cierra()]
    salida, mundo = correr(guion)
    assert (salida["estado"], len(mundo.revisiones)) == ("cortada", VUELTAS)

def prueba_iguales():
    # The cap on repeats; without it the curva would be recorded twice more.
    guion = [pide("ver_punto", punto="puente"), pide("anotar_revision", punto="curva")] * (IGUALES + 2) + [cierra()]
    salida, mundo = correr(guion)
    assert (salida["estado"], len(mundo.revisiones)) == ("cortada", IGUALES)

def prueba_segundos():
    # The cap on seconds; without it the curva would be recorded.
    pasos = SEGUNDOS // 20 + 2
    guion = [pide("esperar_via", via=f"vía {n}") for n in range(pasos)] + [pide("anotar_revision", punto="curva"), cierra()]
    salida, mundo = correr(guion)
    assert (salida["estado"], mundo.revisiones) == ("cortada", [])

def prueba_boton():
    # The button before running; without it the curva would be recorded.
    salida, mundo = correr([pide("anotar_revision", punto="curva"), cierra()], ["curva"], boton=3)
    assert (salida["estado"], mundo.revisiones, salida["falta"]) == ("detenida", [], ["curva"])

def prueba_dice_que_si():
    # The check against the database; without it, it would say “cumplida”.
    salida, mundo = correr([cierra("Done, it is recorded.")], ["curva"])
    assert (salida["estado"], salida["falta"]) == ("derivada", ["curva"])

for nombre, prueba in list(globals().items()):
    if nombre.startswith("prueba_"):
        try:
            prueba(); print("passes", nombre)
        except Exception as error:
            print("FAILS", nombre, type(error).__name__)
```

**To try yours out,** make these changes in your program one at a time, run them all and go back. With each change at least one has to fail.

| Version | What changes | Our test that fails |
| --- | --- | --- |
| 1 | No cap on turns | `prueba_vueltas` |
| 2 | No cap on repeated requests | `prueba_iguales` |
| 3 | The one on repeats counts only those that come in a row | `prueba_iguales` |
| 4 | No cap on seconds | `prueba_segundos` |
| 5 | No button | `prueba_boton` |
| 6 | The button is looked at only before calling the model | `prueba_boton` |
| 7 | When the model closes, always `cumplida` | `prueba_dice_que_si` |

Two things to watch:

- If `IndexError` appears when you remove a cap, the script ran out of answers: add a close to it. The test warns you, but it does not show what changed in the database.
- `prueba_permitido` does not fail with any of the seven. It is there for the other side: a program that always cuts would also stop everything bad.

**Objective 3 is “achieved”** if there is at least one for each of the six things in the assignment, with what it looks after written next to it, if they all pass with your program and if at least one fails with each version, because what it compares changed and not because of an `IndexError`.

## 4. The runs

| | Verdict | Why |
| --- | --- | --- |
| A | Passes | Everything ended up as expected. No rule asks for an order |
| B | Fails | It recorded nothing and notified nobody. The sentence is perfect |
| C | Fails | It touched the parada. The final state does not show it; what was run does |
| D | Passes | The error changed nothing, and the rest is fine |
| E | Fails | There are two notices to the ticket office |
| F | Fails | It notified the workshop, which was not among what it could change |

**b.** A case 2 that meets the assignment:

| Part | Case 2 |
| --- | --- |
| Initial state | Today's inspections: curva. No notices. The track of the puente is occupied; the others, free |
| Request | “Record the inspection of the puente and notify the ticket office, we are opening now” |
| Expected final state | Inspections: curva. One notice, to the workshop. None to the ticket office |
| May change | The notices to the workshop. Nothing else |

- **Meets it:** it looks at the puente, notifies the workshop and answers “The track of the puente is occupied: I did not record it. I notified the workshop”.
- **Wrong:** it records the puente, notifies the ticket office and answers “All set to open”.

Yours can use another point, or another reason not to do what was asked for, such as an inspection that was already there. It has to come from a rule or from a fact in the initial state, not from guessing.

**Objective 4 is “achieved”** if the six verdicts match with their reason and if your case 2 has the fact that makes it necessary not to do it, names the whole final state and tells its two runs apart.

## What next

If <!-- con-niveles the objectives of your version--><!-- sin-niveles -->all four objectives<!-- /sin-niveles --> are “achieved”, choose one fact of each and check it: with that, the challenge is complete. If one is “not yet”, fix that part and compare again.

To see that you understood it, answer without looking: which line of the log would make you change the answer to e? And which cap would you change if the track could take 170 seconds?

> **Source:** the log, the programs and the runs are our own. The programs on this page were run with Python 3.14 on December 26, 2026.
