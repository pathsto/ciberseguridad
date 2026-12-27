---
original: dd33f9498b28
---
# Each claim with its evidence

## A sentence nobody can check

Fictional case. A workshop restores rugs. Its model looks at a photo and says whether the rug is “healthy” or “moth-eaten”. Someone asks for a description to decide whether to use it, and receives this:

> Moth model. Very accurate and thoroughly tested. Resistant to trick photos.

None of the three sentences can be checked. They do not say which version, with how many photos or who made the trick ones. If it fails tomorrow, there is nobody to ask either.

A **model card** is the short document that answers those questions. It does not make the model any better. It lets someone else decide whether to use it, and lets you look again when something changes.

## From the sentence to the evidence

Each claim is written next to the test that supports it. If there is no test, it is removed or moved to “not tested”. The workshop searches its spreadsheets:

| It said | What test there is | With what that test supports |
| --- | --- | --- |
| “Very accurate” | 200 photos from May, drawn at random: 12 failures | “It failed 12 of 200, 6.0%, between 3.5% and 10.2%” |
| “Thoroughly tested” | None: it is an opinion | Removed. The list of what was tested goes in its place |
| “Resistant to trick photos” | 10 photos prepared by the weaver, without seeing the weights: 3 fooled it | “With 10 photos made on purpose, without seeing the weights, it failed 3” |

Three things to recall from those calculations. The **denominator** says out of how many cases: 12 of 200. The **95% interval** says which rates are compatible with the result, and it holds for cases drawn at random. The last one does not get an interval, because someone chose those photos: you say how many fooled it and what the person who made them knew.

## The total and each group

The workshop splits the same 200 photos by material:

| Group | Failures | Rate | Interval |
| --- | --- | --- | --- |
| Wool | 5 of 170 | 2.9% | 1.3% to 6.7% |
| Silk | 7 of 30 | 23.3% | 11.8% to 40.9% |

With “6.0%”, someone who brings in a silk rug decides badly. The Hugging Face card template recommends it: results are given separately for the factors that can change how the model responds.

## Which model it is about

The photos from May were answered by version 1.3. In June the workshop trained again, and now it uses 1.4. Everything above is about 1.3.

That is why the card starts with two facts:

- the **version** that was tested;
- the **hash** of its file, a summary that changes if the file changes. With it, anyone can check that the file they have in hand is the one in the card.

A card for 1.3 attached to 1.4 can be well written and say nothing about the model in use. For 1.4, you have to test again.

## What it contains

There is no single format. The Hugging Face template has these parts, among others: what the model is used for and what it is not, risks and limitations, data, and evaluation. It has none on attacks. The guide by AESIA, the Spanish agency that supervises AI, recommends documenting which weak points were found and which controls were put in place, for example against poisoned data. In this class the card brings both together:

1. version, hash and who answers for it;
2. what it is for and what it is not for;
3. where the data come from and what was reviewed;
4. results, in total and by group;
5. attacks tested;
6. what was not tested;
7. decision and limits;
8. when to roll back.

Parts 6 and 8 are the ones most often forgotten. They are the next two readings.

> **Sources:** the parts of the card, and separating the results by factors, in “Uses”, “Bias, Risks, and Limitations” and “Evaluation” of the [annotated model card template](https://huggingface.co/docs/hub/model-card-annotated), by Hugging Face, Apache-2.0. Documenting weaknesses and controls, in §5 of [Guide 11, Cybersecurity](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), by AESIA, in Spanish, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: selection, summary and translation. The list of eight parts is our own. The workshop and its numbers are invented.
