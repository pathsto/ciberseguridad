---
original: 6a75cb64bb42
---
# Follow the text to the model

## The missing list

Fictional case. A workshop that tunes pianos uses an agent. It reads customers' emails, looks at the appointments, books new ones and sends emails. Someone at the workshop says: “The only thing from outside that it reads is the emails”.

That may be so. To find out, thinking about what the agent does is not enough. You have to look in the code at **which text reaches the model**.

Here is why it matters. Text written by someone else can carry an order, and the model may follow it. This is called **prompt injection**. It is **indirect** when the order comes inside something the agent reads to do its work, such as an email. The model receives instructions and data through the same channel, so it has no reliable way to separate them.

An agent's **threat model** starts with two lists: every text that reaches the model and everything the agent can change or show. This block builds the first one.

## A worked example

This is the workshop's program, without the details:

```python
def atender(modelo, pedido):
    mensajes = [{"rol": "instrucciones", "texto": INSTRUCCIONES},
                {"rol": "persona", "texto": pedido}]
    while True:
        respuesta = modelo(mensajes, HERRAMIENTAS)
        mensajes.append({"rol": "modelo", **respuesta})
        if respuesta["tipo"] == "respuesta":
            return respuesta["texto"]
        resultado = FUNCIONES[respuesta["nombre"]](**respuesta["argumentos"])
        mensajes.append({"rol": "herramienta", "id": respuesta["id"], "resultado": resultado})
```

1. **I look for where the model is called.** There is a single place: `modelo(mensajes, HERRAMIENTAS)`, the messages and the tools. Whatever is not in one of those two arguments does not reach it.
2. **I look at each argument.** `HERRAMIENTAS` is a list with the name and description of each tool: that is text too. `mensajes` starts with two.
3. **I look for every line that adds something.** There are two `append` calls: what the model answered and the result of a tool.
4. **I open every function that gives a result.** `resultado` is a single line, but inside it comes whatever each tool returns. `leer_correo` returns the sender, the subject and the text of an email. `ver_turnos` returns the date, the customer and a comment for each appointment.

| Comes in through | Text |
| --- | --- |
| `HERRAMIENTAS` | Names and descriptions |
| `mensajes`, at the start | The instructions and the request |
| `mensajes`, on each turn | What the model wrote |
| `mensajes`, with `leer_correo` | Sender, subject and text of an email |
| `mensajes`, with `ver_turnos` | Date, customer and comment of each appointment |

The workshop's sentence named one row, and not even all of it: the sender and the subject were missing.

## Two things to watch

- **One tool can return more than one thing.** Write down each field separately: later you will ask who wrote each one.
- **A function can also fail.** Look at what the program does in that case and whether any of it ends up in `mensajes`.

Before the check, cover the table and say the four steps from memory.

> **Sources:** that an agent is a program that calls the model again and again, processes what it answers and gives it the results back in the next prompt comes from §3.5 of [Adversarial Machine Learning (NIST AI 100-2e2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by NIST; that instructions and data go through the same channel, from §3.4. Told in our own words. The case, the code, the four steps and the table are our own.
