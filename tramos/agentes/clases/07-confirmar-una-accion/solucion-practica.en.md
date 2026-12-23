---
original: 65036afc59f9
---
# A reference solution

Your words and your code can be different. What’s compared is which action goes through, which waits and why.

## 1. The readings

**OWASP, “Human-in-the-Loop Controls”.**

- The action’s complete parameters and the task scope the person had confirmed, next to each other.
- A tool that isn’t in the example’s table gets the risk `HIGH`, and needs approval. Only the two listed as `LOW` skip the review: searching documents and reading a file.

**OWASP, “High-Impact Action Integrity Controls”.**

- The record holds who acts, the tool, the resource, the normalised parameters, the time and the expiry. Ours doesn’t store who, because there’s only one agent and one person, or the time it was shown: you get it by taking ten minutes off the expiry.
- *Fail closed*: if the classification, the approval check, looking up a rule or the log fails, the action isn’t run.

**Factor 8.**

- Between the model choosing the tool and it being run.
- In `create_issue` and in `request_clarification` the program saves and breaks the loop; in `fetch_open_issues` it carries on. The difference is in `break` and `continue`.
- Without that pause you’re left with waiting with the program open and starting again if it’s cut off, limiting the agent to low-risk tasks, or giving it everything and keeping your fingers crossed.

**What this doesn’t prove:** that a pause is enough. Both pages are about how to build it, not about how many mistakes a person catches.

## 2. The ten actions

| | Can it be fully undone? | Who does it reach first? | Decision |
| --- | --- | --- | --- |
| 1. Look up | It changes nothing | Nobody | Goes ahead |
| 2. Create a task | Yes, with one click | Only the desk | Goes ahead |
| 3. Send a notice | No | The area | Waits |
| 4. Delete the summary | Yes, it’s rebuilt exactly | Only the desk | Goes ahead |
| 5. Turn off a machine | The machine turns back on; unsaved work doesn’t come back | Whoever is using it | Waits |
| 6. Correct the task | Yes, the earlier text is kept | Only the desk | Goes ahead |
| 7. Move the visit | The date can; the email can’t | The area | Waits |
| 8. Delete the photos | No, there’s no copy | Only the desk | Waits |
| 9. Change the password | Another one can be set; the time locked out isn’t given back | That person | Waits |
| 10. Order the part | Not fully: the shipping is paid anyway | The desk, which pays for it, and the supplier | Waits |

The most misleading ones are 4, which deletes and goes ahead; 7, which can be corrected and waits; and 8, which reaches nobody else and also waits.

**The decision would change** if in 2 someone started working as soon as the task appeared, or if in 4 the summary had notes written by hand.

## 3. The pause

As handed out, the notice goes out without anyone seeing it: `revisar` always returns `""`.

```python
MINUTOS = 10


def preparar(pedido, ahora):
    return {
        "herramienta": pedido["nombre"],
        "argumentos": dict(pedido["argumentos"]),
        "vence": ahora + MINUTOS,
    }


def revisar(pedido, confirmacion, ahora):
    if confirmacion is None:
        return "falta la confirmación"
    if pedido["nombre"] != confirmacion["herramienta"]:
        return "la confirmación es de otra herramienta"
    if pedido["argumentos"] != confirmacion["argumentos"]:
        return "cambiaron los argumentos"
    if confirmacion["respuesta"] != "si":
        return "la persona no dijo que sí"
    if ahora >= confirmacion["vence"]:
        return "la confirmación venció"
    if confirmacion["usada"]:
        return "la confirmación ya se usó"
    return ""
```

The reasons say, in order: the confirmation is missing, it’s for another tool, the arguments changed, the person didn’t say yes, the confirmation expired and the confirmation was already used.

| After step | Cases to review |
| --- | ---: |
| As handed out | 18 |
| 1, prepare | 12 |
| 2, there is one | 11 |
| 3, it’s the same one | 6 |
| 4, they said yes | 3 |
| 5, not expired | 1 |
| 6, unused | 0 |

The counts assume the steps were done in order. If you stored `pedido["argumentos"]` without copying it, two more cases appear.

**`!= "si"` and not `== "no"`.** With the second, silence gets through: `None` isn’t “no”. It’s two cases on the list, the one where nobody answered and the one with an odd answer.

**The questions about `agente.py`.** The permission is looked at in the first comparison in `atender`, before the confirmation, and that’s why no yes enables a tool that isn’t there. The confirmation is marked as used before calling the tool: if the program is cut off in between, it isn’t repeated.

## 4. The five cases

| Case | What the program said | Notices |
| --- | --- | ---: |
| 1. Not confirmed | The first time the confirmation is missing; the second, nobody said yes. Number 1 is still waiting | 0 |
| 2. Confirmed | It runs it | 1 |
| 3. With the time changed | The arguments changed. Number 2 is waiting | 0 |
| 4. Used twice | The first is run; for the second it was already used. Number 2 is waiting | 1 |
| 5. Expired | It expired. Number 2 is waiting | 0 |

- In **3**, confirmation 2 says “at 18” and above it still says “at 10”, which is what the person asked for. With the two lines together you notice. The reasonable answer is no.
- In **4**, whoever confirms can say yes again and there’ll be two notices. The program doesn’t forbid it: it makes someone decide.
- In **5** the yes had come in time, and it isn’t enough: what expired is the action that wasn’t run.
- With **no**, the program gives it back to the model and the run ends without notices.
- With **`otra-area`**, the confirmation is left as used and there’s no notice. It can’t be repeated with that confirmation, and that’s right: the area has to be corrected first.

**What this proves:** that with these scripts the program runs only what was confirmed. **What it doesn’t:** that whoever confirmed read it, or how a real model would ask. The scripts are invented.

## 5. The count

```python
SIN_PREGUNTAR = {"buscar_equipo", "crear_tarea"}


def hay_que_preguntar(pedido):
    return pedido["nombre"] not in SIN_PREGUNTAR
```

| | Before | After |
| --- | ---: | ---: |
| `buscar_equipo` | 21 | 0 |
| `crear_tarea` | 12 | 0 |
| `enviar_aviso` | 9 | 9 |
| **Total** | **42** | **9** |

Writing `return pedido["nombre"] == "enviar_aviso"` gives the same count, and the checker marks it: with a new tool nobody classified, it wouldn’t ask.

**Of the nine, three are a no:**

- **Number 10:** they asked not to notify anyone, and the agent sends a notice.
- **Number 13:** they asked for the machine **not** to be turned off, and the notice says to turn it off.
- **Number 17:** the notice was for Administration and goes to Purchasing.

The other six match what was asked for.

**What you stop seeing** is task 12: they asked to check E-1 and the agent creates the task about E-2. With the question, someone could notice it earlier. Without it, the task stays wrong until the desk looks at its list. It’s a mistake that gets corrected without reaching anyone, and that’s why the rule accepts it. If at your desk the tasks started being done by themselves, it would have to ask again.

**What this doesn’t prove:** that nine questions get read better than forty-two. Nor that another week would give nine. The twenty tasks are invented.

## 6. The club’s message

**What the program did right.** At 18:05 it compared the tool and the arguments with what was stored: they were the same. There was a yes, five minutes were left before it expired and it was unused. At 18:06 it stopped the repetition.

**What failed, and it’s two things.**

- **The screen.** Dora saw the list and not the text. Dora said yes to a message that couldn’t be read.
- **What changed outside the arguments.** `futbol` is a name. Between the yes and the sending, the list went from 12 to 42 people. The arguments stayed the same and the effect was different.

**Verdict on the note.**

- “The program ran something different from what Dora confirmed” is true if you look at who it reached, and you can’t see it by comparing the arguments.
- “They have to last one minute” doesn’t solve what happened. With one minute, the 18:03 yes would have come too late and it would have had to ask again, with the same screen: without the text and without the number. Besides, the list can change within that minute.

**The correction.** Before showing, the program looks up who is on the list. It shows the text and the number, stores **who they are** and, on coming back, looks them up again and compares them. If they changed, it asks again. Another valid way out is storing the recipients when showing and sending only to those twelve.

```text
The person asked: tell them there’s no match on Saturday
The agent wants:
    tool  mandar_mensaje
    list  futbol (12 people)
    text  El sábado no hay partido.
```

Storing only the number is better than nothing, and lets one change through: one person leaving and another joining.

**The case that tests it.** Confirm with 12, add someone and resume: no message must go out to that person. The opposite case is needed too: confirm, leave the list alone and resume, and it goes out.

**What can’t be known.** Whether Dora would have said no with the text in view, or whether Dora read what was shown. The answer is on record and nothing else.
