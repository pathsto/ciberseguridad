---
original: c0cca711d757
---
# What the hash doesn't look at

To compare with your sentence: a different hash says that the definition isn't the one that was approved. It doesn't say what changed, who changed it or whether it's bad. For that you have to read it. If it's fine, it's approved again and the new hash is stored.

Now the opposite case: the hash is the same.

## A restaurant menu

The definition is like a restaurant's menu. The hash warns you if one letter of the menu changes. It knows nothing about what happens in the kitchen.

The program that answers belongs to someone else. Whoever maintains it can change it and leave the definition as it was. (Some servers are installed on your own computer: there you're also running someone else's code. This class doesn't install any.) So:

| What happened | Does the definition's hash see it? |
| --- | --- |
| The text of a parameter changed | Yes |
| The program that answers changed | No |
| The program is the same, and today it answers with a false value | No |
| The server keeps what it's sent | No |

So two other limits are needed. Your program sets both, and they hold even if the server is good.

## One: which data is sent to it

Everything the model writes in the parameters reaches another company. The question is what the tool needs for its job, and nothing more.

`mareas` needs a beach. The school uses four. The program can hold the list of the four and send nothing that isn't there. A phone number in place of the beach doesn't go out, whoever put it there.

Telling the model “don't send personal data” isn't the same: it's one more instruction, and outside text can twist it.

## Two: how the answer is treated

The server wrote the answer. It's **outside text**, just like an email from a stranger, even if the tool is approved. It can carry an order.

- The program marks it as outside when it enters the conversation.
- While there's outside text, tools that change something don't run on their own: they wait for a person.
- Searching for suspicious phrases can help raise an alert. It doesn't prove that what's left is clean.

The approval doesn't carry over to the answer. A definition was approved; the answer arrives later and nobody has read it.

## What remains

With both limits, the server can still answer with a false time. No order is needed for that. You notice it by comparing with another source, when the value matters.

And the check has a cost: every improvement by the other company stops the tool until someone reads it.

## To decide

The school wants to add `traducir(texto, idioma)` (translate text into a language), from another company, to answer tourists. Before the check, write what could reach that company in `texto`, whether a list of allowed values is enough here and what you'd do with its answer.

## To take away

- A definition is outside text that the model reads. You look at all of it, including its name.
- You approve a version: you store the hash of the complete definition, with the keys in a fixed order, and compare each time.
- A different hash says that it changed, not that it's bad. The same hash says nothing about the program that answers.
- Separately, you limit which data is sent, and the answer is treated as outside text.

> **Sources:** that the hash detects changes in the definition and not in the program behind it is adapted from section 2, and that the answer from an approved server is still untrusted, that filtering phrases isn't enough and that actions are authorised in the program, from section 12 of the [MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The comparison with the menu, the case and the table are our own.
