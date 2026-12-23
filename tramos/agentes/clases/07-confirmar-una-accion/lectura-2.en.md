---
original: 8d69937c708b
---
# A yes for a single action

## A flag isn’t enough

The shortest way to remember that someone accepted is to store a flag:

```python
if confirmado:
    ejecutar(pedido)
```

`confirmado` is “confirmed”, `ejecutar` is “run” and `pedido` is “request”. Confirmed what? Fictional case, at the neighbourhood centre: the agent shows “Book the small room, Friday 8 pm” and the secretary says yes. Meanwhile, the model changes its mind and asks for the large room, which costs money. The flag is still true and the program books the large one.

The person didn’t accept “whatever comes next”. They accepted **that** action. So the whole action has to be stored, together with the answer.

## What gets stored

When the program stops, it writes this down before showing anything:

| Data | In the example |
| --- | --- |
| The tool | `reservar` (“book”) |
| All the arguments | `{"salon": "chico", "dia": "viernes", "hora": 20}` (small room, Friday, hour 20) |
| Until when it’s good | 17:10, ten minutes after showing it |
| The answer | None yet |
| Whether it has been used | No |

What gets stored is a **copy**. In Python, `guardado = pedido["argumentos"]` (`guardado` is “stored”) doesn’t copy: it leaves two names for the same dictionary, and if one changes later, both change. The comparison would always say they’re equal. `dict(pedido["argumentos"])` makes a new dictionary. It’s enough when the values are texts and numbers; if there are lists or other dictionaries inside, you need `copy.deepcopy`.

With several agents or several people, you also store who asked and who answered. Here there’s one of each.

## Really stopping

The program stores, shows and **ends**. It doesn’t sit waiting with the window open: the person may take a while, and if the power goes out nothing is lost. When someone answers, it’s run again and carries on from what was stored. Factor 8 of 12-Factor Agents, a guide on how to program agents, stresses exactly that: you have to be able to stop between the model **choosing** the tool and the program **running** it.

## The five questions on coming back

On resuming, the model asks again. The program runs it only if all five come out as yes:

1. Is there a stored confirmation?
2. Is it for this tool and these arguments, all of them?
3. Is the answer yes? Not being “no” isn’t enough: maybe nobody has answered.
4. Has it not expired yet?
5. Is it unused?

If any fails, it doesn’t run it. Whatever the agent wants to do now is another action, and goes through another question.

The expiry is there because things change: on Friday at 17:00, the small room was free; on Monday, who knows. And the used mark is there because a yes to **one** message isn’t a yes to two.

There’s another valid way of coming back: running the stored action directly, without asking the model. That way there’s nothing to compare, and questions 1, 3, 4 and 5 are still needed. In the practice we compare because the model keeps working after the pause and can ask for anything.

## Spend it first, then run

When is it marked as used? If you run first and the program is cut off before marking, the confirmation stays free and the action can be done twice.

The other way round, if you mark first and it’s cut off before running, it wasn’t done and you have to ask again. It’s annoying, but it doesn’t duplicate. One cost remains: a used confirmation **doesn’t prove** that the action was done. You look for that in the database.

## Complete it

At 17:00 “Book the small room, Friday, hour 20” was shown, and it expires at 17:10. The first row is done. Complete the others:

| What happened | Is it run? | Which question stops it? |
| --- | --- | --- |
| Yes at 17:04; at 17:05 it asks for the same | Yes | None |
| Yes at 17:04; at 17:05 it asks for the same with `hora` 21 | … | … |
| Nobody answered; at 17:05 it asks for the same | … | … |
| Yes at 17:09; at 17:12 it asks for the same | … | … |
| Yes at 17:04; it booked at 17:05 and at 17:06 it asks for the same | … | … |

> **Sources:** approval bound to the exact action, with an expiry and protection against repeating it, is adapted from “High-Impact Action Integrity Controls”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Stopping between choosing and running, from [12-Factor Agents, factor 8](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-08-own-your-control-flow.md), by HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary and our own examples. The order of the questions and the cases are our own.
