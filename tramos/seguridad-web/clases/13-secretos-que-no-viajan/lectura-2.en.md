---
original: a68f267b8747
---
# A detector finds shapes, not secrets

## Searching without knowing what for

Searching for `tlr_` works because all of that service’s keys start the same way. A **detector** is a program that reads lines and flags those that might hold a secret. It does not know what is secret: it knows how to recognise a shape.

It goes wrong in two ways:

- **False alarm** (*false positive*): it flags something that is not a secret. Someone has to look at it and dismiss it.
- **Miss** (*false negative*): there is a secret and it does not flag it. Nobody finds out.

## Two rules

**By the exact shape.** It is described with a **regular expression**, a text pattern. `re` is the Python module that uses them:

```python
import re

DEL_SERVICIO = re.compile("tlr_[A-Za-z0-9]{32}")
```

`[A-Za-z0-9]` is an unaccented letter or a digit, and `{32}`, thirty-two in a row. `DEL_SERVICIO.search(renglon)` gives the place where it appears in the line, or `None` if it is not there. It flags `tlr_` followed by 32 letters and digits, and lets through `tlr_CAMBIAR_ESTA_CLAVE` (“change this key”), the filler text in the example. It knows no other shape.

**By the word next to it.** You look for `clave =` (“key =”) followed by something in quotes. It finds secrets with no fixed format, such as the password a person made up. It also flags lines where there is none.

OWASP’s guide presents it as a balance: keys with a fixed format are detected better and with fewer false alarms, and at the same time you do not want to miss a password someone made up just because it does not fit the rule. That is also why it suggests using more than one detector.

## The two numbers go together

A fictional case. A plant nursery tries three rules on 40 lines. In 8 there is a secret.

| Rule | Flags | False alarms | Misses |
| --- | --- | --- | --- |
| A: the exact shape | 5 | 0 | 3 |
| B: exact shape, or the word `clave` nearby | 14 | 7 | 1 |
| C: every line | 40 | 32 | ____ |

A does not bother anyone and loses three. B finds seven of the eight and gives seven false alarms. C misses nothing, and is no use. Fill in its last number and write **why that number, on its own, is not enough to choose it**.

The results of these three are not enough either. If you adjust a rule while looking at 40 lines, it ends up working well **on those 40**. To know how it does you have to try it on others you have not seen.

## What it does not look at

A detector that gives zero says: “in what I looked at, no line has this shape”. Two things are left out:

- **What it did not look at.** If it goes through today’s files, it did not see the history or the log.
- **What has another shape.** A key split into two texts that get joined, one written in base64, which is another way of writing the same data, or a photo of a screen.

## Helping the detector

Two habits bring down false alarms without losing anything:

- **A single test key, always the same one**, for examples and documentation. It is recognised and dismissed at a glance.
- **Searching before storing.** The same program can run before each commit. It is much cheaper than finding the key later.

> **Source:** the balance between format and false alarms, using more than one detector, the single test key and searching before the commit, adapted from §8.1, “General detection approaches”, in [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, translation and our own examples. The nursery case and its numbers are invented.
