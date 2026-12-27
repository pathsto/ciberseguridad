---
original: 6d163921f8e5
---
# What to answer, to whom and how many times

## Start with what each person does

If every detail helps to copy, the first question is not about security: **what does this person do with the answer?** At the windmill club:

| Who | What they do with the answer | What they need |
| --- | --- | --- |
| Whoever visits and looks at the page | Finds out whether they will see the sails turn today | “Brake” or “turn” |
| Whoever is on duty, with four windmills and two hands | Chooses which to brake first | An order, or a score that does not tie |
| Whoever maintains the model | Compares the new version with the previous one | The full score, on their computer, where the file already is |

The outside page answers with the category. The order stays on the club's screen. The full score does not even go through the page. Nobody lost anything they used.

The opposite is a mistake too. If the person on duty sees only the category and all four windmills say “brake”, they do not know where to start. **Taking detail away has a cost when someone was using it.**

## A limit per account

The other measure is a **rate limit**: each account can make up to so many queries a month. It slows down whoever asks a lot, without looking at why they ask. It also cuts off people who had good reasons: a fair with twenty windmills in one weekend, or someone going through a whole year of records.

And it is counted **per account**. In the previous reading it took six queries to find the threshold. With a limit of two per account:

| Account | Queries |
| --- | --- |
| A | 32 and 16 |
| B | 24 and 20 |
| C | 18 and 17 |

Three accounts, six answers, the same table. The model does not care who asked. A single account can do it too: two this month, two the next and two the one after.

So the limit does not change **how much** each answer teaches. It changes **how many accounts or how many months** it takes. That is worth something if opening an account costs something and if someone is watching in the meantime.

## What you add to it

- **Making accounts cost something to open:** checking who opens it, or that they belong to a known group.
- **A cap for all of them together,** as well as each one's. It can also leave people who did nothing without the service.
- **Looking at the whole.** Many new accounts, or questions that cover all the possible values evenly, are a reason to ask. They are not proof: someone may be going through their storeroom.
- **An exception on request.** Whoever needs more says so, and their limit is raised.

None of them guarantees that there are no copies. OWASP puts it this way: if the model can be used intensively, protecting it against extraction is usually hard.

## Before defending, is there anything to lose?

If the weights are published, copying takes nothing from anyone: they can already be downloaded. If the copy harms nobody, a limit is only a nuisance. The defense is justified with the threat table from class 1: what is lost, and who can do it.

## How to write the result

| Sentence | Does it hold up? |
| --- | --- |
| “With only the category, it cannot be copied” | No. The threshold was found with six queries |
| “The limit of two per account stops the copy” | No. Three accounts are enough |
| “Taking the score away was useless” | No. With the score two queries were enough, and now it takes six |
| “With the score, two queries; with the category, six. At two per account that is three accounts or three months. We tried a single way of copying” | Yes |

The last one says **what was measured, with which way of copying and what is still possible**. Someone else may find a better way: the number you measured is not a minimum.

## Now you decide

No help. The salt works is going to open its model to other salt works. Someone proposes: “Let's show the probability with one decimal and allow 50 queries per account. That way it is protected”. The other salt works only cover or leave the piles. Opening an account asks for an email address and nothing else. Write what you would change and which sentence you would put in place of “it is protected”. You will compare them in the check.

## To take away

- Whoever can ask can collect answers and build a copy, without touching the file.
- Less detail makes the copy more expensive and does not prevent it. A copy is measured with new cases, against knowing nothing and with several sets of questions.
- Each person gets what they use. The rest only helps whoever is copying.
- A limit per account also cuts off legitimate uses, and sharing out the queries gets round it. It adds time and cost, not a guarantee.

> **Sources:** giving the least precision that is enough for the task, limiting per account and in total, that multiple accounts get round the limit, making accounts more expensive to open and that queries covering all the values can be a sign of copying and also legitimate use come from “OBSCURE CONFIDENCE”, “RATE LIMIT”, “MODEL ACCESS CONTROL”, “UNWANTED INPUT SERIES HANDLING” and §2.4 of the [AI Exchange](https://owaspai.org/docs/2_threats_through_use/), by OWASP, [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/). Controlling the information the system returns and the sources with too many queries, from §4.4.1 of [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), by AESIA, in Spanish, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That the answer has to remain useful, from §7 of [Stealing Machine Learning Models via Prediction APIs](https://arxiv.org/abs/1609.02943), link only. Changes: summary in our own words and our own cases.
