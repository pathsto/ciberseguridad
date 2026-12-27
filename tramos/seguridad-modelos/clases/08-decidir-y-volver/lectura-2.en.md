---
original: 65c67865b857
---
# What was not tested, and what gets decided

## A list that comes from the tests

“What was not tested” is neither an apology nor an endless list. You build it by looking at each test and asking what was left right next to it. The rug workshop (a fictional case) tested version 1.4:

| Test | What was left next to it |
| --- | --- |
| 200 photos from July, drawn at random | Rugs that did not come in during July. Photos taken with another camera |
| 10 trick photos, by the weaver, without seeing the weights | Someone who sees the weights, or who tries, looks at the answer and corrects |

What helps is what could happen **in this use**. “It was not tested with X-rays” is true and helps nobody: no one is going to send one.

Each line tells something to whoever decides. If photos from another camera were not tested and the workshop is about to change cameras, you already know what to test first.

## Three decisions

- **Use it.** What was tested is enough for this use, and the harm of a failure can be dealt with.
- **Use it within limits.** It is enough for one part, or as long as someone or something catches the failures that matter.
- **Do not use it.** No reasonable limit covers the harm, or the test that decides is missing.

The same rate can lead to different decisions. A model that fails 6% may be good for sorting a pile that a person reads afterwards, and no good for throwing away whatever it flags. What decides is **what happens when it fails**.

## A limit is something people do

“Use with care” limits nothing: nobody knows what to do differently. A limit says who does what, or what the program prevents:

| Does not limit | Limits |
| --- | --- |
| “Watch out for silk” | “A person looks at the silk ones, whatever the model says” |
| “Review if needed” | “No rug is fumigated without someone opening it” |

And each limit responds to a number or to something that was not tested. The silk one comes from 7 of 30.

## Who answers for it

The card names someone. It is not about having someone to blame. If a question comes in, if the card is out of date or if the signal to roll back goes off, someone has to do something that day. The Hugging Face template asks for a contact for anyone with questions or corrections. If one person decides and another carries it out, both go in.

## One for you to complete

The rug workshop lends its model to a knitting club that wants to use it like this: each member takes a photo with their phone and, if it comes out “healthy”, puts the rug away in a wardrobe with twenty others. Nobody looks at it again until the following year.

Complete it on paper:

> The failure that matters here is that it says …? when there is …?, because …?. What was not tested is …?. With these facts I decide …?, with this limit: who? does what?.

Keep your answer: you will compare it in the check.

> **Sources:** that the card describes the uses left out, the limitations and a contact, in “Uses”, “Bias, Risks, and Limitations” and “Model Card Contact” of the [annotated model card template](https://huggingface.co/docs/hub/model-card-annotated), by Hugging Face, Apache-2.0. Changes: summary and translation. The three decisions and the cases are our own.
