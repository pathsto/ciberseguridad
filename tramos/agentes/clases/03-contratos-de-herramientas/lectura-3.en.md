---
original: 801a95f6e0db
---
# Three ways of being wrong

The rows of the previous table: with 10 days, the value isn’t on the list (question 6); with `"318"`, `prestamo` isn’t a whole number (5); with `dia`, `dias` is missing (3) and `dia` is extra (4). Loan 99999 passes: there is no problem of shape.

## The shape, the data and what was wanted

A request can fail in three different places:

| What’s wrong | An example from the library | Who can see it |
| --- | --- | --- |
| **The shape** | `dias` is missing | The validator, with the contract in hand |
| **The data** | There is no loan 99999, or it’s already overdue | The tool, which looks at the database |
| **The intention** | Loan 318 was renewed and the person meant 381 | Nobody, if they only look at the request |

The validator doesn’t open the database. `99999` is a whole number, and with that the shape is fine. Would it be a good idea to write the list of existing loans in the contract? No: it changes every day, and the contract would go out of date. What changes is looked up by the tool at the moment it acts.

The third row is the most uncomfortable. The request is well formed, the loan exists and the tool answers that it did it. To notice, you have to go back to what the person asked for and compare it with what was actually done.

## An error you can work with

When the tool can’t do the job, it answers with an error. Compare these two:

```text
Error 14.
```

```text
Loan 318 was due on 2 May: it can’t be renewed. The date didn’t change. Return the book or ask for an extension at the counter.
```

The second says three things: **what happened**, **how everything was left** and **what can be done**. The first gives no clue for the next request.

What can be done isn’t always “try another value”. If the number doesn’t exist, choosing the most similar one would mean renewing someone else’s loan. In that case, whoever made the request knows what’s missing, and the message can say to ask them.

The error goes back to the model like any result: it’s another message, with the request’s `id`. The program doesn’t crash. Nor does it count it as done.

## MCP’s two paths

The MCP specification separates errors into two groups:

- **Protocol errors:** the request itself is badly put together, or the tool doesn’t exist. A model is less likely to be able to correct them.
- **Tool execution errors:** a value out of range, a date in another format, a rule that isn’t met. They come back as a result, marked `isError`, and are shown to the model so that it can correct.

Notice that the division isn’t the same as in the table above. A value that doesn’t pass the check and an overdue loan take the same path, because both can be corrected. In our program there’s only one path, and every rejection goes back to the model.

## What a contract doesn’t do

A contract is a promise written by someone. If `cambia` says “Nothing. It only reads” and the code deletes a row, the row is deleted. MCP says the same about its annotations: if the tool belongs to someone you don’t trust, they aren’t reliable information.

To know what a tool changes you have to read its code or look at the database before and after. To limit what it can change, you have to give it fewer permissions.

## To take away

- A contract says what the tool takes, what it changes and how it reports a failure.
- In JSON Schema, missing fields and extra ones are accepted until you write otherwise.
- The validator looks at the shape before running; the tool looks at the data.
- A good error says what happened, how everything was left and how to go on.
- A request that is valid and carried out may not be what the person wanted.

> **Sources:** the two groups of errors, from “Error Handling”, and the warning about annotations, from “Tool”, in the [MCP specification, version 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/server/tools). The idea that an error should say how to improve the request, from [Writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents), by Anthropic. Both are only linked. The table, the case and the messages are our own.
