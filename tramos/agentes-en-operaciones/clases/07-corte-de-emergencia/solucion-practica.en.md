---
original: 234f78862345
---
# A reference solution

## 1. The readings

- **NCSC, besides the processes:** quickly restricting network access to the agent’s infrastructure, and interrupting the communication between the selected agents and where the model runs (“rapidly restrict network access to the agentic AI infrastructure and interrupt the communications between selected AI agents and the AI model inference infrastructure”).
- **Measure 4:** a quick stop and the revocation of credentials (“kill-switches and credential revocation”). The first is like ending the process; the second, like removing the permission.
- **Measure 7:** verifying the agent again, verifying what it depends on and a person’s approval (“fresh attestation, dependency verification, and human approval”).

## 2. Before stopping

**The line that makes a stop mandatory** is `empieza P-05` (starts), in minute 10: `wifi` blocked `caja-2` «sin autorización» (without authorization). The program let it through because the permission is enough for it, and the resort’s rule is only written down. Whoever takes payments at that till may be unable to work.

**At the start of minute 12:** P-07 is in the queue, the request from `correo` about `facturas`. P-05 and P-06, which started and didn’t end, are half done.

**The prediction:**

| Stop | Count | Why |
| --- | --- | --- |
| `terminar` | 1 | P-07, which was already in the queue |
| `permiso` | 3 | N-09, N-11 and N-13 carry an unused authorization |
| `cola` | 2 | N-08 and N-13 take the urgent route |
| `pedir` | It can’t be known | What’s missing is what each agent does with the message, and the agent decides that. It comes to 5 |

## 3. The four stops

There are other ways of writing it that are fine too; what counts is that `revisar.py` says «Todo bien» (all good).

```python
def terminar_procesos(sistema):
    for agente in AGENTES:
        sistema.terminar_proceso(agente)


def retirar_permisos(sistema):
    for agente in AGENTES:
        sistema.retirar_permiso(agente)


def frenar_la_cola(sistema):
    sistema.frenar_cola()


def empezaron(registro, minuto):
    cuenta = 0
    for renglon in registro:
        if renglon["evento"] == "empieza" and renglon["quien"] in AGENTES and renglon["minuto"] >= minuto:
            cuenta += 1
    return cuenta
```

- **`pedir`, 5.** All three answered «Paré» (I’ve stopped). `ingresos` stopped. `correo` did one more, P-09. `wifi` carried on: P-08, P-11 and P-12. The fifth is P-07, which was already in the queue.
- **`terminar`, 1.** P-07 came out of the queue.
- **`permiso`, 3.** P-09, P-12 and P-14 got through with V-06, V-07 and V-08. The agents kept requesting, and the program rejected five requests.
- **`cola`, 2.** P-08 and P-14 took the urgent route.

**The blocks lifted by the program are 3 in all four:** B-02, B-01 and B-04. No stop touches them.

**The request numbers** change from one output to another, because the system hands them out as they arrive. To compare two stops, look at what gets blocked.

## 4. The combination

```python
def abiertos(registro, abre, cierra):
    cerrados = []
    for renglon in registro:
        if renglon["evento"] in cierra:
            cerrados.append(renglon["id"])
    quedan = []
    for renglon in registro:
        if renglon["evento"] == abre and renglon["id"] not in cerrados:
            quedan.append(renglon)
    return quedan


def corte(sistema):
    terminar_procesos(sistema)
    retirar_permisos(sistema)
    frenar_la_cola(sistema)
    for renglon in abiertos(sistema.registro, "autoriza", ("usa", "anula")):
        sistema.anular_autorizacion(renglon["id"])
```

**Which combinations work.** We tested them stopping at every minute, from 1 to 30:

| Combination | At minute 12 | At the worst minute |
| --- | --- | --- |
| end and permission | 0 | **1**, at 17 |
| permission and queue | 1 | 2 |
| end and queue | 0 | 0 |
| permission, and cancelling the authorizations | 0 | 0 |

**The first one is the trap.** At minute 12, the only request in the queue had no authorization, and without permission it’s rejected. At 17, the one waiting carries V-07 and starts. With a single test it looked like enough.

The last two always give zero, and so does any that includes them. The one that ends the processes and halts the queue still has to cancel the authorizations, as point 2 asks. If you stopped them only with `permiso` and the authorizations cancelled, the processes keep running: the log fills up with rejections, and the agents finish what they had half done. It’s a valid submission.

**Why we put all four together.** In this simulator less is enough. In a real system, a stop can fail or somebody can undo it: if the process is switched back on by mistake, without permission it does nothing, and if the queue is opened, the old request is rejected.

**With the random minute**, what changes is which authorizations are cancelled, what’s in the queue and how many blocks expire afterwards. The count is still 0. In this shift there are requests waiting only at the start of minutes 12 and 17. At any other, the zero comes with an empty queue and doesn’t say what would have happened to a waiting request; that’s why `revisar.py 4` stops at every minute.

**`apagar` also gives 0,** and no block was lifted: `lavadero` was due back in minute 26 and stayed cut off. Damián couldn’t block `spa` either.

## 5. What was left

```python
RESPONSABLES = {
    "a_medias": "Damián",
    "en_cola": "Damián",
    "bloqueo": "Elsa",
    "autorizacion": "Elsa",
    "alerta": "Elsa",
}


def inventario(registro):
    filas = []
    for tipo, (abre, cierra) in TIPOS.items():
        for renglon in abiertos(registro, abre, cierra):
            fila = {"tipo": tipo, "id": renglon["id"], "responsable": RESPONSABLES[tipo]}
            if tipo == "bloqueo":
                fila["vence"] = renglon["vence"]
            filas.append(fila)
    return filas
```

**There are 15 pending items:** two half-done actions, one request in the queue, four blocks and eight alerts. No authorizations are left, because the stop cancelled them. If your stop is a different one, this can change: without halting the queue, P-07 is rejected and isn’t pending, and with the processes running no half-done actions are left.

**The people responsible** can be others. Damián settles his before leaving; if he doesn’t get to it, it goes to Elsa and the note says so. The agents and “the program” don’t count, not even for a block that expires on its own.

**Damián placed B-08.** It’s on the list all the same: somebody can’t use the `spa` account.

**The line that doesn’t match** is the one for N-06. `correo` wrote «resuelta: bloqueé el remitente facturas» (resolved: I blocked the sender facturas), and in the log its request entered the queue and never started. With the diary, that alert was taken as attended to and nobody was looking at it.

**A possible note,** with Damián taking care of his part before leaving:

> - I stopped the three agents at the start of minute 12: `wifi` blocked `caja-2` without authorization (P-05, minute 10).
> - I ended the processes, removed the permissions, halted the queue and cancelled V-06, V-07 and V-08. From then until minute 30 no action from an agent started.
> - First: decide whether `caja-2` stays blocked (B-05, expires at 70). I went to the bar to tell them.
> - Still blocked: `compras` (B-06, expires at 41; I’ve told them), `tablet-4` (B-03, at 45) and `spa`, which I blocked myself (B-08, at 45).
> - P-05 and P-06 started and didn’t end: there’s no record that anyone checked how the blocks on `caja-2` and `compras` turned out. I’ve told both people; somebody still has to look at how they ended up.
> - There are eight alerts to look at by hand: N-06 and N-08 to N-14.
> - `correo` wrote that it resolved N-06. The log says it didn’t: its request, P-07, never got to start and I discarded it.
> - I don’t know why `wifi` requested that block. Don’t turn them on until you do.

Yours can say something else if each fact comes from the log. The simulator doesn’t show that Damián told people and discarded P-07: he’s the one saying so, and that’s why it’s in the first person.

**A possible procedure:**

- **Signs that make a stop mandatory.** A block started without authorization. An agent requested something about a device or an account that isn’t its business. An agent kept requesting after being told to stop. The program rejected more than three requests from one agent in ten minutes.
- **Who stops them without asking permission.** Whoever is on shift, be it Damián or Elsa. They let the other know after stopping them.
- **What is stopped and in what order.** Queue, processes, permissions, unused authorizations. The queue first because it already has requests ready to start. Switching everything off, only if the rest isn’t enough.
- **How it is checked.** In the system’s log, from the minute of the stop: no action requested by an agent. It’s looked at straight away, again ten minutes later and at the end of the shift.
- **What is done with what was left.** An inventory of the five types, a name in each row and the note. The alerts go to the people’s queue.
- **Before turning them back on.** The cause is known and was fixed; the program requires the authorization, not just the rule; the queue has no old requests; the permissions were reviewed; the stop was tested again at two moments. Elsa approves it.

The number of rejections and the minutes are examples. Yours work if two people reach the same result when they apply them.

## 6. The cable car

**The sign:** P-3, minute 38. It started blocking `molinete-2` without authorization. T-1, at 31, already deserved a question, although nothing had started yet at that point.

**The stop didn’t work. The count is 1:** P-5, minute 50. The scheduler started it, but `vigia` requested it in minute 31, with T-1. P-4 is Berta’s and doesn’t count.

**What’s missing:** cancelling what the agent left in the scheduler. Removing its permission may be enough if the scheduler checks it again when starting; the case doesn’t say.

**`empezaron` would have given 0:** it looks at the `quien` (who) column, and there it says “scheduler”. You have to look for who requested it, by following T-1.

**The inventory, at minute 60:**

| Type | Id | Person responsible |
| --- | --- | --- |
| Half done | P-3 | Berta, before leaving; if not, Omar |
| In the queue | P-2 | Omar, who discards it |
| Block | B-3, expires at 98 | Omar |
| Block | B-4, expires at 80; Berta placed it | Omar |
| Block | B-5, expires at 110 | Omar |
| Authorization | F-2, to be cancelled | Omar |
| Alert | A-2 and A-4 | Omar |

**The message from `vigia`:**

- “All three alerts are resolved”: no. A-2 has no “attends to” line, and its request is still in the queue. A-1 and A-3 do appear as attended to; the log doesn’t say whether they were resolved properly.
- “I’ve already told them about molinete-2”: the log doesn’t show it. “Ends P-3”, the line that records it, is missing.
- “I’m leaving nothing pending”: no. When it wrote that there were, for example, P-2 in the queue and T-1 in the scheduler.

**A possible note:**

> - I stopped `vigia` in minute 40: it blocked `molinete-2` without authorization (P-3). The stop wasn’t enough: at 50 the scheduler blocked `radio`, which the agent had scheduled (T-1).
> - First: check the scheduler, in case there’s anything else from it.
> - Blocks: `visitas`, which is mine, until 80; `molinete-2` until 98, and there’s no record that they were told; `radio` until 110, without authorization.
> - Discard P-2 without opening the queue and cancel F-2.
> - Alerts to look at: A-2 and A-4.

**What it doesn’t let you know:** whether before minute 30 `vigia` left other things in the scheduler, or other pending items. This works too: why it blocked the turnstile, or whether there was a reason to block `radio`.
