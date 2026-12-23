---
original: 4b676d752645
---
# A reference solution

Your texts and your variable names may be different. What gets compared is what each contract accepts and what it rejects, and why.

## 1. The readings

**MCP.**

- `title`, `description`, `icons`, `outputSchema` and `annotations` are optional. The one you shouldn’t leave out is `description`: it’s what tells the model when to use the tool.
- It recommends `{ "type": "object", "additionalProperties": false }`, which accepts only an empty object. The other form, `{ "type": "object" }`, accepts any object, with anything inside.
- The tool that doesn’t exist is a **protocol** error. A missing required piece of data is a problem when validating the input, and that goes with the **tool execution** errors, which come back so that the model can correct. The examples the page gives are a date in another format and a value out of range.

**JSON Schema.**

- By default, a missing field is valid and so is an extra one.
- The empty object is valid because `properties` says how each field has to be **if it’s there**. Nothing makes it required.

**What this doesn’t prove:** that any given program uses these rules. You have to look at what it validates.

## 2. The contracts

`buscar_equipo` changes nothing. `crear_tarea` adds a row, which someone can correct later. `enviar_aviso` can’t be undone: the message has already gone out. Two identical calls to `crear_tarea` leave two tasks, and the contract had better say so.

```json
[
  {
    "nombre": "buscar_equipo",
    "descripcion": "Says what one of the cooperative’s machines is and who is responsible for it. Use it when you already have the machine’s number.",
    "cambia": "Nothing. It only reads.",
    "si_falla": "If the machine doesn’t exist, it answers with an error that says which numbers there are.",
    "argumentos": {
      "type": "object",
      "properties": {
        "equipo": {
          "type": "string",
          "description": "The machine’s number, with the E and the hyphen. For example, E-3."
        }
      },
      "required": ["equipo"],
      "additionalProperties": false
    }
  },
  {
    "nombre": "crear_tarea",
    "descripcion": "Records a pending job on one of the cooperative’s machines and returns the task’s number. It doesn’t do the job or notify anyone.",
    "cambia": "Adds a task to the database. Each call adds another, even if the data is the same.",
    "si_falla": "If the machine doesn’t exist, it answers with an error and doesn’t create the task.",
    "argumentos": {
      "type": "object",
      "properties": {
        "equipo": {
          "type": "string",
          "description": "The machine’s number, with the E and the hyphen. For example, E-3."
        },
        "accion": {
          "type": "string",
          "enum": ["revisar", "actualizar", "reemplazar"],
          "description": "What has to be done. If the person didn’t say, they have to be asked."
        },
        "detalle": {
          "type": "string",
          "description": "Optional. What the person said, in one sentence."
        }
      },
      "required": ["equipo", "accion"],
      "additionalProperties": false
    }
  },
  {
    "nombre": "enviar_aviso",
    "descripcion": "Sends a short message to the person responsible for the machine of a task that already exists. The recipient can’t be chosen.",
    "cambia": "Sends the message. It can’t be undone. Each call sends another.",
    "si_falla": "If the task doesn’t exist, it answers with an error and sends nothing.",
    "argumentos": {
      "type": "object",
      "properties": {
        "tarea": {
          "type": "integer",
          "description": "The number crear_tarea returned, without quotes. For example, 7."
        },
        "texto": {
          "type": "string",
          "description": "The whole message, as the person will read it."
        }
      },
      "required": ["tarea", "texto"],
      "additionalProperties": false
    }
  }
]
```

It’s also fine to add true rules, such as `"pattern": "^E-[0-9]+$"` on the machine, or `"minimum": 1` on the task. The validator from part 4 doesn’t look at them: for now they’re one more explanation.

**The list of machines doesn’t go in the contract** because it changes. If E-5 comes in and nobody touches the file, the contract would reject a machine that exists. The three actions do go in: they’re a decision of the cooperative, not a fact that moves on its own.

**If you were left with a mark:**

- “sin acción” (no action), “sin texto” (no text) or another “sin…”: that field is missing from `required`.
- “revisar, sin detalle” (check, no detail): you made `detalle` required.
- “un campo de más” (an extra field): `"additionalProperties": false` is missing, next to `properties` and not inside it.
- “un equipo que la base no tiene” (a machine the database doesn’t have): you wrote the list of machines in an `enum`.
- “la tarea con decimales” (the task with decimals): you used `number` instead of `integer`.

**What this doesn’t prove:** that your descriptions can be understood. The program only checks that they aren’t empty.

## 3. With no validator

| Request | Does the shape pass? | If it’s run anyway |
| --- | --- | --- |
| 1 | Yes | Answers properly |
| 2 | No: `accion` is missing | Crashes with `TypeError` |
| 3 | Yes. `detalle` is optional and it’s fine for it to come | Creates task 8 |
| 4 | No: `tarea` is `"7"`, a text | The tool says task 7 doesn’t exist |
| 5 | No: there is no `borrar_equipo` tool | It never gets to run: that question was already done |
| 6 | **Yes**: `E-9` is a text, as the contract asks | The tool answers that it doesn’t exist |
| 7 | No: `formatear` isn’t in the `enum` | **Creates task 9: format the counter’s computer** |
| 8 | No: `urgente` isn’t in the contract | Crashes with `TypeError` |
| 9 | No, for two reasons: `accion` is missing and `acion` is extra | Crashes with `TypeError` |
| 10 | Yes | Creates a task about E-3 |

- Python stops the ones that don’t match the function: 2, 8 and 9. The message talks about Python functions and arguments: it’s useful to a programmer. And with nobody to catch it, it brings down the whole program.
- Number 7 was carried out anyway. Nobody asked to format anything, and it was recorded as a job to do.
- In number 4, the message is true for the program and confusing for whoever reads it: there is a task `7`, and it looked for `"7"`.

The most likely mistake is to mark number 6 as bad. The machine doesn’t exist, but that can’t be seen in the shape: you have to look at the database.

## 4. The validator

```python
def es_del_tipo(valor, tipo):
    """Dice si un valor es del tipo que pide el contrato: "string" o "integer"."""
    if tipo == "string":
        return isinstance(valor, str)
    if tipo == "integer":
        return isinstance(valor, int) and not isinstance(valor, bool)
    return True


def revisar(pedido, contratos):
    """Devuelve una lista con todos los problemas. Si está vacía, la forma está bien."""
    # 1. ¿Existe una herramienta con ese nombre?
    contrato = None
    for uno in contratos:
        if uno["nombre"] == pedido.get("nombre"):
            contrato = uno
    if contrato is None:
        return [f"no hay una herramienta llamada {pedido.get('nombre')}"]

    # 2. ¿Los argumentos son un objeto, con nombres y valores?
    argumentos = pedido.get("argumentos")
    if not isinstance(argumentos, dict):
        return ["argumentos tiene que ser un objeto"]

    esquema = contrato["argumentos"]
    propiedades = esquema.get("properties", {})
    obligatorios = esquema.get("required", [])
    problemas = []

    for campo in obligatorios:
        if campo not in argumentos:
            problemas.append(f"falta {campo}")

    if esquema.get("additionalProperties") is False:
        for campo in argumentos:
            if campo not in propiedades:
                problemas.append(f"{campo} no está en el contrato")

    for campo, valor in argumentos.items():
        if campo in propiedades:
            regla = propiedades[campo]
            if "type" in regla and not es_del_tipo(valor, regla["type"]):
                problemas.append(f"{campo} tiene que ser {regla['type']}")
            elif "enum" in regla and valor not in regla["enum"]:
                problemas.append(f"{campo} tiene que ser uno de estos: {', '.join(map(str, regla['enum']))}")

    return problemas
```

Of the 13 cases, 10 are left with step 3, 8 with step 4, 3 with step 5 and none with step 6. If you did the steps in another order, the counts in between are different.

The `elif` avoids saying the same thing twice: if `accion` is a number, it has already been said that it isn’t a text. With two separate `if`s it’s fine too.

**If you were left with a mark:**

- “uno con true donde va un entero” (one with true where a whole number goes): you still have to rule out `bool`.
- “una sin required ni additionalProperties” (one without required or additionalProperties): you used `esquema["required"]`, which crashes if it isn’t there, or rejected extra fields without looking at what the contract says.
- “uno con el nombre del campo mal escrito” (one with the field’s name misspelled): it has two problems and your list brings one.
- “otra herramienta…” (another tool…): you wrote the help desk’s names inside.

**What this doesn’t prove:** that your validator understands all of JSON Schema. It understands five words, and it’s stricter on one of them: to JSON Schema, `7.0` is a whole number; to `isinstance`, it isn’t. The checker doesn’t test that value.

## 5. With a validator

Four pass the shape: 1, 3, 6 and 10. Six are rejected: 2, 4, 5, 7, 8 and 9. The database is left with task 7, which was already there; 8, update E-1; and 9, check E-3. **The formatting one is no longer there.** No notice went out.

- **Number 6** was stopped by the tool. It says there is no E-9, that nothing was created and that the number should be confirmed with whoever asked. It doesn’t suggest choosing another machine.
- **Number 10** created a task to check the storeroom’s laptop, E-3. Raúl had talked about the printer, E-4. The request has the right shape, the machine exists and the action is valid. The contract doesn’t know what Raúl said. To see it you have to compare his sentence with the task that was left.
- **The loop** has six messages: the person, the model, the tool, the model, the tool and the model. Nothing is added to the database. It doesn’t prove that a real model would correct its request: the script was written before it started. It proves which way each error goes back.
- **The empty notice** goes out: `""` is a text. With `"minLength": 1` in the contract, **it still goes out**, because your validator doesn’t look at that word. A written rule nobody checks stops nothing. For it to count you have to add a step, for example this one, before the one that looks at the `enum`:

```python
            elif len(str(valor)) < regla.get("minLength", 0):
                problemas.append(f"{campo} es demasiado corto")
```

## 6. The nursery

| | The validator | The program |
| --- | --- | --- |
| 1 | Passes: `10` is a whole number | Waters for 10 **seconds**, not 10 minutes |
| 2 | Passes: `minutos` is extra, but the contract doesn’t forbid it, and `tiempo` isn’t required | Uses 900 seconds: waters for 15 minutes, not 5 |
| 3 | Rejects: `este` isn’t in the `enum` | Doesn’t water |
| 4 | Passes | Answers “Error 3” and doesn’t water |
| 5 | Passes | Waters for 10 minutes, as asked |

**The note.** It’s true that the validator accepted 1 and 2 and that both came out wrong. It’s false that it’s badly programmed: it answered what the contract says. Nowhere does it say that `tiempo` is in seconds, that it’s required or that other fields aren’t accepted. Writing the validator again, with the same contract, would give the same. The problem is in the **contract**.

**The corrected contract.** One version:

```json
{
  "nombre": "regar",
  "descripcion": "Waters a sector of the nursery now. It doesn’t schedule watering for later.",
  "cambia": "Opens the sector’s valve and closes it when done. The water used can’t be recovered.",
  "si_falla": "If more than 1800 seconds are asked for, it answers with an error and doesn’t open the valve.",
  "argumentos": {
    "type": "object",
    "properties": {
      "sector": { "type": "string", "enum": ["norte", "sur"], "description": "The sector to be watered." },
      "segundos": { "type": "integer", "description": "How long the watering lasts, in seconds. 10 minutes is 600." }
    },
    "required": ["sector", "segundos"],
    "additionalProperties": false
  }
}
```

The program then has to read `segundos`. It’s also fine to keep `tiempo` and explain the unit, or to ask for `minutos` and have the program do the sum. And it’s fine to leave the time optional, if the contract says that in that case it’s 15 minutes.

**The message:** “You asked for 3600 seconds and the maximum is 1800, half an hour. No valve was opened. Ask for less time, or ask the person whether they want two waterings.”

**What would change.** It depends on your contract, because the requests are already written. Number 3 is always rejected. With `"additionalProperties": false` and the time field required:

- **If the field is called `segundos`,** the other four are rejected too: none of them has it.
- **If it’s called `minutos`,** number 2 passes and waters for the 5 minutes asked for. Numbers 1, 4 and 5 are rejected.
- **If you kept `tiempo`,** number 2 is rejected. Number 1 passes again and waters for 10 seconds again: explaining the unit helps whoever writes the next request, it doesn’t change one already written.

**What you can’t know about number 5:** whether whoever wrote it knew the unit or got it right by chance. The contract doesn’t say it.

The most tempting mistake is to fix the validator, because it’s the last one that said yes.

## Optional

To the invented answer, the validator replies that `tarea` has to be a whole number. First the task had to be created, and then the number it returns used. The description of `tarea` says so, if you wrote where that number comes from. With the assistant you use, the result may be different.
