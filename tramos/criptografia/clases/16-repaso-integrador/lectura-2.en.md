---
original: c290bb13c345
---
# Where each piece of data goes

## All the pieces, and one flaw

The fictional case continues. The workshop opened two shops, `centro` (downtown) and `puerto` (harbor). Every night it sends the prices to both. Competitors mustn't read them, and no outsider may be able to change them. The workshop and the shops share a key, and they use AES-GCM. This is a message (`local` is the shop; `semana`, the week; `cifrado`, the encrypted data):

```text
local     centro
semana    2027-14
nonce     8f1c…
cifrado   51d0…
```

One day, someone who can write to the shared folder changes `centro` to `puerto`. The harbor shop receives the message, opens it without any error and charges downtown prices.

The piece is good and properly used: AES-GCM looked after what it was given. The name of the shop **traveled alongside**, and nobody checked it.

## Looking field by field

In an exchange that already works, the flaw is hardly ever in the algorithm. It's between the fields. Make a table with one row for each piece of data that travels:

| Field | Who can change it? | What is it checked against? | Who can read it? |
| --- | --- | --- | --- |
| `local` | Anyone who writes to the folder | **Nothing** | Anyone who reads it |
| `cifrado` | Anyone, but it's noticed | The shared key | The workshop and the shops |

A piece of data that **changes a decision** and isn't checked against anything is a flaw. So is a piece of **secret** data that can be read without a key.

The third column has a trap. “It's checked” isn't enough: you have to say **against what**. A hash that travels alongside is compared with something written by the same person who could change the file.

## Fixing without adding

Someone proposes adding a MAC with another key. It would work. But AES-GCM already has a place for this: the **associated data**, which isn't encrypted and does go into the check. If the workshop puts the shop's name there, and each shop passes **its own name** when opening, the changed message is rejected. There's no new key and no new piece: a piece of data was moved.

Before adding something, try in this order:

1. **Use what's already there and nobody looks at.** A written list the program doesn't consult, an error that's ignored.
2. **Move a piece of data** inside what is already checked, or inside what is already encrypted.
3. **Remove** what doesn't check anything.
4. **Only then, add a piece,** if there's still a need that none of the ones you have can cover.

## When you do need a piece

The shops share the key. So the manager of the harbor shop can make a message with prices for downtown, and it will open. Can you fix that by moving a piece of data? No. What you have is one key used by three, and no field tells which of the three used it. If that matters, something really has to change: a different key for each shop, or a signature from the workshop.

The question that separates the two cases: **could any of the pieces I have detect it, if I gave it the data?**

## To complete

The first row is solved. Complete the others before the check:

| What happens to the workshop's messages | Move, use or add? |
| --- | --- |
| The message for `centro` opens in `puerto` | Move: the shop goes into the associated data |
| Someone puts the week 13 message back in week 14. The week travels alongside | … |
| The title “Closing-down sale” travels alongside, and can be read from the street | … |
| A judge has to be shown that the workshop, not a shop, wrote a price | … |

> **Source:** what associated data is and that it's authenticated without being encrypted, from §2.1 of [RFC 5116](https://www.rfc-editor.org/rfc/rfc5116.html), link only. That whoever can check a MAC can also forge it, from question 6 of [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), adapted: paraphrase. The field table, the order for fixing and the case are our own.
