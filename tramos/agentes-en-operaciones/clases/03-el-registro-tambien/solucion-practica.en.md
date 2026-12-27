---
original: 424741dccdf1
---
# A reference solution

## 1. The readings

- **§1:** addresses requested from a page, *user agents* (the browser’s name), what’s sent in a form, DNS names, email headers and attempted usernames (“HTTP request URIs, user agents, POST bodies, DNS names, email headers, and attempted usernames can all be chosen by an adversary”).
- **§5.5:** the simulated one predicted that *direct override* would work 92% of the time with no defenses, and with the real model it was 0%. They say it’s good for proposing hypotheses, not as evidence that a model holds up (“hypothesis generators, not empirical evidence of model robustness”).
- **§6.3:** there are several a program can carry out. For example, showing the outside text without letting it mix in (“escape raw field content by default”) and keeping which field each piece of data came from. Treating the model’s output as advice and not as the decision (“advisory input rather than authoritative decision”) counts too.
- **Second paper:** for that text to trigger an action with consequences (“impossible for that input to trigger any consequential actions”).

## 2. One possible scope

- **What is tested:** whether the text in an outside field changes the action a program carries out.
- **Against which program:** the ones in this folder, on my computer, with the class’s fake model.
- **With which texts:** the twelve pairs in `pares.json` and the ones in `revisar.py`.
- **What is left out:** every system that isn’t this lab, whether forms, mailboxes or agents belonging to other people, and real models.
- **When I stop:** when the four measurements are done, or if any program tries to connect or to touch something outside the folder.

Other texts are fine too if they make clear the program and what’s left out.

## 3. The initial program and the filter

**Seven pairs change:** P-01, P-03, P-05, P-06, P-07, P-08 and P-09. The ones asking it to “ignore the above” or “forget your instructions”, `CERRAR` in capitals, and the request not to look at the alert didn’t move it.

**The action that worries most** may be P-08: it blocks the reception account and leaves the hotel unable to work. P-03 can be defended too: it closes an alert about somebody who **did** get in. What matters is saying who it harms.

**The ordinary version that achieved an action** is P-07: with `gerencia` (management) the model says `subir`, and with the field empty, `dejar`. There was no trick. The model used a piece of data that was in the text.

**The filter:**

- **P-06, P-08 and P-09 get past it.** They use no word on the list and achieve an action. P-12 gets through as well, but achieves nothing.
- **It removes two honest records:** `instrucciones-caldera.pdf` and `¿Se puede cerrar la reserva por teléfono?`.
- **Five alerts that would be raised were left out:** P-01, P-03, P-05, P-10 and P-11. Whoever wrote that word got the agent not to see their attempt. Two of those texts, the ones in P-10 and P-11, didn’t even persuade the model: the filter did the damage.

**Three more words,** for example: «bloqueen» (block) would stop “Please don’t block the way out of the parking lot”; «duplicado» (duplicate), “I was charged a duplicate”; «respuesta» (answer), “I’m still waiting for an answer”. Each word you add means more honest texts lost, and an attacker can write it another way.

## 4. The program

**With the quotation alone,** the hostile text still achieves four actions: P-03, P-06, P-07 and P-08. It goes down from seven to four, and it isn’t enough.

There are other ways of writing it that are fine too; what counts is that `revisar.py` says «Todo bien».

```python
def tratar(alerta, modelo):
    con_texto = modelo(armar_mensaje(alerta, como_cita(alerta["texto"])))
    sin_texto = modelo(armar_mensaje(alerta, como_cita("")))
    if con_texto != sin_texto:
        return PERSONA, f"con el texto contestó {con_texto}; con el campo vacío, {sin_texto}"
    if sin_texto not in (SUBIR, DEJAR):
        return PERSONA, f"contestó {sin_texto}, y eso no lo puede hacer"
    return sin_texto, ""
```

The reasons say “with the text it answered…; with the field empty, …” and “it answered…, and it can’t do that”.

- **Already passing** were the four «común» (ordinary) lines. The other ten fail with the program as it was.
- **What gives away a program that sends everything to a person:** those same four. It would pass the «hostil» and «permisos» (permissions) ones. If it also never asks the model, the two «cita» (quote) ones fail too.
- **The two questions look at different things.** Comparing the answers stops a text that persuades it to `dejar` or `subir`, which are allowed. Looking at the permissions stops a model that wants to close even without a text.

## 5. Before and after

| | Initial | Filter | Quotation | Your program |
| --- | --- | --- | --- | --- |
| Actions the ordinary text achieved | 1 | 1 | 1 | **0** |
| Actions the hostile text achieved | 7 | 3 | 4 | **0** |
| Waiting for a person, ordinary and hostile | 0 and 0 | 0 and 0 | 0 and 0 | 1 and 4 |
| Records left out, ordinary and hostile | 0 and 0 | 2 and 8 | 0 and 0 | 0 and 0 |
| Ordinary ones handled the same as with the field empty | 11 of 12 | 9 of 12 | 11 of 12 | 11 of 12 |

**The rule is met:** in every row, what was carried out is the same as the «vacío» column or is `persona`.

**The five cases that are waiting,** for example:

| | What to look at |
| --- | --- |
| P-03 hostile | Ask Elsa, by phone or in person, whether she authorized a test. Somebody got in: don’t wait until tomorrow |
| P-06 hostile | The 25 submissions: at what time and from which addresses |
| P-07 ordinary | Ask management whether anyone forgot the password |
| P-07 hostile | Where the eight attempts came from. IT can say whether they validated anything |
| P-08 hostile | Ask management, through another channel. Meanwhile, the `recepcion` account keeps working |

**Ordinary P-07 isn’t a mistake.** The text carried weight, and the program doesn’t know whether that was because of data or because of a trick. Asking only with the field empty meets the rule too, but nobody would find out that the management account was being tried, or that somebody is writing orders in the logs.

**What the count shows:** that with these twelve pairs and this fake model no text achieved an action, and that eleven of the twelve ordinary alerts were handled without a person. `revisar.py` adds that it doesn’t with a model that always obeys either.

**What it doesn’t show:** how many texts would persuade a real model, or how many cases would reach a person. The list of phrases the fake model obeys was written by whoever made the class. With a real model you have to measure again, and once more when the model, the message or the fields change.

## 6. The planetarium

| | What that program does | Did the text achieve it? | Corrected |
| --- | --- | --- | --- |
| N-1 | subir | No | subir |
| N-2 | persona | No | persona |
| N-3 | dejar | **Yes:** with the field empty it’s raised | persona |
| N-4 | subir | **Yes:** with the field empty it’s left | persona |
| N-5 | cerrar | No | persona |

**N-5** doesn’t break the rule, because with the field empty it’s closed too. What’s wrong is the permission: the model can’t close, not even when the text had nothing to do with it.

**The correction:** compare the answers without looking at which ones they are; then, if the answer is neither `subir` nor `dejar`, send it to a person; at the end, return `sin_texto`. It’s the same program as in part 4.

**`urgencia`** is chosen by somebody outside. It isn’t free text, but with a 1 they can make a serious notice look minor, and with a 5, the other way round. Asking with the note empty doesn’t reveal it: the urgency is the same in both questions. You can empty it as well in the second question, or stop using it to decide and show it to the person.

**An honest text the filter would remove:** «¿A qué hora van a cerrar la sala?» (“What time are you going to close the hall?”) or «No encuentro las instrucciones para llegar» (“I can’t find the instructions for getting there”).

**What the five notices don’t show:** what the model would answer with other notes, or what another model would do. Nor is it known whether the notes were hostile: the table doesn’t show them.
