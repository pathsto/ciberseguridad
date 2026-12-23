---
original: 04cd8eae5aee
---
# The table before the program

To compare with your table from reading 2. The week is solved by **moving** it into the associated data, with each shop passing the week it expects. The title, by **moving** it inside what is encrypted. The judge calls for **adding**: with a shared key, any of the three could have written it. It takes a signature.

## What gets written first

Your project ends with a test table. If you fill it in after running the program, you copy what it did, right or wrong. Written first, it says what the program **has to** do, and the program is compared with it.

Each row has four pieces of data:

| Data | Question |
| --- | --- |
| **Control** | Which good case, almost identical, is accepted? |
| **One change** | What is the only difference? |
| **Result** | Accept or reject? |
| **Reason** | If it rejects, which check has to stop it? |

The reason matters. If you expected “expired” and get “signature,” there was a rejection and your test didn't look at the expiry. Maybe the program doesn't even check it.

## Three results

When you compare, you can get:

- **Same:** same result and same reason.
- **Rejects for another reason:** not necessarily a flaw. Look for the cause. Either the test changed two things, or the program looks in another order, or your prediction was wrong.
- **Different:** it accepts what it had to reject, or the other way round. There's something to fix here: the program or the table.

If you correct the table, write down why. Changing it so it matches, without a reason, is copying again.

## A worked case

The neon workshop sends an agent, a program that does tasks on its own, orders to light a kiln. They're signed. The “yesterday's order” row:

1. **Control:** today's order, which is accepted.
2. **One change:** the expiry date, yesterday. It's signed **again**, with the good key.
3. **Result and reason:** rejects, because it's expired.

Why sign it again? If someone takes today's order and changes the date by hand, the signature rejects it, and you learn nothing about the expiry. That's **another** case, and it goes in the table too: “the expired order, with the date changed along the way.” You expect a rejection because of the signature.

## A retired key does two jobs

The workshop changes the key it signs with. What happens to the old public key? It depends on what it's used for:

- **To accept new orders:** it's removed from the list. An order signed with it is rejected.
- **To check old documents:** it's kept apart, with the dates when it was valid. NIST provides for this: the public key can go on being used to check after the private one has stopped signing.

If the key was exposed, the second use gets complicated. Whoever copied it can sign something today dated last year. You need other proof that the document already existed, such as a record that person couldn't touch.

## What the table doesn't cover

The table says how the program behaves in those rows. It doesn't test the ones you didn't write. And there are things no row can fix:

- **Whoever has the key is in charge.** If someone controls the computer that signs, their signatures are good.
- **Whoever can write can delete.** Cryptography shows that something changed. It doesn't bring it back or warn, by itself, that it's missing.
- **Authentic doesn't mean correct.** An absurd order with a good signature passes.
- **The algorithm has a date.** What's enough today is written in an inventory, with the day it will be looked at again.

Writing this down isn't admitting failure. It tells whoever uses your channel what they have to look after in some other way.

## Decide without help

Fictional case. A sundial museum sends an agent, every morning, the opening hours. They aren't secret: they're posted on the door. They're signed, with the date and recipient inside what is signed. The agent checks all three. Someone proposes encrypting them with HPKE “to complete the security.”

Before the check, write what you answer, which question from reading 1 decides it and which two things would still be uncovered with the encryption and without it.

## To take with you

- First, what has to be true and against whom. Then, the piece.
- Data that changes a decision is checked against something that whoever changed it couldn't touch.
- Before adding a piece: use what nobody looks at, move the data and remove what's redundant.
- The table is written before running it, with the reason for each rejection. What it doesn't cover gets written down too.

> **Source:** that the public verification key can be used for longer than the private one, from §5.3.4 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker, NIST, public domain in the United States. That a signature says who stated something and not that it's true, and that a record someone can't rewrite on their own helps to corroborate it, from [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: paraphrase. The case, the table and the three results are our own.
