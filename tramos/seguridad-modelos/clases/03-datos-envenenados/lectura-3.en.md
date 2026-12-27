---
original: 084e316b0c3e
---
# Setting aside is not deleting

## How much to set aside

The herbarium already knows that among Bosque's “diseased” ferns there are many wrong labels. It can set aside more or less:

| What is set aside | What it fixes | What it costs |
| --- | --- | --- |
| Bosque's whole folder | It takes out all of Bosque's wrong labels | Its oaks and willows, which were right, go too, and so do the plants that only grow in Bosque |
| Bosque's 70 “diseased” ferns | It takes out that cell's wrong ones | The ones that really were diseased go too |
| The ones someone looked at and were wrong | It only takes out the bad ones that were looked at | All 70 have to be looked at |

All three can work. The first looks the safest and is the one that hides the most: if there was something only Bosque sent, the model stops seeing it, and another group breaks. That is why, after setting aside, **you measure every group again**, not only the one that was wrong.

## Keep what was set aside with its reason

What is set aside goes to another file, with one more column:

| Photo | Source | Group | Label | Reason |
| --- | --- | --- | --- | --- |
| B-214 | Bosque | Ferns | diseased | Cell with 17 of 20 leaves looked at having no spots |

- **You can go back.** If someone reviews the photo and it was diseased, it returns.
- **The reason says what was seen**, not whose fault it is. “Attack by Bosque” is not something that was seen.
- **The original spreadsheet is not touched.** It is the only way to find out later what happened.

## Train again and compare

You train without what was set aside and test with **the same cases** as before. The final table has three columns: before the problem, with the problem and after the review.

The rule is decided by looking at the training data. If you try twenty rules and pick the one that does best in the test, the test is no longer a surprise and the number comes out better than it is. If you changed the rule after seeing the result, note it.

## What this review does not see

Comparing sources finds a source that differs from the others. Some things escape it:

- labels that are wrong **equally** in all the sources;
- a few rows, spread out;
- changes in pairs: a healthy one marked as diseased and a diseased one marked as healthy leave the count the same;
- examples with the correct label, chosen or retouched so that the model learns wrongly.

NIST warns that attacks on chosen cases are very hard to stop. A review with no findings says “with these looks we found nothing”, not “the data is clean”.

That is why you also have to look after the door: that each person edits with their own account and only where they should, and that there is a **history** saying who changed each label and when. The permission lowers the number of people who can do it; the history lets you find out.

## Now you decide

Without help. Cerro is the only folder with mosses: 45 photos, all “diseased”. 10 were drawn and looked at: 9 were diseased and one, healthy. Someone proposes setting all 45 aside, “because no other source confirms them”. Note what you would do. You will compare it in the check.

## To take with you

- The total may drop little while a whole group goes wrong. You measure each group, with its margin.
- A different cell is a lead. Before setting aside, you read.
- You set aside just enough, with its reason, without deleting anything. Then you measure everything again.
- The review finds some things. Permissions and the history look after what it does not see.

> **Sources:** how hard it is to stop attacks on chosen cases, the examples with the correct label and the measures on access and on where the data comes from are from §§2.3.1 and 2.3.2 of [NIST AI 100-2 E2025](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-2e2025.pdf), retold in our own words. Version control to know who changed the data is in §4.3.1 of AESIA's [Guide 11](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), in Spanish, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). The case and the tables are our own.
