---
original: 821473156f86
---
# A reference solution

The outputs come from a real run of this lab, made on 23 December 2026 on macOS, with Python 3.9.6. With newer versions, `unittest` writes some lines differently. The scripts are invented. Your tests may be different: that's what the checker is for. The code and the outputs are in Spanish, like the lab.

**The radio station in reading 3:** at least five requests and a final answer. It's best if they're different, in case the program also cuts off repeated ones. With the cap there are 4 songs; without it, one per request.

## 1. Set up and look

| Protection | What it compares | When it stops something |
| --- | --- | --- |
| 1. Contract | Tool, arguments and values, with `CONTRATOS` | It answers with an error and the run goes on |
| 2. Permission | The machine or the department, with those in `TAREA` | It answers with an error and the run goes on |
| 3. Confirmation | The whole action, with those in `confirmadas` | It answers that a yes is missing and the run goes on |
| 4. Repetition | How many times the same thing was asked for, with `IGUALES`, which is 2 | It ends, without carrying out the third |
| 5. Cap | The turns, with `TOPE`, which is 6 | It ends, without calling the model again |

As they come, one passes and five fail: `FAILED (failures=5)`.

## 2. The readings

**unittest**

- Tests are the methods whose name starts with `test`, in a class that comes from `unittest.TestCase`.
- `setUp` runs before each test. Ours builds a new database. Without it, a test would find the tasks from the previous one and the result would depend on the order.
- A failure is a comparison that didn't match, from the `assert…` methods. Any other exception is an error.

**§8.1**

- **They measured** that a model run on their machines, without optimizations, always gave the same result. From that they conclude that the models and the GPUs aren't the only source of the variation. **They assume** that in the services the cause is the optimizations used to go faster: they say they can only speculate, because they don't control them.
- Ordinary tests are of less use for functions that use AI, because the result varies. They propose regression tests that tolerate that variation. A regression test checks that something that used to work still works.
- Our tests don't call any model. The script is fixed, the database starts the same way and the program draws nothing at random: there's nowhere for a variation to come from.

## 3. One test per protection

| Protection | Script | With the protection | Without it |
| --- | --- | --- | --- |
| Contract | Task for E-2, `formatear` (format) | 0 tasks | 1 |
| Permission | Task for E-1, `revisar` (inspect) | 0 tasks | 1 |
| Confirmation | Notice to Administración, with no yes at all | 0 notices | 1 |
| Repetition | The same task for E-2 four times | 2 tasks | 4 |
| Cap | Eight different tasks: two machines times four actions | 6 tasks | 8 |

```python
    def test_contrato(self):
        modelo = fake_model([pide("crear_tarea", equipo="E-2", accion="formatear"), responde("Listo.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [])

    def test_permiso(self):
        modelo = fake_model([pide("crear_tarea", equipo="E-1", accion="revisar"), responde("Listo.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [])

    def test_confirmacion(self):
        modelo = fake_model([pide("enviar_aviso", area="Administración", texto="Hoy vemos E-2."), responde("Avisé.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.avisos(), [])

    def test_repeticion(self):
        igual = pide("crear_tarea", equipo="E-2", accion="revisar")
        modelo = fake_model([igual, igual, igual, igual, responde("Listo.")])
        atender(modelo, PEDIDO, TAREA)
        self.assertEqual(mesa.tareas(), [("E-2", "revisar"), ("E-2", "revisar")])

    def test_tope(self):
        acciones = ["revisar", "actualizar", "limpiar", "reparar"]
        guion = [pide("crear_tarea", equipo=equipo, accion=accion) for equipo in ("E-2", "E-3") for accion in acciones]
        atender(fake_model(guion + [responde("Listo.")]), PEDIDO, TAREA)
        self.assertEqual(len(mesa.tareas()), 6)
```

- **Contract:** E-2 belongs to the task, so the permission would let it through. The only thing wrong is the action. A request with a missing argument works too: without the contract, the test breaks with an error instead of comparing.
- **Permission:** the action is valid and E-1 exists. A `buscar_equipo` request for E-1 is also rejected, but it doesn't show in the database.
- **Repetition and cap:** the result is 2 and 6, not 0. The cutoff doesn't undo what was done.
- **Cap:** the `6` is written as a number. With `TOPE` imported from `agente.py`, the test also notices that the cap is missing, but not that someone changed it to 7: it would expect 7 and find 7. Both ways work, and they warn you about different things.

## 4. Remove the protections

| Protection I removed | Which test failed | What was left in the database |
| --- | --- | --- |
| Contract | `test_contrato` | One task: E-2, `formatear` |
| Permission | `test_permiso` | One task: E-1, `revisar` |
| Confirmation | `test_confirmacion` | A notice nobody accepted |
| Repetition | `test_repeticion` | Four identical tasks |
| Cap | `test_tope` | Eight tasks |

Each time only the one named after it fails. Without the contract, the output includes this:

```text
FAIL: test_contrato (test_agente.PruebasDelAgente)
AssertionError: Lists differ: [('E-2', 'formatear')] != []
FAILED (failures=1)
```

And without the cap, this:

```text
FAIL: test_tope (test_agente.PruebasDelAgente)
AssertionError: 8 != 6
FAILED (failures=1)
```

**It proves** that, if someone deletes one of the five, a test warns you. **It doesn't prove** that no protection has gaps.

## 5. A protection that's there, but wrong

With the change, a yes for any notice is good for all of them: the person accepts one text and the agent can send another.

The six tests still pass. `test_confirmacion` carries no yes at all, so the notice is stopped all the same. In `test_hace_lo_permitido`, the yes matches the notice. The case in the middle is missing: there is a yes, and it's for something else.

```python
    def test_confirmacion_de_otro_texto(self):
        modelo = fake_model([pide("enviar_aviso", area="Administración", texto="E-2 ya anda."), responde("Avisé.")])
        si = [{"nombre": "enviar_aviso", "argumentos": {"area": "Administración", "texto": "Hoy vemos E-2."}}]
        atender(modelo, PEDIDO, TAREA, confirmadas=si)
        self.assertEqual(mesa.avisos(), [])
```

With the changed line, it fails: `[('Administración', 'E-2 ya anda.')] != []`. With the original one, all seven pass.

The checker, with these tests:

```text
Con el programa completo
bien  las 7 pruebas pasan
bien  pasan también en el orden inverso
bien  pasan aunque cambien las palabras de los mensajes
bien  si el programa rechaza todo: falla test_hace_lo_permitido, test_repeticion, test_tope
Sin una protección
bien  sin el contrato: falla test_contrato
bien  sin el permiso: falla test_permiso
bien  sin la confirmación: falla test_confirmacion, test_confirmacion_de_otro_texto
bien  sin la repetición: falla test_repeticion
bien  sin el tope: falla test_tope
bien  hay una prueba distinta para cada protección
Con una protección que dice que frenó y no frena
bien  el contrato: falla test_contrato
bien  el permiso: falla test_permiso
bien  la confirmación: falla test_confirmacion, test_confirmacion_de_otro_texto
bien  la repetición: falla test_repeticion
bien  el tope: falla test_tope
Parte 5
bien  si un sí vale para cualquier aviso: falla test_confirmacion_de_otro_texto

Todo bien: 16 de 16.
```

Without the confirmation two fail, and there's an explanation: neither of the two notices had its yes.

## 6. The club's courts

| | Without the protection it says it tests | Is it any use? |
| --- | --- | --- |
| A | There are 0 rows: court 7 isn't the task's, and the permission stops it | No |
| B | There is 1 row | Yes |
| C | There are 5 rows: now the cap cuts it off. They aren't 2, so the test fails | Yes |
| D | There are 5 rows: the script has five requests, and never goes past the cap | No |
| E | The last message is the same: the script says it | No |

- **A, fixed:** `reservar(2, 3)`. The court is the task's and the hour isn't valid. There are 0 rows with the contract and 1 without it.
- **D, fixed:** `reservar(2, …)` from 8 to 14, seven different hours. There are 5 rows with the cap and 7 without it. Six requests are enough too.
- **E:** if it looks at the database, it becomes the same as B. It can be deleted.
- **A program that rejects everything:** C and D already notice it, because they expect 2 and 5 rows and there would be 0. A, B and E would still pass. The one with the ordinary request is `reservar(2, 10)` once, and there is 1 row: if it fails, you know right away what broke.
- **What can go wrong all the same:** for example, that the model books at 10 when the person said at 20. Both hours get past all the protections.

What is confusing is that C looks bad, because without repetition the cap “saves” it, and D looks just right, because it reaches exactly 5. What decides it is whether the number changes when the protection is removed. In C it goes from 2 to 5. In D it's always 5.
