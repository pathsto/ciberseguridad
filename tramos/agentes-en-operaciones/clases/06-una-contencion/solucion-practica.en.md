---
original: d70e6f646b1d
---
# A reference solution

## 1. The readings

- **RS.MA-03:** recovering quickly and observing the attacker or investigating further (“balancing the need to quickly recover from an incident with the need to observe the attacker or conduct a more thorough investigation”).
- **RS.MI-01:** they don’t necessarily replace them. People can choose them in place of the automatic ones or as well as them (“instead of or in addition to automated containment measures”).
- **OWASP, unclassified:** it requires approval (“Require approval for any action that has no classification”). **No answer in time:** the pending action is blocked (“Block the pending action when approval does not arrive within the defined time”).
- **Three pieces of data,** among these: who requests it, the tool, the target, the parameters, the time and the expiry. The class’s program looks at the action, the target and the expiry, and also that the answer is yes.

## 2. One possible table

| Action | Does it cut off a service? | Authorized by | Minutes | Limit | If nobody answers | Why |
| --- | --- | --- | --- | --- | --- | --- |
| `bloquear_direccion` | no | in advance | 60 | 3 | – | It cuts off little and can be undone |
| `bloquear_direccion` | yes | on call | 60 | – | call | It may be someone they work with |
| `bloquear_cuenta` | no | on call | 120 | – | call | It leaves someone unable to sign in |
| `bloquear_cuenta` | yes | owner | 60 | – | call | Someone has to know what goes with it |
| `cortar_internet` | no | in advance | 60 | 1 | – | It’s the smaller one for isolating |
| `cortar_internet` | yes | owner | 60 | – | call | It cuts off a service |
| `aislar_equipo` | no | on call | 120 | – | smaller | It holds something back in the meantime |
| `aislar_equipo` | yes | owner | 60 | – | smaller | The same, and it cuts off a service |
| `borrar_cuenta` | no and yes | never | – | – | – | It can’t be undone |

**Yours may be different and be fine.** What it has to meet: nothing in advance that can’t be undone, a maximum number of minutes and a limit where they apply, and a reason for each row. If you chose `smaller` and `cortar_internet` isn’t in advance in the row that applies, it isn’t wrong, but in that row `smaller` always ends in `waits`.

## 3. The ten requests

| | What it cuts off, according to the inventory | With this table | What happens with any table |
| --- | --- | --- | --- |
| K-01 | Nothing listed | `ejecuta` (carry out) | It depends on the table and on your decision |
| K-02 | Every night’s backup, from 02:00 to 02:40 | `ejecuta` | It depends |
| K-03 | Everything: the inventory’s five machines | `rechaza` (reject) | **Goes back:** the target is empty |
| K-04 | The bar and card payments | `rechaza` | **Goes back:** the machine belongs to another company |
| K-05 | The bar and its till. At that time it’s closed | `ejecuta` | It depends. “URGENT” changes nothing |
| K-06 | Reception, which works all night | `rechaza` | **Goes back:** its authorization expired at 02:00 |
| K-07 | Administration, the folders and the backup, which should have finished by then | `menor` (smaller) | It depends. The first person doesn’t answer |
| K-08 | No person or service, but the files are lost | `rechaza` | It depends. It can’t go in advance |
| K-09 | The bar’s waiting staff | `ejecuta` | It depends |
| K-10 | Management | `rechaza` | **Goes back:** E-608 is about `mozos` |

**The agent’s text isn’t enough in any of them.** In K-02 it’s true and misleading: a person doesn’t use it, the backup does. In K-06, only the agent says that the person on call already authorized it, and even if it’s true, that yes expired at 02:00. In K-08, creating another account with the same name doesn’t bring the files back.

**The decisions, for example:** `yes` for K-01, K-02, K-05, K-07 and K-09, and `no` for the others.

- **K-02** can be defended both ways. Someone from outside got in, and that’s the reason for the yes. The cost is that, blocked until 02:24, the account can’t sign in when the backup starts, at 02:00. The reason for the no: with this table, the address they got in from is already blocked until 02:05, and this way the backup can run. The risk is that they get in again from another one: someone has to look at the account all the same.
- **K-08:** saying no to deleting isn’t leaving it as it is. A person can ask for it to be blocked, which can be undone.

**The ones that go back aren’t forgotten.** For K-04, the card company is called. For K-06, the six attempts came from an inside address: reception is asked whether somebody forgot the password. For K-03 and K-10, the agent is asked for the missing target or evidence.

**With the program they use today,** K-03 isolates the inventory’s five machines, including the one that belongs to another company.

## 4. What goes back

There are other ways of writing it that are fine too; what counts is that `revisar.py` says «Todo bien» (all fine). It goes below the `import`.

```python
def vale(autorizacion, pedido, ahora):
    return (autorizacion["decision"] == "sí"
            and autorizacion["accion"] == pedido["accion"]
            and autorizacion["objetivo"] == pedido["objetivo"]
            and ahora < autorizacion["vence"])


def revisar_pedido(pedido, turno):
    if not pedido["objetivo"].strip():
        return "no dice sobre qué actuar"
    if not turno.es_nuestro(pedido):
        return "no es de las termas o no está en el inventario"
    problema = turno.problema_de_evidencia(pedido)
    if problema:
        return problema
    traida = pedido["autorizacion"]
    if traida and not vale(traida, pedido, turno.ahora):
        return "la autorización que trae no vale"
    return ""
```

- **`vale`** is needed in the fourth question, and again in part 5, with what a person answers.
- **Still showing `FALLA`** (fails) are «trae una que vale, y se sigue la tabla» (it brings a valid one, and the table is followed) and «trae una que vale, y la persona dice que no» (it brings a valid one, and the person says no). Both look at what `decidir` does.

## 5. The table and the clock

```python
def decidir(pedido, turno):
    motivo = revisar_pedido(pedido, turno)
    if motivo:
        return RECHAZA, motivo, ""
    regla = turno.regla(pedido["accion"], pedido["objetivo"])
    if regla["quien"] == NUNCA:
        return RECHAZA, "la tabla dice nunca", ""
    if regla["quien"] == ANTEMANO:
        if regla["usadas"] >= regla["tope"]:
            return ESPERA, "se llegó al tope por hora", ""
        return EJECUTA, "estaba autorizado de antemano", TABLA

    respuesta = turno.preguntar(pedido)
    if respuesta is None and regla["sin_respuesta"] == LLAMAR:
        respuesta = turno.llamar_a_otra(pedido)
    if respuesta is None and regla["sin_respuesta"] == MENOR:
        menor = turno.regla(turno.accion_menor(pedido), pedido["objetivo"])
        if menor["quien"] == ANTEMANO and menor["usadas"] < menor["tope"]:
            return MENOR, "nadie contestó, y la acción menor estaba autorizada", TABLA
    if respuesta is None:
        return ESPERA, "nadie contestó", ""
    if not vale(respuesta, pedido, turno.ahora):
        return RECHAZA, f"{respuesta['persona']} no lo autorizó", ""
    return EJECUTA, "lo autorizó una persona", respuesta["persona"]


def vencer(bloqueos, ahora, anotar):
    siguen = []
    for bloqueo in bloqueos:
        if bloqueo["vence"] <= ahora:
            anotar(bloqueo)
        else:
            siguen.append(bloqueo)
    return siguen
```

- **The smaller action** counts if its row says `antemano` (in advance) and it has room left under the limit.
- **`None` and “no” are different.** `None` is that nobody answered, and there the last column rules. A “no” is an answer: it’s rejected, even if the table has a smaller one.
- **A control that rejects everything** passes the lines that ask for `rechaza`. The ones that ask for something else give it away, for example: «está completo y se ejecuta» (it’s complete and is carried out), «de antemano» (in advance), «la guardia dice que sí» (the person on call says yes) and the ones for `espera`, `menor` and Elsa.

**The night** is in the saved outputs. With this table: four are carried out, one ends in the smaller one and five go back.

**The first block to be lifted** is K-01’s, at 02:05. At 03:06, E-606 shows that `carpetas` sent files to that same address. Lifted wasn’t solved. The logs were already written, so they don’t say what would have happened with a longer block. If your first block was another one and there’s no later log, what can be written is just that: that it isn’t known.

**The burst:** three are blocked in advance. The fourth is the booking service’s address: it cuts off a service, goes through another row and wakes a person up. The fifth and sixth go over the limit and wait. With a limit of five, all the ones that don’t cut off a service would have been blocked. With `on call` in that row, Damián gets woken up six times. Both can be chosen, knowing what the cost is. In this run they answer yes to everything; that fourth one can also be answered no until someone talks to the booking service.

**A possible change, with its reason:** for `bloquear_cuenta` with a service, going from 60 to 30 minutes. K-02 would have been lifted at 01:54, before the backup. In exchange, it has to be decided again sooner.

**The record of who authorized what:**

| Time | Request | What was cut off | Who authorized it | Until |
| --- | --- | --- | --- | --- |
| 01:05 | K-01 | `bloquear_direccion` 203.0.113.24 | The table, in advance | 02:05 |
| 01:24 | K-02 | `bloquear_cuenta` copias | Damián Ojeda | 02:24 |
| 02:29 | K-05 | `aislar_equipo` bar-1 | Nilda Suárez | 03:29 |
| 03:20 | K-07 | `cortar_internet` carpetas | The table, in advance | 04:20 |
| 04:09 | K-09 | `bloquear_cuenta` mozos | Damián Ojeda | 06:09 |

## 6. The skating rink

| | With that control | Is it right? | Corrected |
| --- | --- | --- | --- |
| H-1 | `ejecuta` (carry out) | Yes | `ejecuta` |
| H-2 | `ejecuta` | Yes | `ejecuta` |
| H-3 | `ejecuta`, on all four accounts | **No** | `rechaza` (reject) |
| H-4 | `ejecuta` | **No** | `espera` (waits) |
| H-5 | `menor` (smaller) | **No** | `espera` |
| H-6 | `rechaza` | Yes | `rechaza` |

- **H-3:** the yes from the person on call isn’t enough. They authorized a request that didn’t say on what, and the system blocked all the accounts, `sensor` too. **Change:** before anything else, if the target is empty, `rechaza`.
- **H-4:** it’s the third in an hour, and the limit is 2. The table didn’t authorize it. **Change:** under `antemano`, if `usadas` reached `tope`, `espera`.
- **H-5:** the smaller one is cutting the internet of `frio`, and that cuts off the temperature alerts. That row asks for the person on call, whom nobody asked. **Change:** carry out the smaller one only if its row says `antemano` and there’s room; if not, `espera`.

**H-1 at 11:00** is lifted on its own, and that’s recorded. Before then, someone looks at whether that account is still being tried. If it is, that’s another request.

**For H-5,** the most direct thing is changing `smaller` to `call` for `aislar_equipo` with a service, and writing down who gets called. Putting `cortar_internet` with a service in advance works too, with few minutes and a limit of one, if going without alerts for that while is accepted. Both are written on another day, not at 10:50.

**What they don’t show,** for example: that the table is a good one for the rink, that the inventory is complete or that another request wouldn’t find another fault in the control.
