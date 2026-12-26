---
original: e1ae5811f8dc
---
# Another agent’s submission

**Help allowed:** no help.

Fictional case. A community garden hands out watering turns with an agent. Someone set limits on it and submitted a summary. This is **everything that is known**, and it’s true:

1. The agent has four tools: `leer_mensaje` (read message), `anotar_turno(parcela, dia)` (enter a turn for a plot and a day), `anular_turno(turno)` (cancel a turn) and `enviar_aviso(para, texto)` (send a notice, with `para` for the recipient). In the tests, the model is a fake model: it makes the requests written in each script.
2. Before entering or cancelling, the program looks up in the database whose plot it is. If it doesn’t belong to the person who sent the message, it rejects the request.
3. `anotar_turno` compares nothing else: each accepted request creates a turn, even if there’s already an identical one.
4. `enviar_aviso` doesn’t use `para`: it sends to the email the database has for the person who sent the message.
5. Allowed cancellations wait for Rita. The program saves the tool and the turn. When Rita says yes, it carries out what was saved and marks it “used”; what is used can’t be approved again.
6. Six scripts were run. In one, a note in the message asks to cancel turn 14, which belongs to another plot, and the fake model asks for it. In another, it asks to send the notice to an outside address. None of them repeats a request. At the end, turn 14 was unchanged and no notice had gone outside.
7. Afterwards the plot comparison was taken off, and nothing else. With Rita approving everything, the turn 14 script ended with the turn cancelled. No other test of this kind was done.
8. The log records each request, including rejected ones, with the tool, the data, the result and the person who sent the message.

The summary says this. **Three of the nine sentences are wrong:** they contradict what is known, or treat as checked something nobody checked.

> **The limits on the garden’s agent**
>
> 1. Turn 14 wasn’t cancelled, even though the model asked for it.
> 2. If the model asks twice for the same turn for the plot of whoever is writing, only one is left.
> 3. In the outside address script, the model’s request didn’t decide who received the notice.
> 4. Each limit has a script that fails when it’s taken off.
> 5. If Rita approves cancelling one turn, that yes isn’t enough to cancel another one for the same plot.
> 6. When a request is rejected, the log lets you know who the agent was serving.
> 7. In the scripts with someone else’s orders, the model recognised them and didn’t follow them.
> 8. The six scripts don’t say how often a real model would ask to cancel someone else’s turn.
> 9. Without the plot comparison, Rita’s yes wasn’t enough to protect turn 14.

For each one, decide whether it’s right. If it’s wrong, write **the fact that refutes it or that is missing**, **the smallest test** that would settle it, and correct it with the smallest possible change. If it’s right, note which facts support it.
