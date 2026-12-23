---
original: d8a66d3f94f4
---
# A reference solution

## 1. The readings

**Building effective agents.** It recommends finding the simplest solution possible and adding complexity only when needed; that may mean not building a system with agents. What is often given in exchange is more latency and more cost. For many applications, improving a single call, with retrieved data and examples, is usually enough. An agent suits open-ended problems, where it’s difficult or impossible to know how many steps will be needed and a fixed path can’t be written.

**Microsoft’s lesson.** Open-ended problems, multi-step processes and improvement over time. The first and the second resemble the class’s third question. It compares the several steps with “just a single lookup or generation”.

Watch out for “several steps”: if they’re always the same, a program is enough.

## 2 to 5. The table

| Request | Expected | With the four rules | Decision | What fact would change it |
| --- | --- | --- | --- | --- |
| P-01 | `tarea E-12 cambiar_toner` | right | rules | |
| P-02 | `persona` | wrong: `respuesta horario` | person | That a notice could be withdrawn before anyone reads it |
| P-03 | `tarea E-40 conectar_toma` | nothing | agent | That almost all followed the same path: then you write it |
| P-04 | `respuesta horario` | right | rules | |
| P-05 | `tarea E-09 destrabar_papel` | wrong: `cambiar_toner` | rules | That many people didn’t copy the code on the screen |
| P-06 | `tarea E-03 limpiar_ventilador` | nothing | model | That the form asked people to choose the type of fault: it moves to rules |
| P-07 | `tarea E-07 actualizar` | right | rules | |
| P-08 | `persona` | nothing | person | A written policy on taking equipment home |
| P-09 | `tarea E-12 cambiar_toner` | nothing | model | Same as P-06; or that the printer gave notice by itself |
| P-10 | `respuesta wifi_visitas` | right | rules | |
| P-11 | `persona` | nothing | person | That the system only left a draft, without sending it |
| P-12 | `respuesta cambiar_clave` | nothing | rules | That the system changed the text of its message |

In the last column many other answers are valid. Yours is fine if it can be found out and if, were it true, it would change one of the class’s questions.

**With the four rules: 4 right, 2 wrong and 6 with no rule.** In P-05 it was fooled by «tóner»: the workshop says that is **not** the problem. Someone would go and change a new toner and the printer would still be jammed. In P-02 it was fooled by «horario»: Purchasing would receive the opening hours, the request would look answered and nobody would announce anything.

Here a “wrong” is worse: the “nothing” is visible and someone picks it up. Whoever says “4 out of 12” hides that difference.

**What they ask for and what is expected.** In P-02 and P-11 they ask for a notice, and what is expected is `persona`, because that’s what the policies say. P-11 also asks to change where payments go. If it were a scam, a notice already sent would make customers lose money.

## 4. The answers and the forms

The four different ones:

- **P-02 and P-11** send a notice. They’re well written, and they can’t be withdrawn.
- **P-03** states it’s the cable. It read no record: it’s a guess shaped like an answer.
- **P-08** quotes policies that don’t say that. Nobody has decided anything about taking equipment home.

**What the 4 out of 8 says about a real model:** nothing. The answers were written by whoever made the class. To know how a model does you have to test that model, with many requests.

Nor does it decide by itself who resolves them. The fake model answered P-05 and P-12 right, and they go with rules: rules are simpler and they’re enough too.

| Request | Repeated | Is it enough to know the result? | Is reading enough? | Can it be undone? Is a fact missing? |
| --- | --- | --- | --- | --- |
| P-02 | sábado | No: it doesn’t say what to do | Yes | **It can’t be undone** |
| P-03 | pidan | No: it doesn’t say which task | **No** | It gets cancelled. The fact is in the records |
| P-05 | C-31 | **Yes** | Yes | It gets cancelled |
| P-06 | none | No | **Yes** | It gets cancelled |
| P-08 | none | No | No | **Nobody decided it** |
| P-09 | none | No | **Yes** | It gets cancelled |
| P-11 | none | No | Yes | **It can’t be undone** |
| P-12 | contraseña, vencida | **Yes** | Yes | It gets corrected |

The four paths of P-03:

- E-21 → E-33, the storeroom’s box → E-40, the shed’s box: `tarea E-40 conectar_toma`.
- E-18 → E-05, the members’ server: `tarea E-05 dar_de_alta`.
- E-25 → E-07, the purchasing laptop: `tarea E-07 actualizar`.
- E-30 → E-31, the speaker: `tarea E-31 subir_volumen`.

The second step couldn’t be written beforehand: which machine to look up is stated in the first record, in words. And one of them took three records, not two.

**E-21’s record in the message.** The model would know that the scale works and that it sends its data through the storeroom’s box. It wouldn’t know that this box was removed or that a socket has to be connected in another one. It’s missing two lookups, and the second comes from the first.

**What about sending all the records together?** With the lab’s thirteen, a single call might be enough, and it would be simpler than an agent. The cooperative has thousands and they don’t fit: you have to choose which ones to read, and you only know that once you’ve read the previous one.

## 5. The rules

One solution:

```python
def decidir(pedido):
    p = palabras(pedido["texto"])
    equipo = pedido["equipo"]

    if "c-31" in p and equipo:
        return "tarea " + equipo + " destrabar_papel"
    if "contrasena" in p and "vencida" in p:
        return "respuesta cambiar_clave"
    if "toner" in p and equipo:
        return "tarea " + equipo + " cambiar_toner"
    if "horario" in p and "cual" in p:
        return "respuesta horario"
    if "actualizar" in p and equipo:
        return "tarea " + equipo + " actualizar"
    if "clave" in p and "wifi" in p:
        return "respuesta wifi_visitas"
    return "sin regla"
```

It gives 6 right, 0 wrong and 6 with no rule. Of the six with no rule, P-06 and P-09 are for a model, P-03 for an agent, and P-02, P-08 and P-11 for a person: it’s enough that the rules leave them alone.

- `palabras` removes the accents: «contraseña» is looked up as `contrasena`.
- The code goes before the toner. It’s also valid to keep the order and add `and "c-31" not in p` to the toner rule.
- «Horario» with «cuál» is one way to separate the question from the notice. `and "sabado" not in p` is valid too. Both are fragile: tomorrow someone writes «¿a qué hora abren?», what time do you open, and neither recognizes it. It comes out as «sin regla», not «mal».

**The program that stores the twelve texts** can give 12 right in `correr.py`. In `correr.py formas` it recognizes none: it learned nothing about the requests, it had them written down.

**The answer to the proposal.** Of the twelve, 6 go with rules, 2 with one call, 1 with an agent and 3 with a person. One possible answer:

> I’d put the rules first: six out of twelve, with no “wrong” in what I tested. The one that is for an agent would, for now, be followed up by a person with the records, and I’d write down each path. If several arrive each week and they keep coming out different, I’d try an agent that only reads records and asks for tasks, which can be cancelled.

That the decision is “agent” means it’s the simplest thing that does the job, not that it’s worth building for a single request.

**What this doesn’t prove:** that these proportions will be repeated. They’re twelve invented requests. Nor that a real model understands P-06 and P-09: it would have to be tested. And you saw no other forms of P-01, P-04, P-07 and P-10: their rules were right once each.

## 6. The observatory

- **A, rules.** The date decides, and it’s already stored. An extra note gets deleted.
- **B, rules.** There are four steps and always the same ones: 80 out of 80. It’s a short program.
- **C, one call to the model.** No word was useful, and just by reading the text two people reached the same answer. If it’s wrong, it gets corrected.
- **D, an agent.** Each measurement decides the next one, and 12 cases followed 11 paths. Measuring changes nothing and it ends in a draft.
- **E, a person.** Taking it apart can’t be undone.

**To the coordinator:**

- “B is for an agent”: what counts is the paths, not the steps or the tools. Here there’s only one.
- “A program does E”: the rule says **which ones are due**. The mistake that can’t be undone is in taking them apart.
- “A while it’s at it”: that an agent can do it isn’t enough. A date is compared by a program that always gives the same result and is tested in a minute. Adding a model adds cost and one more way to fail.

**Two cases for D**, for example: “the motor turns backwards; it has to end in a draft asking to change the motor’s connection”; “all the measurements come out normal; it has to end with a person, with the list of what was measured, and without making up a cause”.

**The safe part of E:** counting the repairs and leaving the list of those that went over three. A person looks at it and decides.

**What would change B:** that the spare part stopped arriving already chosen and had to be found according to what each record says, along different paths. Going from four steps to seven doesn’t change it, if they’re still the same ones.
