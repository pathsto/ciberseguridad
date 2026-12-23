---
original: 6e66579f4b98
---
# What has to be known before asking

## The loop, in two sentences

In an agent, the model runs nothing: it writes which **tool** it wants to use and with what data. The program around it, the *harness*, reads that request, decides whether to run it and gives back the result.

A tool is a function in the program: looking up a book, recording a loan, sending an email. The model doesn’t see that function’s code. It sees what the program tells it about the function, and uses that to choose which one to ask for and what data to put in.

Here we call what is said about a tool its **contract**.

## A contract that falls short

Fictional case. A neighbourhood library is trying out an assistant. One of its tools is described like this:

```text
renovar: Renews.
```

With this, the model has to guess. Does it renew a card or a loan? What has to be sent, the title or a number? For how many days? What happens if someone else is waiting for the book?

A useful contract answers three questions:

1. **What does it take?** Each piece of data with its name, its type and whether it’s required.
2. **What does it change?** Nothing, something that can be corrected or something that can’t be undone.
3. **How does it report a failure?** In which cases it doesn’t do the job and how things are left.

## The worked case

The same contract, written in full:

```json
{
  "nombre": "renovar_prestamo",
  "descripcion": "Extends a loan that isn’t overdue yet. Not for lending a new book.",
  "cambia": "Moves the return date of that loan. It doesn’t notify anyone.",
  "si_falla": "If the loan is overdue or someone is waiting for the book, it answers with an error and the date stays the same.",
  "argumentos": {
    "type": "object",
    "properties": {
      "prestamo": { "type": "integer", "description": "The loan number. For example, 318." },
      "dias": { "type": "integer", "enum": [7, 14], "description": "How many more days." }
    },
    "required": ["prestamo", "dias"],
    "additionalProperties": false
  }
}
```

The names are in Spanish, as in the lab: `nombre` is “name”, `descripcion` is “description”, `cambia` is “changes”, `si_falla` is “if it fails” and `argumentos` is “arguments”. `renovar_prestamo` is “renew loan”, `prestamo` is “loan” and `dias` is “days”.

It’s in **JSON**, a text format for storing data. Braces make an **object**: pairs of a name and a value, like a Python dictionary. Square brackets make a list. Names always go in double quotes, and `true` and `false`, in lower case with no quotes.

Step by step:

- **The name** says the action and what it’s done to. `renovar_prestamo` can’t be confused with renewing a card.
- **The description** says what it’s for and also what it isn’t for. It’s written as if for someone starting work at the library today.
- **`cambia`** names what ends up different. Whoever reads the contract knows no notice went out.
- **`si_falla`** says when it doesn’t do the job and how everything is left. Without the last part, nobody knows whether the date was half moved.
- **`argumentos`** is the part a program can check.

## The rules that get checked

What’s inside `argumentos` uses **JSON Schema**, a vocabulary for writing which data is accepted. That’s where the English words come from. Five are enough:

| Word | What it says |
| --- | --- |
| `type` | The type of the value. `string` is a text and `integer`, a whole number |
| `properties` | The known fields, each with its rules |
| `required` | The fields that can’t be missing |
| `enum` | The list of the only valid values |
| `additionalProperties` | With `false`, fields that aren’t in `properties` aren’t accepted |

`description` is also part of JSON Schema, but it checks nothing: it’s an explanation. If the rule is only there, no program enforces it.

There’s something easy to miss. In JSON Schema, unless you say otherwise, **a missing field is accepted and so is an extra one**. Naming a field in `properties` doesn’t make it required: that’s what `required` is for. And for an unknown field to be rejected, you have to write `"additionalProperties": false`.

## The names change, the questions don’t

There’s an open protocol for offering tools to a model, **MCP** (*Model Context Protocol*). In its specification, the fields are called `name`, `description` and `inputSchema`. It has no field for saying what changes and none for the errors to expect: that’s written in the description, and some optional annotations can give a hint. In this class we keep them apart in `cambia` and `si_falla` so as not to forget them.

> **Sources:** what a tool definition contains, from “Tool” in the [MCP specification, version 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). What happens with missing and extra fields, from “Properties”, “Required Properties” and “Additional Properties” in [Understanding JSON Schema](https://json-schema.org/understanding-json-schema/reference/object). The idea of describing the tool as you would to someone who has just arrived, from [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents), by Anthropic. All three are only linked. The case, the contract and the names `cambia` and `si_falla` are our own.
