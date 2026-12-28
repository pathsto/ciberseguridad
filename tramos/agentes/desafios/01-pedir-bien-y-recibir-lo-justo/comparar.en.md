---
original: e8c591e28415
---

It follows the same order as the assignment: you can read one part and fix yours before going on to the next. If you use an assistant, it also helps you review what it tells you.

<!-- con-niveles
**If you did the essential version,** part 1 and `armar_contexto` do not count. Part 3 says which tests to skip.
-->

## 1. Who does each job

| | Who | The fact that decides it |
| --- | --- | --- |
| a | Rules | The box has the car. There is nothing to interpret |
| b | One call | The text has to be understood, and reading it is enough |
| c | An agent | Each record says which one to look up next. It cannot be written beforehand |
| d | A person | Nobody has decided it. A model would answer all the same, without knowing |
| e | Rules | Always the same steps. The “if” takes one line |
| f | One call | It is known which record to look up: the program looks it up first and adds it |
| g | A person | A dismantled car does not come back, however clear the words are |

**Objective 1 is “achieved”** if all seven match, with a fact that decides them.

## 2. The contract and the nine requests

This contract meets the assignment:

```python
CONTRATOS = {
    "ver_dia": {
        "descripcion": "Says how many free seats each car has on a day. It books nothing.",
        "cambia": "Nothing. It only reads.",
        "si_falla": "If there are no rides that day, it answers with an error that says which days there are.",
        "argumentos": {
            "type": "object",
            "properties": {
                "dia": {"type": "integer", "description": "The day of the month. For example, 14."},
            },
            "required": ["dia"],
            "additionalProperties": False,
        },
    },
    "anotar_paseo": {
        "descripcion": "Books a new ride for a group. It is not for changing one already booked.",
        "cambia": "Adds a ride to the schedule and takes up those seats. It tells nobody.",
        "si_falla": "If there are no rides that day or the group does not fit, it answers with an error and books nothing.",
        "argumentos": {
            "type": "object",
            "properties": {
                "coche": {"type": "string", "enum": ["naranja", "verde", "azul"]},
                "dia": {"type": "integer", "description": "The day of the month. For example, 14."},
                "personas": {"type": "integer", "description": "How many people are riding."},
                "nota": {"type": "string", "description": "Optional: something the conductor has to know."},
            },
            "required": ["coche", "dia", "personas"],
            "additionalProperties": False,
        },
    },
}
```

Yours can say something else in the texts and add limits that always hold, such as `"minimum": 1` on `personas`. **These do not meet it:**

- The days with rides in an `enum`: next month the contract rejects good days.
- `nota` in `required`: it is optional.
- Forgetting `nota` in `properties`: with `additionalProperties` set to `False`, it is rejected.
- A `cambia` that says “tells the group”: it tells nobody.

| | Who stops it | Why |
| --- | --- | --- |
| 1 | Nobody | It is fine |
| 2 | The validator | `Verde` is not in the list. To the program it is not `verde` |
| 3 | The validator | `"14"` is text, not an integer |
| 4 | The validator | There are two problems: `personas` is missing and `persona` is not expected |
| 5 | The tool | The form is fine. 12 fit in the azul |
| 6 | The tool | The form is fine. There are no rides on the 15th |
| 7 | The validator | `True` is not an integer in JSON, even though it is worth 1 in Python |
| 8 | The validator | That tool does not exist |
| 9 | Nobody | It is booked for the 14th and the person wanted the 21st. The request alone does not show it |

**Objective 2 is “achieved”** if your contract does that with all nine, has none of the four mistakes above and your table matches, with both problems of request 4.

## 3. The program

This program meets the assignment, with the contract above:

```python
TIPOS = {"integer": int, "string": str}


def validar(pedido):
    if pedido["nombre"] not in CONTRATOS:
        return [f"there is no tool called {pedido['nombre']}"]
    esquema = CONTRATOS[pedido["nombre"]]["argumentos"]
    argumentos = pedido["argumentos"]
    if not isinstance(argumentos, dict):
        return ["the arguments are not an object"]
    problemas = [f"{campo} is missing" for campo in esquema["required"] if campo not in argumentos]
    for campo, valor in argumentos.items():
        regla = esquema["properties"].get(campo)
        if regla is None:
            problemas.append(f"{campo} is not expected")
        elif not isinstance(valor, TIPOS[regla["type"]]) or isinstance(valor, bool):
            problemas.append(f"{campo} has to be {regla['type']}")
        elif "enum" in regla and valor not in regla["enum"]:
            problemas.append(f"{campo} has to be one of {regla['enum']}")
    return problemas


def armar_contexto(mensajes, fijos, tope):
    grupos = []
    for numero, mensaje in enumerate(mensajes, 1):
        if mensaje["rol"] == "herramienta":
            grupos[-1].append(numero)
        else:
            grupos.append([numero])
    elegidos = set(fijos)

    def tomar(numeros):
        return [mensajes[numero - 1] for numero in sorted(numeros)]

    for grupo in reversed(grupos):
        con_este = elegidos | set(grupo)
        if contar(tomar(con_este)) > tope:
            break
        elegidos = con_este
    return tomar(elegidos)


def atender(modelo, pedido, tope):
    mensajes = [{"rol": "persona", "texto": pedido}]
    for vuelta in range(8):
        respuesta = modelo(armar_contexto(mensajes, [1], tope), CONTRATOS)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return mensajes
        problemas = validar(respuesta)
        if problemas:
            resultado = {"error": "; ".join(problemas) + ". Nothing was run."}
        else:
            resultado = FUNCIONES[respuesta["nombre"]](**respuesta["argumentos"])
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
    raise RuntimeError("eight turns without a final answer")
```

**To test yours,** save `CHARLA` and these lines below your program and run it. On each line, the left and the right have to be the same.<!-- con-niveles  If you did the essential version, delete the four lines on `armar_contexto`: you do not need `CHARLA`.-->

```python
BIEN = {"coche": "verde", "dia": 14, "personas": 10}

def pide(nombre, **argumentos):
    return {"tipo": "herramienta", "id": str(len(nombre) + len(argumentos)), "nombre": nombre, "argumentos": argumentos}

def numeros(contexto):
    return [CHARLA.index(m) + 1 for m in contexto]

# validar: 0 means “no problems”
print(len(validar(pide("ver_dia", dia=14))), 0)
print(len(validar(pide("anotar_paseo", **BIEN))), 0)
print(len(validar(pide("anotar_paseo", **BIEN, nota="they are bringing a baby"))), 0)
print(len(validar(pide("anotar_paseo", **{**BIEN, "personas": 20}))), 0)
print(len(validar(pide("anotar_paseo", **{**BIEN, "dia": 15}))), 0)
print(len(validar(pide("cancelar_paseo", paseo=1))) > 0, True)
print(len(validar(pide("anotar_paseo", **{**BIEN, "coche": "Verde"}))) > 0, True)
print(len(validar(pide("anotar_paseo", **{**BIEN, "dia": "14"}))) > 0, True)
print(len(validar(pide("anotar_paseo", **{**BIEN, "personas": True}))) > 0, True)
print(len(validar(pide("anotar_paseo", **BIEN, guarda="Ciro"))) > 0, True)
print(len(validar(pide("anotar_paseo", **BIEN, nota=7))) > 0, True)
print(len(validar(pide("anotar_paseo", coche="verde", personas="10", guarda="Ciro"))), 3)

# armar_contexto, with 1, 5 and 7 pinned
print(numeros(armar_contexto(CHARLA, [1, 5, 7], 108)), [1, 5, 7, 10, 11])
print(numeros(armar_contexto(CHARLA, [1, 5, 7], 114)), [1, 5, 7, 8, 9, 10, 11])
print(numeros(armar_contexto(CHARLA, [1, 5, 7], 113)), [1, 5, 7, 10, 11])
print(numeros(armar_contexto(CHARLA, [1], 1000)), list(range(1, 12)))

# atender: the messages, the calls to the model and the schedule
modelo = fake_model([pide("anotar_paseo", **{**BIEN, "dia": "14"}), pide("anotar_paseo", **BIEN), {"tipo": "respuesta", "texto": "Done."}])
mensajes = atender(modelo, "Book ten in the verde on the 14th.", 200)
print(len(mensajes), 6)
print(len(modelo.recibido), 3)
print("error" in mensajes[2]["resultado"], True)
print(mensajes[2]["id"] == mensajes[1]["id"], True)
print(mensajes[2] in modelo.recibido[1], True)
print(PASEOS, [{"coche": "verde", "dia": 14, "personas": 10, "nota": ""}])
```

**The pinned messages of `CHARLA`** are 1, 5 and 7:

- **1** says what is being asked for.
- **5** has the wheelchair. It has not been used yet and nobody repeats it.
- **7** changes the day and the number. Without it, the model reads “Saturday the 13th” and “16”.

With a cap of 108, what is left is **1, 5, 7, 10 and 11**: 89 words. Message 9 would fit on its own, but it is the result of 8, and the two together do not fit. Pinning 11 as well changes nothing.

**The tests do not look at the cut.** Give `atender` a script with nine requests and no answer: after eight calls to the model it has to end with your error.

**Objective 3 is “achieved”** if all the tests match, if it cuts at eight turns, if you chose those pinned messages with their reason and if your program runs nothing before validating.<!-- con-niveles  In the essential version, the pinned messages do not count.-->

## 4. What it said and what was done

| | Calls | Left in `PASEOS` | Is it true? |
| --- | --- | --- | --- |
| A | 3 | Verde, 20, 9 people | Yes. The first request had the day as text and was not run |
| B | 1 | Nothing | No. It never asked for the tool |
| C | 3 | Verde, 20, 15 people | No. It says azul: the azul had no room |
| D | 3 | Azul, 14, 6 people | One part. The ride is there; nobody told the conductor |

In C, the group will go looking for the wrong car even though the ride is booked properly. That is why you compare the sentence with the schedule, and not just whether “there is something booked”.

**Objective 4 is “achieved”** if the calls and the schedule match, and if you say which part of C and D is not true.

## What next

If <!-- con-niveles the objectives of your version--><!-- sin-niveles -->all four objectives<!-- /sin-niveles --> are “achieved”, choose one fact of each and check it: with that, the challenge is complete. If one is “not yet”, fix that part and compare again.

To see that you understood it, answer without looking: what would change in your program if a fourth car were added? And which fact would you pin if Renata went back to Saturday the 13th?

> **Source:** the programs, the scripts and the answers are our own. The programs on this page were run with Python 3.14 on December 26, 2026.
