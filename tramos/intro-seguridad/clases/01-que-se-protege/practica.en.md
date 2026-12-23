---
original: 69198c9be21f
---
# What does your inventory depend on?

**For the lab in step 5 you need Linux or macOS.**

**Help allowed:** no help. This is the first time you do this: work it out from memory and in your own words. Use a fictional profile or generic names. Do not paste secrets, account numbers, third parties' data or screenshots of your accounts. Estimate: 160 minutes, not counting installation.

## 1. Locate twelve assets (40 min)

Write down at least twelve assets. Go through the five families in the reading. Include the connection of the fictional assistant from the second block. Justify which permission it needs to summarize and which one you would remove. Separate the original from the duplicates.

> **Source:** adapted from [Your Security Plan](https://ssd.eff.org/module/your-security-plan), by Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: a set number was fixed for practice and the scope of connections was added.

> **Source:** adapted from [Back up and recover from information loss](https://securityinabox.org/en/files/backup/), by Security-in-a-Box, Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: location was added to the asset inventory.

## 2. Estimate the impact by property (40 min)

Use low, moderate and high according to the consequences in the reading. Justify each level in a few words; if you do not know something, leave it as an unknown. Fictional example:

| Asset and family | Location | C | I | A | Recovery |
|---|---|---|---|---|---|
| Public price list, information | Screen | Not applicable: it is published | Moderate: produces quotes at a loss | Low: there is a current sheet | Restore from the sheet |

> **Reference only:** [FIPS 199: Standards for Security Categorization of Federal Information and Information Systems](https://nvlpubs.nist.gov/nistpubs/FIPS/NIST.FIPS.199.pdf), NIST. Compare the impact scales and the public example on pages 1 to 3.

## 3. Follow the arrows (20 min)

Draw the dependencies, marking simultaneous requirements and alternatives. Choose up to three master keys and justify their reach. Choose one relation “A lets you recover B” (in the drawing, B → A). Before testing it, write down what you expect to lose. Cross out A and go through each alternative for B: is it still available on time, or did it also depend on A? Compare with your prediction. Look for a cycle and for an asset with no known recovery. If there is none, explain how you checked.

## 4. Choose one change (20 min)

Write a damage scenario, a weakness and a concrete measure. Explain which property you are trying to protect, how you would check the improvement and what risk remains. Do not modify real accounts.

## 5. Audit the fictional workshop (40 min)

If you do not have the path yet, run `git clone https://github.com/pathsto/ciberseguridad.git` and then `cd ciberseguridad`. From the root, follow the [lab instructions](https://github.com/pathsto/ciberseguridad/blob/main/tramos/intro-seguridad/labs/01-que-se-protege/README.en.md) in `tramos/intro-seguridad/labs/01-que-se-protege/README.en.md`. The `SHA256SUMS` file contains the hashes from before the incident.

Identify an unauthorized change, an excessive permission and an unreadable copy. The same CSV may appear twice. Edit `trabajo/respuestas.txt` from your machine. Before looking at each output, write down what you expect to see. For each finding record the command, the relevant output, what it proves, what it does not prove and any difference from your prediction. If the corresponding copy opens, compare its content with the current one. If not, explain what you cannot rebuild.

Before running `bash check.sh`, write down what result you expect and what evidence you are basing it on. Compare the output with your prediction and explain the differences. Before opening the solution, write down which decision you expect to match; then compare the reasons.

Hand in the summarized inventory, the arrows, the decision and the evidence, without personal data.
