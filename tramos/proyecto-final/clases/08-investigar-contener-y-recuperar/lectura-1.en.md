---
original: 1a9e430a5acb
---
# Save first, and say where everything comes from

## A copy before looking

When something is wrong, the first thing you want to do is fix it. That fix can delete what you needed to understand it: a new password changes the database, a restart empties the memory, a clean-up takes the logs with it. That’s why, if there is time, you copy first and touch afterwards.

There isn’t always time. If someone is deleting data right now, you cut them off at once, and write down what you did and at what time. What is lost is part of the story too.

You calculate a **hash** for each file in the copy. It’s a number that comes from the contents: if one letter changes, the hash comes out different. It lets you show, weeks later, that what you’re looking at is the same thing you saved. It doesn’t say whether what you saved is true. A log someone altered before the copy has a perfect hash.

## Three kinds of rows

A timeline puts together what several sources say, in order. Each row is one of these kinds:

- **Fact.** You can point to the line.
- **Inference.** It isn’t written anywhere, and comes from joining data that is there. The row says which.
- **Not known.** The data is missing. The row says which source wasn’t there.

The third is the hardest to write. A timeline with a hole looks badly done, and it’s tempting to fill it in with what usually happens. Once it’s written, nobody can tell what was assumed from what was seen.

## A worked example

Fictional case. At a plant nursery, one Tuesday 40 plants show as sold and are still on the bench. There are three sources: the till, the door and the website’s sales. The till logged nothing between 14:00 and 16:00.

| From | Until | What happened | Source | Certainty |
| --- | --- | --- | --- | --- |
| 13:50 | - | With the account `caja`, 40 plants are counted as for sale | `caja.txt:88` | fact |
| 14:00 | 15:59 | What was done at the till: there are no lines | `caja.txt` | not known |
| 14:20 | - | The door is opened with Aurelio’s card | `puerta.txt:31` | fact |
| 13:50 | 16:05 | The 40 were marked as sold: at 13:50 they weren’t, and at 16:05 they were | `caja.txt:88`; `caja.txt:89` | inference |

Look at the decisions:

1. **The second row doesn’t mean the till wasn’t used.** It means we don’t know.
2. **The third falls in the till’s hole and is a fact.** The door logs separately. One missing source doesn’t wipe out the others.
3. **It says “with Aurelio’s card” and not “Aurelio came in”.** The line shows a card.
4. **The fourth doesn’t say who.** You can narrow down when. Joining it to the third, “Aurelio marked the plants”, would be filling the hole with the first thing that fits.

Something is still missing: Aurelio may have come in to do the watering, as on every Tuesday. A fact close to the problem isn’t part of the problem just because of the time.

> **Source:** saving the incident’s data and recording what is done come from RS.AN-03, RS.AN-06 and RS.AN-07, in table 3 of [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), from the National Institute of Standards and Technology, public domain in the United States. Changes: summary and our own example.
