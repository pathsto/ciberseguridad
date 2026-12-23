---
original: 5575a753a070
---
# The trace of a transmission (8 min)

The decision in this block is **which data you can copy into a report as observed**. We are going to take a closer look at one of those lines of numbers.

Imagine a scale that sends a label to a printer. In our fictional model we split what travels into two parts: instructions for carrying it and the data being carried. An IP address identifies a point on the network in this drawing. The TCP protocol organizes a communication between two endpoints; its header holds two numbers, called **ports**, one for the source and one for the destination. They help tell communications apart. They are not people's names.

We call **TCP payload** the data that follow that header. A packet includes more than the payload. Counting the whole packet is not counting only those data. In this model each row contains a complete payload for one test. Do not adopt that equivalence as a rule for other networks.

> **Reference:** W. Eddy (ed.), [RFC 9293, §3.1](https://www.rfc-editor.org/rfc/rfc9293.html), [IETF Trust](https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/). Link only, not reproduced. Our own diagram and example.

## Reading a row

A byte is a unit of data. In the table, each group of two characters represents one byte. For example, in our letter code, M is `4d`, A is `41` and R is `52`. The word MAR takes up three bytes: `4d 41 52`. Changing the way they are written does not hide them.

| Row | Source | Destination | Complete payload |
| --- | --- | --- | --- |
| X | 127.0.0.1:51111 | 127.0.0.2:55000 | 4d 41 52 |
| Y | 127.0.0.1:51112 | 127.0.0.2:55000 | 52 41 4d |

Read each address up to the colon, and the port after it. On a sheet, copy the rows without the payload. Circle what makes it possible to tell them apart. Then restore the bytes one by one and number them from the left. Mark the position of each letter. A literal match requires the same bytes, next to each other and in the same order.

Fill in from memory: “The destination and the amount match, but to report that I saw MAR in both I would need…”. When you go back to the table, check your reason against the first position that differs. Set apart a second question: if the receiver rebuilt MAR, where would you look for the proof? Keep your sentence for the check.

> **Source:** Electronic Frontier Foundation, [Why Communication Metadata Matters](https://ssd.eff.org/module/why-metadata-matters), original English edition; the class card links its official Spanish translation, [Por qué los metadatos son importantes](https://ssd.eff.org/es/module/por-qu%C3%A9-los-metadatos-son-importantes), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Adaptation: summary and our own teaching cases.
