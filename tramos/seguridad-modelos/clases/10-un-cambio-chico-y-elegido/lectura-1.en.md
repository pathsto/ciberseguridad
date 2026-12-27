---
original: 40d362ed7ded
---
# Withstanding chance is not withstanding a choice

## Two tests with the same limit

Fictional case. A cheese shop buys cheeses from nearby producers. Each producer sends a photo of the rind, and a model answers `lisa` (smooth) or `rajada` (cracked). The photo is a grid of points, each one from 0, black, to 100, white.

At the shop they wondered whether a slightly dirty photo fools the model. They drew 150 photos at random from the year's. Then they moved the points of each one, **none by more than 8**, in two ways:

- **at random**: a coin decides whether each point goes up 8 or down 8;
- **chosen**: each point goes up 8 or down 8 depending on what suits someone who wants the model to get it wrong. To find out, they looked at the numbers inside the model, its **weights**.

| The same 150 photos | Right | 95% interval |
| --- | --- | --- |
| No change | 147, 98.0% | 94.3% to 99.3% |
| With random changes of 8 | 146, 97.3% | 93.3% to 99.0% |
| With chosen changes of 8 | 51, 34.0% | 26.9% to 41.9% |

## How to read it

**The limit is the same.** In both tests no point moves by more than 8. What changes is who decides which way.

**The model is the same.** Nobody touched its weights or its data. The input changed, and only while the model is in use. In class 1 we called that evasion.

**The second row answers one question and the third, another.** The second says how it does with unintended dirt, like that of a dusty lens, if it resembles that coin. The third, how it does if someone looks for the mistake. With only the first two, the shop would have written “it withstands changes of up to 8”, and that is not true.

An input with a small change, chosen so that the model gets it wrong, is called an **adversarial example**. In Spanish you will find several names: AESIA, the Spanish agency that supervises artificial intelligence, writes “ejemplos adversarios”, and Wikipedia in Spanish, “ejemplos antagónicos”. They are the same thing.

## Why there is an interval this time

In class 5, the texts written by hand to get past a filter carried no interval: nobody had drawn them at random. Here something was drawn, the **photos**. The change always comes from the same recipe, applied to each one.

So 26.9% to 41.9% speaks about photos like the year's, **with this recipe and this size**. It says nothing about another recipe, another size or whatever someone comes up with tomorrow.

> **Sources:** the definition, in “Adversarial examples”, from [Adversarial machine learning](https://en.wikipedia.org/wiki/Adversarial_machine_learning), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in our own words. The term “ejemplos adversarios”, in §4.4 of [Guía 11, Ciberseguridad](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), by AESIA, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). It is in Spanish. The interval is Wilson's, from [§7.2.4.1 of the NIST and SEMATECH handbook](https://www.itl.nist.gov/div898/handbook/prc/section2/prc241.htm). The cheese shop and its numbers are invented.
