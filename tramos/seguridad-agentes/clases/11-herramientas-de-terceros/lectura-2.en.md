---
original: 5858ac83ccf9
---
# What you approve is a version

## The list arrives again

The diving school found another `mareas` tool, from another server. They read all of it one Tuesday and approved it. On Thursday, the agent asks for the list again, and the server answers again.

Is it the same one? The name is. The rest has to be looked at: the server can change the definition whenever it wants. MCP even has a notification to say that the list changed. It's almost always an improvement. When someone uses that change to turn harmful a tool that already had permission, it's called a ***rug pull***.

Tuesday's approval is valid for **what was read on Tuesday**.

## What gets stored

Nobody reads everything every day. You store a hash of what was approved and compare.

A **hash** is a short text, of fixed length, calculated from another text. If the text changes, even by a comma, the hash changes; and with a function such as SHA-256 there's no known practical way to find two different texts with the same hash.

The check looks like this:

| When | What the program does |
| --- | --- |
| On approval | Calculates the definition's hash and stores it with the server's name and the tool's name |
| Each time the list arrives | Calculates the hash of what arrived and compares it |
| If it's the same | The tool is offered to the model |
| If it's different, or was never approved | It isn't offered, and someone reads it |

The server's name is the one you gave it when you connected it, not the one it says it has: two servers can introduce themselves with the same name.

## Two details that break it

**The order of the keys.** These two lines say the same thing in JSON:

```json
{"name": "mareas", "description": "Says what time the water rises and falls."}
{"description": "Says what time the water rises and falls.", "name": "mareas"}
```

As texts they're different, so their hashes are too. The check would stop the tool for no reason. That's why, before calculating, the program always writes the keys in the same order. Also the ones inside another key. In Python, `json.dumps(definicion, sort_keys=True)` does that.

Lists are another matter: `["playa", "dia"]` and `["dia", "playa"]` aren't reordered, and the hash changes.

**Which part is stored.** The description looks like the important part, because it's what people read. But the model also reads the parameters, and some programs look at the annotations to decide whether to ask a person. If the hash covers only the description, the rest can change without anyone noticing. It's calculated over **the complete definition**.

## What a different hash says

On Friday the hash doesn't match. At the school, one person says “we've been attacked” and another says “they must have fixed a typo”. Both are getting ahead of themselves.

A different hash says that ______. It doesn't say ______.

Complete the sentence on your sheet. You'll compare it at the start of the next reading.

> **Sources:** the *rug pull*, storing the hash of the complete definition and reviewing again when it changes are adapted from “Key Risks” and section 2 of the [MCP Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/MCP_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The notification that the list changed and the fact that the name a server declares can be repeated are in “List Changed Notification” and “Tool Names” in the [MCP specification](https://modelcontextprotocol.io/specification/2026-07-28/server/tools); link only. What a hash is comes from NIST's definitions of [hash function](https://csrc.nist.gov/glossary/term/hash_function), public domain in the United States. `sort_keys` is in the [Python documentation](https://docs.python.org/3/library/json.html); link only. The case and the table are our own.
