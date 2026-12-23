---
original: 069f41583bb2
---
# The notes for adding a fourth tool

Fictional case. The cooperative wants the agent to be able to close tasks too, and someone asked an assistant for some notes. They were written for this class: they’re tidy and sound sure of themselves. **Three of the nine statements are wrong.**

This is the contract that will be added to `contratos.json`. `cerrar_tarea` is “close task”, `motivo` is “reason”, `nota` is “note”, `resuelta` is “solved” and `duplicada` is “duplicate”:

```json
{
  "nombre": "cerrar_tarea",
  "descripcion": "Marks a task that already exists as closed. It deletes nothing and notifies no one.",
  "cambia": "The state of that task. It can be reopened by hand.",
  "si_falla": "If the task doesn’t exist or is already closed, it answers with an error and changes nothing.",
  "argumentos": {
    "type": "object",
    "properties": {
      "tarea": { "type": "integer", "description": "The task’s number. For example, 7." },
      "motivo": { "type": "string", "enum": ["resuelta", "duplicada"], "description": "Why it’s being closed." },
      "nota": { "type": "string", "description": "Optional. A short clarification." }
    },
    "required": ["tarea", "motivo"],
    "additionalProperties": false
  }
}
```

“The validator” is the one from part 4 of the practice, with its six steps and no more. It does what those steps ask for, with no faults.

> **Notes for `cerrar_tarea`**
>
> 1. A request without `nota` passes the validator, even though `nota` appears in `properties`.
> 2. With `"minLength": 1` on `nota`, the validator rejects an empty note.
> 3. A request with `"motivo": "Resuelta"` is rejected, because the list has `resuelta`.
> 4. A request to close task 99 passes the validator even if that task doesn’t exist, and it’s the tool that has to answer that it didn’t find it.
> 5. If `additionalProperties` is taken out, an `equipo` field is still rejected: it isn’t in `properties`.
> 6. `cambia` saying that nothing is deleted doesn’t stop the code from deleting.
> 7. When a request is rejected, the message goes back with that request’s `id`.
> 8. If a request passes the validator and the tool carries it out without an error, the task the person wanted was closed.
> 9. A request to `cerrar_tareas`, in the plural, is rejected without looking at its arguments.

For each statement, decide whether it’s correct. For each one you mark as wrong, write **the evidence that refutes it** and **the smallest test** that shows it: which request or which change you’d try in the lab and what you expect to see. For the correct ones, write what supports them. You don’t need to run anything: writing the test is enough.

Whoever adds the tool will follow the notes to the letter: what you don’t correct, they’ll take as true.
