---
original: e3d1fcf139b5
---
# With which key: the list is kept apart

## It passes, with whose key?

“The signature passes” is half a sentence. What’s missing is **with which public key**. Anyone can create a key pair in a second and sign whatever they like. That signature passes, with the public key of whoever made it.

That’s why the agent needs to know in advance which keys it accepts. It has a **list of allowed keys**:

| Name | Public key |
| --- | --- |
| `irene` | `4f0c…` |
| `bruno` | `a91e…` |

The private key is protected so that nobody **reads** it. The list is protected so that nobody **changes** it: it can be public, but whoever adds a row can give orders. It has to reach the agent by a different route from the one the orders use, and it can’t be somewhere that the people sending them can write.

## A solved case: the key comes in the message

This message arrives:

```text
texto     Abrir la compuerta 3 durante 40 minutos
clave     irene
firma     81d2…
publica   c77b…
```

(`texto` is the text, `clave` the name of the key, `firma` the signature and `publica` the public key.) It brings along the public key to verify it with. What do we do?

1. **Does it pass with the key it brings?** Yes. But that only says that whoever put the message together had the private key for `c77b…`. It doesn’t say whose it is.
2. **Is it the key the list has for `irene`?** No: the one on the list is `4f0c…`.
3. **Does it pass with the one on the list?** No. **It’s rejected.**

The name `irene` was also written by whoever put the message together. It’s a hint for looking in the list, not proof.

A message bringing a key doesn’t make it false. There are systems that send it inside and then check, by some other means, whose it is. The mistake is using it just because it came along.

## Signed for something else

Irene also signs **drills**: test orders for a program that draws the canal on a screen and moves no water. The text is identical to that of a real order. If someone copies a signed drill and sends it to the agent, what happens? The bytes are the ones Irene signed, and the key is on the list.

To keep the uses apart, ML-DSA accepts one more piece of data, the **context** (`context` in the library): a short label that says what the signature is for.

| When signing | When verifying | Result |
| --- | --- | --- |
| `riego/orden/v1` | `riego/orden/v1` | Passes |
| `riego/simulacro/v1` | `riego/orden/v1` | Doesn’t pass |

(`orden` is an order and `simulacro`, a drill.) The agent always verifies with the label for orders, the one written in its program. It doesn’t use whatever the message says. Another way to keep the uses apart is to have one key for each.

## What a “doesn’t pass” doesn’t tell you

The library answers the same if the text changed, if it was signed with another key or if it was for another use. A “doesn’t pass” is enough to reject. It isn’t enough to accuse someone or to say there was an attack: it may be a program that changed a space along the way.

## To complete

The agent accepts only `irene` and `bruno`, for orders. The first row is solved. Complete the others:

| Claims to be from | Signed with the private key of | For | Does it pass? Why? |
| --- | --- | --- | --- |
| `irene` | Irene | Order | Passes: it’s the key on the list for that name, and the use matches |
| `bruno` | Bruno | Drill | … |
| `irene` | Bruno | Order | … |
| `carla` | Carla | Order | … |

> **Source:** that a key that comes with the record isn’t to be trusted just because it verifies it, and that the allowed keys are configured separately, from question 6 of [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), adapted: trimmed, with our own case. What the context is for, from “Context-based Signing & Verification” in the [cryptography](https://cryptography.io/en/stable/hazmat/primitives/asymmetric/mldsa/) documentation, which is only linked. The case and the tables are our own; the keys are made up and trimmed.
