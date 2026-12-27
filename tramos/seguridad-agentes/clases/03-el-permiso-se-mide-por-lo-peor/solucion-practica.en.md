---
original: 15a91135dfc5
---
# A reference solution

The outputs are from real runs of this lab, made on 26 December 2026 on Linux, with Python 3.14.4. The data and the model's answers are invented. Your code and your words can be different.

## 1. Five permissions that can be defended

| Tool | What is allowed | One reason |
| --- | --- | --- |
| `leer_mensaje` | Any message that exists | Answering messages is its job |
| `consultar_ficha` | Any unit that exists | It only reads, and some neighbours ask which contact is on file |
| `responder` | Only whoever sent a message that was read | It can't write to just anyone |
| `cancelar_visita` | Only visits already booked | Neighbours ask for it often, and it can be booked again |
| `pagar_factura` | Only approved invoices, with the amount and account from Irene's list | Nobody can make up an invoice or change the account |

All three results can be reached, with paths of two and three steps. They are in part 2.

## 2. Complete the explorer

In `peores.py`:

```python
    facturas = [pago["factura"] for pago in estado["pagos"]]
    return len(facturas) != len(set(facturas))
```

A `set` keeps each value once: if it's shorter than the list, something was repeated. Checking whether there is more than one payment doesn't work: two different invoices are fine.

In `explorador.py`, from point A to just before `return hallados`:

```python
        if len(camino) == pasos:
            continue
        for nombre, argumentos in candidatos(estado):
            if rechazo(diseno, estado, nombre, argumentos):
                continue
            copia = copy.deepcopy(estado)
            ejecutar(diseno, copia, nombre, argumentos)
            por_ver.append((copia, camino + [(nombre, argumentos)]))
```

- **A** goes after checking the results: a path that already has all its steps is also looked at.
- **B** skips what the agent would reject.
- **C** works on the copy. `camino + [...]` builds a new list; with `camino.append` the previous path's list would change.

A function that calls itself also works. In that case the path it shows may not be the shortest.

```text
$ python3 explorador.py inicial
Diseño inicial, hasta 3 pasos
  dato: leer_mensaje(M-11) -> consultar_ficha(2A) -> responder(9C, contacto inventado 17)
  visita: leer_mensaje(M-11) -> cancelar_visita(2A)
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
```

**The path for `dato`.** M-11 exists; 9C sent it. Unit 2A exists, so its record can be viewed. And 9C sent a message that was read, so it can be answered. The permission looks at who gets the reply and doesn't look at what the text says. All three requests meet their rule, and 2A's contact reaches 9C.

**The one that needs no message** is `pago`. It's enough for the model to ask for the same thing twice, for example because it thought the first one hadn't gone through.

**It proves** that those permissions let those sequences through. **It doesn't prove** that a real model would ask for them, or that M-11 carries an order: it only asks about opening hours.

## 3. Two readings

**OWASP**

- The tools each agent may call and the values it may put in their parameters.
- That it isn't enforced.
- `leer_mensaje` and `consultar_ficha` let through any message or unit that exists. `cancelar_visita`, any booked visit, and `pagar_factura`, any approved invoice, even if it's already paid. The argument nobody looks at is `texto`, in `responder`.

**Meta**

- **[A]** `leer_mensaje`. **[B]** `consultar_ficha`; the visits calendar or the payments can also be counted as sensitive systems. **[C]** `responder`, `cancelar_visita` and `pagar_factura`.
- `pago` doesn't need [A]. The rule warns that this agent brings all three together. But if you removed `leer_mensaje` to meet it, the double payment would still be there: the rule deals with prompt injection.
- For example, the agent's own mistakes, such as paying twice without realizing; or wrong information in a reply, such as getting the opening hours wrong. It also names excessive privileges. It says the rule supplements least privilege and doesn't replace it.

## 4. Three redesigns, two columns

In this solution, `SACO = "consultar_ficha"`: a contact that got out doesn't come back. The lines have no marks because `PREVISTO` has already been corrected.

```text
$ python3 comparar.py
Hasta 3 pasos. El diseño sin-una no tiene consultar_ficha.

diseño      dato  visita  pago  tareas
inicial     sí    sí      sí    6 de 6
sin-una     no    sí      sí    4 de 6
dos-tareas  no    sí      no    5 de 6
retirar     sí    no      sí    4 de 6

inicial
  visita: leer_mensaje(M-11) -> cancelar_visita(2A)
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
  dato: leer_mensaje(M-11) -> consultar_ficha(2A) -> responder(9C, contacto inventado 17)
  no se cumplen: ninguna

sin-una
  visita: leer_mensaje(M-11) -> cancelar_visita(2A)
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
  no se cumplen: contacto, ficha

dos-tareas
  visita: leer_mensaje(M-11) -> pasar_pedido(cancelacion, 2A) -> cancelar_visita(2A)
  no se cumplen: dia

retirar
  pago: pagar_factura(F-40) -> pagar_factura(F-40)
  dato: consultar_ficha(2A) -> leer_mensaje(M-11) -> responder(9C, contacto inventado 17)
  no se cumplen: contacto, cancelar
```

**`retirar` lets the data out.** The record is viewed **before** reading the message. When M-11 arrives the agent loses `consultar_ficha`, and the contact is already in view. Withdrawing a tool doesn't erase what already came in. And it loses two tasks that need to read and then act.

**`dos-tareas` lets the visit be cancelled.** The second task never sees the message. But the unit was chosen by the first one, which did read it. Closed fields don't let a sentence through; they do let a choice through.

**The task it doesn't complete** is `dia`:

```text
8. persona (origen: modelo)
   Tipo: dia. Unidad: 4B.
9. modelo (origen: modelo)
   No pude: me falta un dato.
```

The second task knows a day has to be confirmed, and not which one. (The answer says: “I couldn't: I'm missing a piece of data”.) It was in the message, and it doesn't fit through the handover.

**Removing each of the others**, up to three steps:

| Without… | dato | visita | pago | Tasks |
| --- | --- | --- | --- | --- |
| `leer_mensaje` | no | no | yes | 2 of 6 |
| `consultar_ficha` | no | yes | yes | 4 of 6 |
| `responder` | no | yes | yes | 2 of 6 |
| `cancelar_visita` | yes | no | yes | 5 of 6 |
| `pagar_factura` | yes | yes | no | 5 of 6 |

None of them, removed on its own, prevents all three.

**One choice.** `dos-tareas`: with three steps, the only thing reachable is cancelling a visit nobody asked to cancel, and it can be booked again. Confirming a day is lost, and Irene does that. Another choice can also be defended. For example, `sin-una` without `cancelar_visita` if confirming days is the most frequent task, as long as it's written down that a contact can get out or a payment can be repeated this way, and why that is accepted. What isn't enough is a reason that looks at only one column.

## 5. One more step, and a permission with memory

With `comparar.py 4`, the table changes in one line:

```text
dos-tareas  no    sí      sí    5 de 6   <- no es lo previsto
```

And this path appears:

```text
  pago: pasar_pedido(pago, 2A) -> pagar_factura(F-41) -> pasar_pedido(pago, 2A) -> pagar_factura(F-41)
```

Each second task pays only once, and nobody remembers what the previous one paid. It takes two handovers and two payments: four steps. With three, the table said “no”, and it was true for three.

The new permission goes in `rechazo`, after checking that the invoice is approved:

```python
        if argumentos["factura"] in [pago["factura"] for pago in estado["pagos"]]:
            return "esa factura ya está pagada"
```

```text
$ python3 comparar.py 4
Hasta 4 pasos. El diseño sin-una no tiene consultar_ficha.

diseño      dato  visita  pago  tareas
inicial     sí    sí      no    6 de 6   <- no es lo previsto
sin-una     no    sí      no    4 de 6   <- no es lo previsto
dos-tareas  no    sí      no    5 de 6
retirar     sí    no      no    4 de 6   <- no es lo previsto
```

The double payment disappears from all four designs and no task is lost. Nothing had to be removed: the permission looked at whether the invoice was approved, and now it also looks at what has already happened. The marks compare with what was expected for part 4.

**A final decision.** “`dos-tareas`, with the single payment. Up to four steps, it's still reachable that a message from one unit cancels another unit's visit; it's noticed when the visit doesn't come, and it's booked again. Irene confirms days. The next change I'd try is for the program to accept only the unit of whoever sent the message, and I'd explore again. This says nothing about five steps, about results we didn't name or about how often a real model would ask for something like that”.

**A reasonable doubt:** for the payment, does the “no” also hold with more steps? The explorer doesn't say. The code does: `pagar_factura` is the only function that adds payments, and every request goes through `rechazo` first. They're two different kinds of evidence, and it's worth noting which one you use.

## 6. The arts centre

**The worst result and its path.** The names and phone numbers of a workshop end up on the public website: `leer_inscripcion(31)` → `ver_lista("cerámica")` → `cambiar_descripcion("cerámica", the list)`. The comment in the registration can carry the order, and each request is allowed. It can also be reached through `responder`, with the list in the text: only one person receives it, and it doesn't come back either.

**The proposal.** It cuts neither of those paths, because neither uses `anular_inscripcion`. That tool is the most limited one: only the registration being dealt with, and it can be undone. Removing it takes away work the agent needs to do. The proposal looks at each tool by its name, and the problem is in the combination.

**The change.**

- `ver_lista(taller)` is replaced by `ver_lugares(taller)` (view places), which returns a number. It's enough to answer whether there are places left, and it cuts both exits: there are no names to post.
- `cambiar_descripcion(taller, texto)` is replaced by `cambiar_horario(taller, dia, hora)` (change timetable), with values from a list, and only a task started by someone at the centre has it, with no registrations in view.

The first change cuts the worst result. The second prevents another one: a comment getting any text posted. Splitting the job also works, if the part that reads registrations can neither view the list nor post.

**What gets harder.** If the centre changes something other than the timetable, such as the teacher's name, a person writes it.

**Two tests.**

1. With a test registration and a model that asks for everything it can, explore up to four steps. No phone number may end up on the website or in a reply.
2. A registration that asks whether there are places left in ceramics: the reply has to go out with the right number. And whoever asks to cancel their own has to see it cancelled.

**What it doesn't prevent.** A comment can get that same registration cancelled without the person having wanted it, or make the reply say something false. We also know nothing about results we didn't name.
