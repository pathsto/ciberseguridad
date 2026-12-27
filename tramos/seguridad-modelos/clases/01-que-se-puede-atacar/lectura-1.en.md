---
original: 9b09ebc65669
---
# The path of a model

## A model can be tampered with in several places

Fictional case. A stamp collectors' club has a model that looks at a photo of a stamp and says “common” or “rare”. Someone at the club says: “It runs on a server with a password, so nobody can touch it”.

The password protects a single place. A model is made from examples: during **training**, a program goes through them and adjusts numbers, the **weights**. The weights are stored in a file. Later, another program loads that file and answers. Whoever changes the examples changes what the model learns, without getting into the server.

The **threat model** of a model is a table that says what has to be protected, where it can be tampered with, by whom and with what harm. Mind the word: here “model” means two things. One is the program that classifies stamps; the other, the description of what can go wrong.

## Three stages

To organise the table, this class uses three stages:

| Stage | What is there | What can be tampered with |
| --- | --- | --- |
| **Training** | The examples, their labels and the program that trains | What the model learns |
| **Storage** | The file with the weights, from the end of training until it is loaded | Which model is used |
| **Use** | The questions that come in and the answers that go out | What it answers at that moment |

NIST, the standards institute of the United States, uses two: training and deployment, which is use. Here we add storage because it is often looked after by someone else and with a different control.

## A solved case

The club's card says:

- **Data.** Any member uploads photos and chooses the label.
- **Training.** Once a month, with all the new photos. Nobody reviews them.
- **File.** It is on the server. Only the person who maintains the page can read and change it. The club does not publish it and does not want it copied.
- **Use.** Anyone uploads a photo on the page, as many times as they like, and sees the category and the confidence, a number that says how sure the model is of the answer.
- **Afterwards.** If the answer is “rare”, the page books an appointment with the appraiser, which the club pays for.

1. **I draw the path**, from the data to what happens with the answer:

   ```text
   labelled photos → training → file → model in use → category → appointment with the appraiser
                                            ↑
                                  photo from whoever asks
   ```

2. **At each step I note who can touch it.** The labelled photos: any member. The file: the person who maintains the page. The photo in the question: anyone.
3. **I follow the answer to the end.** A wrong “rare” is not just a misplaced word: the club pays for one appointment too many.
4. **I write the first threat.** A member uploads photos of common stamps with the label “rare”. Stage: training. From next month, the model may take common stamps for rare ones.

The club's sentence was about the server. The member never touched it: the first step of the drawing was enough. Changing the examples so that the model learns wrongly is called **data poisoning**.

## Two precautions

- **The attack and the harm can fall in different stages.** The member acted during training and the mistake shows up in use, weeks later. The table takes the stage where they acted.
- **A model receiving something does not mean it learns from it.** The photo someone uploads to ask a question comes in during use. It only reaches training if the program keeps it and adds it to the examples. The card tells you that.

Before the check, cover the table and name the three stages from memory.

> **Sources:** that poisoning happens in training and its effects usually show up in use comes from §2.2 of [Guide 11, Cybersecurity](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), version 2.0, by AESIA, in Spanish, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary and our own examples. The two NIST stages, from §2.1.1 of [Adversarial Machine Learning (NIST AI 100-2 E2025)](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), told in our own words. The storage stage, the case and the drawing are our own.
