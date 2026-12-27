---
original: 0776d48c7bb7
---
# What the attacker controls and what they know

## Two different questions

“An attacker” says nothing. To write a threat you need two answers, and each is given separately:

- **What do they control?** What they can change or send.
- **What do they know?** What they know about the inside of the model.

They often get mixed up. If the club published the weights, anyone **would know** how the model decides, but nobody from outside could **change** the one in use. The other way round, the member who uploads mislabelled photos controls examples and may know nothing about the model.

## What they can control

NIST names six capabilities. In simple words:

| Capability | At the club |
| --- | --- |
| Training data | Uploading photos for the next training |
| Labels | Choosing whether those photos say “common” or “rare” |
| Code | Changing the program that trains or a library it uses |
| The model | Changing the weights or replacing the file |
| The input, during use | Preparing the photo that is asked about |
| Queries | Asking many times and looking at the answers |

The same person can have several. A member has the data, their labels, the input and the queries. Someone off the street, only the last two.

## What they can know

- **Black box**: little or nothing. At most, they ask and look at what comes out.
- **White box**: everything. The data, how it is built and the weights.
- **Gray box**: something in between. For example, the weights but not the data.

More than the name, what matters is **which part** they know and **where they got it**. “Gray box” alone says nothing; “they have the weights because they are published, and they do not have the data” is useful.

Knowing little stops nobody. The member in the previous block did not need to know a single weight. And knowing a lot gives no permission to touch anything: it only helps to choose better what could already be sent.

## One to complete

We are still at the club, with the same card. Complete what is missing on paper, with a reason:

| Situation | Stage | What they control | What they know |
| --- | --- | --- | --- |
| A member uploads common photos with the label “rare” | Training | Data and labels | Almost nothing: that their photos are used |
| Someone off the street retouches the photo of a common stamp and tries several times, watching the confidence, until “rare” comes out | Use | …? | …? |
| The person who maintains the page puts another file in place of the one that was trained | …? | The model | …? |

The second is called **evasion**: the model does not change; what it is asked does. For the third, ask yourself at which point of the drawing they act.

Keep your answers: you will compare them in the first explanation of the check.

> **Sources:** the six capabilities come from §2.1.3 of [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), by NIST, and the three boxes, from §2.1.4. Told in our own words. Evasion is also in §2.2 of [Guide 11](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf) by AESIA, in Spanish, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). The case and the tables are our own.
