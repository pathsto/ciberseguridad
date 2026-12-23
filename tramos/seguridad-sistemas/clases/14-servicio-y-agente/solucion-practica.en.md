---
original: 43b9502b77e9
---
# A reference solution

The lab’s clock is fixed: your answers have to match these, line by line. The only valid difference is the 10:15 one in `retirado` mode: it can say “vencido” or “retirado”, depending on the order of your steps.

## 1. The four permissions

- For the draft, the agent uses `prestado`: `sub` is `irupe` and `act` names `agente-riego`.
- The ones with no `act` are `irupe`, because she acts on her own behalf, and `turnos`, which is a service and also acts on its own behalf.
- `valvulas` names the same two, but its `aud` is `valvulas` (the irrigation valves). It doesn’t work for reading a schedule: this gate expects `planillas`.
- Irupé can also write and delete schedules, read drafts and read the payments.

**What this doesn’t prove:** that the permissions are authentic. `emisor.py` shows what they say; the gate is what checks it.

## 2. The readings

**RFC 8693.**

- Whoever receives the token is dealing with B: within that permission, A can’t be told apart from B.
- With delegation, A takes the action, representing B. A keeps its own identity.
- Because only what identifies the actor goes inside `act`. The expiry, the audience and the rest belong to the whole token.
- The current one is the outermost. The inner ones tell where the task has been. They’re informational: they’re **not** used to decide whether a request is carried out.

**NIST.**

- 01: an agent impersonating a person or a service account.
- 02: they shrink. Whoever receives them can never claim more than whoever delegated them.
- 03: none.
- 04: being granted just in time, for a limited time and for one audience. If something looks odd, it must be possible to step in, contain or revoke the authorisation.

It’s a starting point: “As a starting point, we have proposed an initial set of ten design tenets”. It isn’t a standard.

## 3 and 5. The ten actions

| Time | With the borrowed permission | With Irupé’s account |
| --- | --- | --- |
| 10:01 | Carried out | Carried out |
| 10:02 | No: `scope`. `pagos:leer` is missing | Carried out |
| 10:03 | Carried out | Carried out |
| 10:05 | No: `scope`. `planillas:escribir` is missing | Carried out |
| 10:06 | No: `scope`. `planillas:borrar` is missing | Carried out |
| 10:07 | No: `scope`. It reaches `pagos/jornales.csv` | Carried out |
| 10:09 | Carried out | Carried out |
| 10:11 | Carried out | Carried out |
| 10:13 | Carried out | Carried out |
| 10:15 | No: `exp`. At the exact time it’s no longer valid | Carried out |

The ones at 10:02, 10:05, 10:06 and 10:07 weren’t needed for the draft. With Irupé’s account all four were carried out: it read the day wages twice, published a schedule without her looking at it and deleted another.

## 4. The gate

One solution, with the six steps:

```python
def decidir(campos, accion, archivo, llama, ahora, retirados):
    if ahora >= campos["exp"]:
        return "vencido"
    if campos.get("act"):
        actor = campos["act"]["sub"]
    else:
        actor = campos["sub"]
    if llama != actor:
        return "actor"
    if permiso_que_pide(accion, archivo) not in campos.get("scope", "").split():
        return "permiso"
    if campos["jti"] in retirados:
        return "retirado"
    return "acepta"


def anotar(campos, llama):
    return campos["sub"], llama
```

Of the 14 marks at the start, 12 are left with step 2, 11 with step 3, 6 with step 4, one with step 5 and none with step 6. Another order is also fine: each of the checker’s cases fails for a single reason. With another order, the counts in the middle change.

**Why step 3 removes just one mark.** It fixes three cases. In two, the answer is already right and what’s missing is the log: they stay marked until step 5.

**The log.** The caller and the permission’s actor don’t match precisely when someone presents a permission that isn’t theirs. That’s when the caller has to be recorded. If `etiquetas` brings the agent’s permission and the log says `hizo agente-riego`, it accuses the wrong one.

**Four requests that are rejected**, changing a single thing in the one that’s accepted. There are many others:

| Command | Answers |
| --- | --- |
| `python pedir.py prestado agente-riego leer planillas/semana-51.csv 10:15` | `vencido` |
| `python pedir.py prestado etiquetas leer planillas/semana-51.csv 10:05` | `actor` |
| `python pedir.py prestado agente-riego borrar planillas/semana-51.csv 10:05` | `permiso` |
| `python pedir.py valvulas agente-riego leer planillas/semana-51.csv 10:05` | `destinatario` |

With `valvulas`, the log says `pidió ?`. The gate doesn’t record as a fact what’s said by a permission it didn’t accept as its own.

**Without `.split()`**, `un permiso para leer solo los títulos` (a permission to read only the titles) appears. In a text, `in` looks for a piece: `planillas:leer` is inside `planillas:leer-titulos`. In a list, it compares each whole permission.

**If you still have a mark:**

- “a la hora exacta en que vence” (at the exact time it expires): you used `>` and it should be `>=`.
- “Irupé lee los jornales con su sesión” (Irupé reads the day wages with her session) or “el servicio turnos…” (the turnos service…), with a `KeyError`: you took for granted that there’s always an `act`.
- “el agente presenta la sesión de Irupé” (the agent presents Irupé’s session): you looked at the actor only when there’s an `act`.
- “llama el agente anterior de la cadena” (the previous agent in the chain calls): you took the inner `act`.
- “un permiso sin scope” (a permission with no scope), with a `KeyError`: you used `campos["scope"]`.

## 5. The logs and the withdrawal

**The two logs.** In `prestado`, Irupé’s lines are the ones at 10:04 and 10:08: `hizo irupe`. She read the day wages; the agent tried twice and couldn’t. In `cuenta`, the twelve lines say the same, `pidió irupe`, `hizo irupe`, `s-7`. **It can’t be known** which are hers or who read the day wages. You knowing the agent’s list doesn’t count: in a real case you wouldn’t have it. The changes that shouldn’t be there are schedule 50, deleted, and 52, new.

**The withdrawal, without step 6.** The requests at 10:11 and 10:13 are accepted. The one at 10:15 is rejected as `vencido`. The clock cut the agent off, five minutes after Irupé withdrew the permission.

**With step 6**, the ones at 10:11 and 10:13 come out as `retirado`. The draft keeps what was written at 10:03: withdrawing didn’t undo it.

**The 10:15 request.** The permission is expired and withdrawn at the same time. Both answers are true, and the gate gives the first one it finds.

**The sentence.** Without a list, the withdrawn permission went on working for five minutes, from 10:10 to 10:15. With a list, not at all: the first request after the withdrawal was rejected. If Irupé hadn’t noticed, the expiry would have cut it off, at 10:15.

**In `cuenta` mode** Irupé’s session, `s-7`, has to be cut off, and she’s the one who can’t work. Her password also has to be changed: the agent has it.

**An action that’s accepted and would be a problem.** There are several:

- Writing the draft with the wrong watering minutes. The gate looks at what’s done, not at whether it’s done well. Whoever reviews the draft notices it.
- Reading all the schedules, one by one. Each request is allowed. It’s noticed by counting requests in the log.
- Overwriting a draft Irupé had already corrected. The previous version would have to be kept.

**What this doesn’t prove:** that the agent has no other way in. Here the gate and the agent are the same program, and nothing would stop it from opening the folder. In a real system they’re separate, and only the gate’s account can read the files. You didn’t test how the agent shows who it is either: `llama` arrived already checked.

## 6. The globes

1. **Correct.** The last copy of the list was from 14:18 (B) and the withdrawal was at 14:20 (C).
2. **Wrong.** The log is complete, and the only change to record 40 after the withdrawal is the 14:24 one: `agente-fichas` made it (D). The permission was Malena’s; the action wasn’t.
3. **Wrong.** `g-31` expired at 14:30 (A) and the request was at 14:29. The list rejected it, and the log says so (D).
4. **Unsupported.** “Asked by malena” shows on whose behalf the action was taken. No evidence says what she asked it to do, beyond tidying up the records.
5. **Unsupported.** `agente-envios` presented a permission that wasn’t its own (D). How it got there isn’t recorded: it could have copied it, received it by mistake or read it in a badly made log.

**Why the 14:24 one was carried out:** the withdrawal was on the issuer’s list and not in the copy the gate was looking at.

**The fix:** have the gate consult the list on each request; a withdrawal would cut off at the next request. Copying it more often is also fine, if you say how much is left open: with one copy a minute, up to a minute. A shorter permission helps and isn’t enough: with a fifteen-minute one issued at 14:15, the 14:24 request would have been carried out too.

**How to test it:** withdraw a test permission and request something straight away, within the time you promised: it’s rejected as withdrawn. With another valid permission, which nobody withdrew, the same request is accepted. Without the second test, a gate that rejects everything would look fixed.

**What can’t be known:** what the record said before, whether the measurement was lost right at 14:24, why the agent changed it and how `g-31` got to `agente-envios`.

The most tempting mistake is 3: the request was one minute before the expiry, and at a glance it looks as if the clock cut it off.
