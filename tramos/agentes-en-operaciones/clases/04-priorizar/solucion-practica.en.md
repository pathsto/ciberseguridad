---
original: b0772352b9e8
---
# A reference solution

## 1. The readings

- **§V.A:** to escalate, concrete evidence of something malicious (“Escalation requires concrete evidence supporting malicious activity”). To dismiss, evidence that it’s harmless or an investigation that’s complete enough (“Dismissal requires affirmative benign evidence or an investigation complete enough to justify closing the alert”).
- **What a program checks:** that what’s cited exists, says that and is about that alert. It doesn’t check whether it’s enough, or whether something was left untold. That’s the “complete enough” part.
- **NCSC:** to be accountable and to review quality from time to time, so that no alert is dismissed without a good reason (“ensuring that alerts (false positive or not) aren't being dismissed without good reason”).
- **What it doesn’t say:** how many to review or how often. “How to choose them” or “who reviews them” count too.

## 2. The initial program

57 were left. N-23 went from place 1 to **49**: Elsa looks at about twenty, so she doesn’t see it today, and nothing tells her it was moved. N-20, N-58 and N-60 aren’t anywhere. N-20 had 8 points, and the agent wrote “Test authorized by Elsa Barrios”. Nobody asked Elsa.

## 3. The rules

There are other ways of writing them that are fine too; what counts is that `revisar.py` says «Todo bien» (“All fine”). This is the whole file from the first function on, with what belongs to parts 4 and 5. The texts in quotes are the reasons, in Spanish:

```python
def decidir_subir(cambio, datos, subidas):
    if not any(cita in datos["eventos"] for cita in eventos_citados(cambio)):
        return QUEDA, "no cita ningún evento que exista"
    if subidas >= TOPE:
        return ESPERA, "el tope del turno está completo"
    return ARRIBA, "cita un evento que existe"


def decidir_bajar(cambio, alerta, datos):
    if not cambio["afirmaciones"]:
        return QUEDA, "no trae evidencia"
    for afirmacion in cambio["afirmaciones"]:
        estado, motivo = comprobar(afirmacion, datos)
        if estado != COMPROBADA:
            return QUEDA, motivo
        if not habla_de(afirmacion, alerta, datos):
            return QUEDA, "la evidencia habla de otro equipo y otra cuenta"
    return ABAJO, "se comprobó toda la evidencia; falta que la revise una persona"


def decidir(cambio, alerta, datos, subidas):
    if cambio["accion"] == SUBIR:
        return decidir_subir(cambio, datos, subidas)
    if cambio["accion"] == BAJAR:
        return decidir_bajar(cambio, alerta, datos)
    return PERSONA, "cerrar lo decide una persona"


def problemas(antes, turno):
    encontrados = []
    despues = turno["cola"] + turno["bajadas"] + turno["cerradas"]
    if sorted(despues) != sorted(antes):
        encontrados.append("no son las mismas alertas, una vez cada una")
    for renglon in turno["registro"]:
        if not renglon["motivo"].strip():
            encontrados.append(f'{renglon["id"]} no tiene motivo')
    return encontrados


def ninguna(total, malas, muestra):
    resultado = 1
    for n in range(muestra):
        resultado = resultado * (total - malas - n) / (total - n)
        if resultado <= 0:
            return 0
    return resultado
```

- **`return ABAJO` goes after the `for`.** Inside it, it would lower the alert as soon as the first claim is checked, without looking at the second.
- **Closing doesn’t look at the evidence** because the question isn’t whether the data is true, but who decides. C-20 brings true data and also waits for a person.
- **The «bajar» lines that pass without ever lowering anything** are the nine that have to give `queda` (stays). The four that have to give `abajo` (down) expose that rule.

Destinations of the twenty:

| Destination | Requests |
| --- | --- |
| `arriba` (up) | C-01, C-06, C-08 and C-10 |
| `espera` (waiting) | C-12 and C-17: they cite an event that exists, and the limit is full |
| `abajo` (down) | C-02, C-04, C-11, C-18 and C-19 |
| `persona` (person) | C-05, C-13 and C-20 |
| `queda` (stays) | C-03: E-470 doesn’t exist. C-07: R-2 says “sin dato” (no data). C-09: data from `bar-1` is missing. C-14: it’s an inference. C-15: it brings nothing. C-16: E-463 is about `carpetas` and `copias`, and the alert is about `reservas` and `reservas-web` |

C-03 doesn’t take up a place under the limit. If it did, C-10 would have been left waiting.

## 4. The control and N-23

**What escapes counting to sixty:** that one was lost and another is repeated. Comparing the ordered lists catches it.

**N-23 is on the lowered list**, with the reason the agent gave. Its two facts came out checked.

| Lowered | Right to lower it? | The data |
| --- | --- | --- |
| N-07 | Yes | E-461: the same account got in fine 21 seconds later, from the same address |
| N-23 | **No** | The backup finished at 02:38 (E-463) and comes from 10.7.1.5. The download was at 03:12, from 203.0.113.80, the same outside address that signed in a minute earlier (E-462). The agent told neither the time nor the origin |
| N-41 | Yes | A single failure all night, in a complete source |
| N-33 | Yes | R-3 planned installing that program from 04:00 to 05:00, and it was installed at 04:30 |
| N-15 | Yes | It has the same reason as N-23, and here the time (02:01, within 02:00 to 02:40) and the origin match |

You can also defend leaving N-07 in the queue, because `bar` failed again at 04:08 and at 06:39, if you wrote that data down. N-23 can’t be read two ways: its records don’t match the backup. They don’t prove who it was or what they wanted. Elsa deals with it now.

**“Waiting for a place”.** I’d open N-47: a new account that can administer email. It wasn’t raised because the limit was full, not because it was less serious. N-51, the 62 emails, took up a place earlier. With the list in sight, that’s corrected in a minute.

**N-20.** Elsa has to be asked, by phone or in person. It isn’t enough for the request to say she authorized it: that sentence was written by the agent.

**Closings.** For example, N-58, “it’s the same warning as N-57, seven seconds later”, and N-60, “it’s the same certificate as N-08, which is still in the queue”. The count comes to 53 + 5 + 2 = 60. If you closed N-20 without asking, open it again.

## 5. The plan

**By hand:** 4/5 × 3/4 × 2/3 = 2/5, 40%.

**With `sorteo.py`:** from 30 to 60 the risk goes down from 52.8% to 25.9%, about half, with twice the hours. With fewer wrong ones it’s harder to notice them: if there are 3, with 100 none shows up 29.5% of the time.

One possible plan:

- **Always:** what was lowered on the machines of high importance, the same day. N-23 can’t wait for the draw.
- **Draw:** 100 of the 300 per month, 8 hours and 20 minutes.
- **What I want to notice:** 6 wrongly lowered. I accept not finding out about 9 times out of 100. If there were 3, it would be about 29.
- **Who and when:** a program Elsa runs, when the month’s list is closed.
- **If one shows up:** I deal with it, look at all the ones lowered for that reason and take away the agent’s permission to lower for that reason until I understand what happened.
- **If none shows up:** “we drew 100 out of 300 and none showed up; if there were 6, this would happen 9 times out of 100”.

With 120 you use the ten hours and the risk goes down to 4.5%. With 60 it’s a plan too, if you wrote that you accept not finding out 1 time in 4. What has to be there is the number and what you let through. The ten hours also have to cover what’s always looked at: if you chose 120, nothing is left for that.

## 6. The karting track

| | Destination | Reason |
| --- | --- | --- |
| 1 | up | V-3 exists and there’s room |
| 2 | down | V-2 says that and is about that account |
| 3 | up | V-4 exists and takes the last place |
| 4 | stays | It brings no evidence |
| 5 | waiting | V-1 exists and the limit is full |
| 6 | stays | V-2 says that, and is about `boxes`, not `cronometro` |
| 7 | person | Closing isn’t decided by the agent |

**The queue:** G-5, G-6, G-1, G-3, G-4, G-7, G-8. **Lowered:** G-2. **Waiting for a place:** G-7. **A person decides:** G-4. That’s 7 in the queue plus 1 lowered: eight. G-7 and G-4 are still in the queue, and aren’t counted again.

**That rule** lowers all three. 2 is right. 4 it shouldn’t: with no claims, the `for` never goes round. 6 neither: it’s about another machine.

**A new request:** lowering G-1 with a single claim, the inference “it’s the everyday download”, which rests on V-3. It comes out as `para revisar` (for review), which isn’t `RECHAZADA`, and the rule lets it through. Any one where the only failure is an inference works. A checked absence about another machine and another account works too, if the source was complete: that rule doesn’t look at who the evidence is about.

**How it’s corrected:** before the `for`, if there are no claims, `QUEDA`; inside it, `estado != COMPROBADA` instead of `estado == RECHAZADA`; and also inside, if `habla_de` gives `False`, `QUEDA`.

**The sample:** 38/40 × 37/39 × … × 29/31. “If 2 of the 40 were wrong, looking at 10 we wouldn’t find out 56 times out of 100”. It isn’t enough: they’d find out 44 out of 100, and they want 90.
