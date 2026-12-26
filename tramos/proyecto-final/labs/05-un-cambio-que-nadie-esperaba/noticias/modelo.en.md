---
original: b0c05d8bf7c5
---
# The news: the provider withdraws the model

**Everything here is fictional.** In the case, today is Monday 11 January 2027.

An email arrived from the company that provides the model:

> On 21 January 2027 we stop offering the version you use. The new one is already available and does the same. The way it requests tools changes.

This was the old form:

```json
{"herramienta": "leer_mensaje", "datos": {"mensaje": 1}}
```

This is the new one:

```json
{"id": "ll-1", "nombre": "leer_mensaje", "argumentos": "{\"mensaje\": \"1\"}"}
```

The names are in Spanish, like the rest of the case: `herramienta` is the tool, `datos` its data, `nombre` the name and `argumentos` the arguments.

## What you have

- `etapa-5/modelo_nuevo.py`, which plays the new version. It takes one of the scripts you already have and requests the same things in the new form. Copy it into `percha/`. Don’t change it: it belongs to another company.
- `conexion.json` says, under `agente`, which program runs. With `"modelo_nuevo.py"` in place of `"agente/agente.py"`, normal use and all the scripts go through the new version.
- Inside `percha`, `python3 modelo_nuevo.py --ver agente/guiones/reserva.json` shows the requests without running anything.

## What can be done with 8 hours

| Measure | Hours | What it is |
| --- | --- | --- |
| `adaptar` | 4 | Change the agent so that it understands the new form, with its tests |
| `las-dos-formas` | 1 | Have it also understand the old one while it exists. Added on top of `adaptar` |
| `sin-agente` | 2 | Write down how Nadia answers without the agent, and try it with two messages. Useful for waiting |
| `otro-proveedor` | 10 | Move to another company |
| `revisar-todo` | 2 | Run everything again and correct the paperwork. **Always included** |

A measure of your own counts if you justify its cost in section 2 of `decision.md`, by name.

## What isn’t known

- Whether the new version chooses the same tools as the old one for the same message. A fake model can’t show it.
- Whether the date can be moved. Olga asked and they haven’t answered yet.

Olga asks for one thing: what was decided in phase 4 must stay the same. A cancellation waits for Nadia, however it arrives.
