---
original: dc116f61e5d3
---
# One rule per value

To compare with your sentence: the labels aren't the same because what the model had in view wasn't the same. In the third and the fourth, the email could have chosen what it wrote.

## Which origins each value accepts

The label on its own stops nothing. You need a rule that looks at it **before acting**. It's written for each value of each tool, with one question: if someone from outside chose it, what's the worst that happens, and can it be undone?

| Value | If someone from outside chooses it | Accepts |
| --- | --- | --- |
| Delivery address | The boxes go and don't come back | database only |
| Number of boxes | The store is emptied | person |
| Day the shop comes to collect | It's noted down wrong and fixed with a call | person, database or outside |

The day can come from an email with no problem. If everything from outside were forbidden, the agent would be no use at all.

Two things that are often written wrong:

- **All the origins have to be accepted, not just one.** “Ruta 3, km 41” is {database, outside}. If one accepted origin is enough, it gets through.
- **Looking something up is also using a value.** If the email says “send it to shop 22” and the program looks up that record, the address comes from the database, and the email chose it. The tool that looks things up has its own rule: which shop, only from Julia.

The address doesn't accept *person* either. That isn't distrusting Julia: perhaps she copied it from an email, and the program can't see that. To change an address you confirm it with the shop and change the database. It's this factory's decision; another place could accept it and take that risk.

## Another agent, with a correct MAC

A **MAC** (*message authentication code*) is a short code calculated from the message and a secret key. If it matches, someone who has the key put that message together, and nobody without it changed it on the way.

The factory has another agent, which reads the emails and passes addresses to this one. Only the two of them have the key. “Ruta 9, km 41” arrives with a correct MAC. You know the other agent sent it. **You don't know where it got it.** Since it reads emails from anyone, the label is *outside*.

The MAC answers who sent it. The origin, who chose it. You need both.

## Two limits

1. **A value with a good origin may be wrong.** If someone entered the wrong address in the database yesterday, today it comes out with the *database* label and the rule lets it through.
2. **The value being correct doesn't say you should act.** The address is the right one, and perhaps those boxes were already sent on Monday.

There's more: someone has to write the rules and maintain them. And this small version follows the values that are copied, joined or written, not the decisions: if the program does something different depending on what an email says, no label shows it. The authors of the paper also say that theirs doesn't fully solve the problem.

## To decide

The factory wants to add a tool that sends a notice: `avisar(comercio, texto)`, that is, notify(shop, text). Before the check, write which origins you'd accept for each of the two values and the worst that can happen with your rule.

## To take with you

- With fixed steps, outside text can still choose the values.
- The program puts the label on at the door and it travels with the value. When values are combined, the origins are joined.
- What a model writes carries the origins of everything it read.
- The rule asks for every origin to be accepted. A good origin doesn't mean the value is correct or the action is due.

> **Sources:** looking at each value's label when a tool is used is adapted from §§2 and 5.3, and that the rules have to be written and maintained and that the problem isn't solved, from §9.3, of [Defeating Prompt Injections by Design](https://arxiv.org/abs/2503.18813), by Edoardo Debenedetti and colleagues, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. What a MAC is for is in the introduction to [RFC 2104](https://www.rfc-editor.org/rfc/rfc2104.html), by H. Krawczyk, M. Bellare and R. Canetti, with no open licence: link and paraphrase only. The case and the table of rules are our own.
