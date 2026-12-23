---
original: 7c2a53b206ae
---
# Valid doesn’t mean still in force

To compare with your table from reading 2: none of the three pass. Bruno’s was a drill. The one that says `irene` was signed by Bruno, and it doesn’t pass with Irene’s key. `carla` isn’t on the list.

## The same order, again

On Monday Irene signs “Open gate 3 for 40 minutes” and the agent carries it out. On Tuesday, someone who had copied the message sends it again. Nothing changed: same text, same signature, same key. **It passes.** If the agent looks only at the signature, it floods a field.

This is called a **replay**. A signature isn’t used up when you use it, and it doesn’t notice that time has gone by. Nor does it stop passing because Irene changes her mind. What’s needed to notice has to be **inside what’s signed**, and the agent has to look at it:

| Data inside the order | What the agent looks at | What it stops |
| --- | --- | --- |
| A number that isn’t repeated | Whether it has already accepted it | The same order, twice |
| Until when it’s good | Its own clock | An old order that was never carried out |
| Who it’s for | Its own name | Another agent’s order |

If this data travelled next to the text, unsigned, whoever copies the message would change it.

The full order looks like this:

```text
{"orden": 41, "para": "riego-norte", "accion": "abrir", "compuerta": 3, "minutos": 40, "vence": "2026-12-10 12:00"}
```

(In order: order number, who it’s for, action, gate, minutes and when it expires. `abrir` is “open”.)

## Remember the number, not the signature

It seems simpler to save the signatures already seen and reject any that comes back. But ML-DSA, used as it comes, mixes a random value into every signature. If Irene signs the same order twice, two different signatures come out, and both pass. All it takes is for her to press “send” again because she saw no reply. What identifies the order is its number.

That memory has to survive a restart. If the agent loses it, an order that hasn’t expired yet looks new again.

## The order of the questions

1. Does the signature pass, with the key on the list and for this use?
2. Is it for me?
3. Is it still in force?
4. Is this the first time I see this number?

The signature goes first because, until it’s verified, anyone could have written the text. An agent that notes the number down **before** lets a stranger send a false order with number 42 and get the real 42 rejected.

## What was signed and nothing more

Those bytes were approved. If the order says “gate 3”, Irene approved that number. Which one gate 3 is comes from a table that’s somewhere else and that the signature doesn’t cover.

With everything in order, the instruction may still be bad. An order for 400 minutes signed by Irene passes all four questions. If there’s a reasonable maximum, that’s another check, and the program sets it.

It works the other way round too. The agent can sign its own record: “I opened gate 3 at 10:05”. That signature says that the agent’s key stated it. It doesn’t say that the gate opened.

## To decide without help

Fictional case. In a theatre scenery warehouse, an agent moves the hoists with orders signed by the stage manager. The orders carry a number and an addressee. They carry no expiry. The agent saves the numbers it has already carried out and doesn’t lose them.

On Friday the network went down and an order didn’t arrive. The stage manager moved the scenery by hand. On Monday the network comes back and Friday’s order arrives for the first time.

Before the check questions, write down what the agent will do, why, and what you’d change. The reading doesn’t solve it.

## To take with you

- A passing signature ties together some bytes, a key and a use. It doesn’t say that the order is right or that it’s still in force.
- The key comes from a list that’s kept apart, not from the message.
- Number, expiry and addressee go inside what’s signed, and someone has to look at them.
- Whoever verifies a signature can’t forge it. Whoever verifies a MAC can.

> **Source:** that ML-DSA by default uses a fresh random value in every signature, from §3.4 of [FIPS 204](https://nvlpubs.nist.gov/nistpubs/fips/nist.fips.204.pdf), by NIST, public domain in the United States. That it often matters to know when something was signed, from §4.2.3 of [SP 800-175B Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-175Br1.pdf), by Elaine Barker, NIST, public domain in the United States. That a signed record doesn’t prove that the action happened, and that you have to check separately which execution it refers to, from [Verifying Third-Party Agent Execution Evidence](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes in all three: paraphrased. The cases and the order of the four questions are our own.
