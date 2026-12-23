---
original: 670bceb990e4
---
# What must not be written down

## A log gets read a lot

A log is kept for quite a while, it gets copied and it's opened by people who weren't in the conversation. If there is a password inside, all those people have it.

The OWASP guide lists what usually doesn't go straight into a log: passwords, access tokens (codes that work as a key), card details and sensitive personal data, among others. About some others, such as a name or a phone number, it says they may need to be treated in a special way before being recorded. It suggests removing them, masking them or encrypting them, among other options.

## A worked case

At the help desk, the model asks for this notice (“We're going to update E-2. Temporary PIN: 4071.”):

```python
{"area": "Administración", "texto": "Vamos a actualizar E-2. PIN provisorio: 4071."}
```

The `area` helps to reconstruct the run and isn't confidential. The `texto` is written by the model and can hold anything; today it holds a PIN. This is what goes into the log (`[tapado]` means masked):

```python
{"area": "Administración", "texto": "[tapado]"}
```

- **The name of the field stays.** You know there was a text.
- **A copy is masked.** The tool receives the original: otherwise, Administración would receive a notice saying “[tapado]”.

It has a cost. With this log you know that a notice went out and to which area, and not what it said. That is in the notices table, which fewer people should be able to read.

## Which list to write

There are two ways of telling the program what to mask:

| | List of what gets masked | List of what gets copied |
| --- | --- | --- |
| Example | `texto`, `contacto` | `equipo`, `area`, `accion`, `tarea` |
| A new field turns up, `clave` (password) | It's copied, until someone notices | It's masked, until someone adds it |
| The mistake is noticed because | Someone finds a password in the log | A fact that was needed is missing |

In the practice we use the second. Both slips are possible, but one is fixed by adding a name, and the other leaves a password in files that have already been copied.

The list looks at the **name** of the field, not at what is inside. If the model writes a PIN in `accion`, which is allowed, the PIN gets recorded. It helps if each field accepts few values.

For the same reason, the log doesn't copy the person's request or the final message: they are free text. They are kept elsewhere, with the conversation.

## A case to complete

Fictional case. The agent of a travelers' hostel opens each guest's locker. The tool is `abrir_casillero(numero, codigo)` and it returns `{"abierto": true, "huesped": "..."}`: whether it opened, and the guest. Complete the last two rows:

| Field | Is it copied? | Why |
| --- | --- | --- |
| `numero` | Yes | It says which one was opened, and on its own it isn't enough to open it |
| `abierto` | Yes | It's the result |
| `codigo` | ______ | ______ |
| `huesped` | ______ | ______ |

Also write down what that log won't be able to answer later, and where you would have to look for it.

> **Source:** what doesn't go straight into a log, what may need special treatment and the ways of treating it adapt “Data to exclude”, from [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: partial translation and summary. The comparison of the two lists and the cases are our own.
