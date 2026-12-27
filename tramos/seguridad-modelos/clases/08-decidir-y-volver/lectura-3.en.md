---
original: 6a34b77c9fa2
---
# The signal, before looking

## Why you choose it first

The rug workshop (a fictional case) uses 1.4. Each week it draws 40 photos at random, a person reviews them without seeing the model's answer, and the failures are counted. In the first three weeks there were 2, 5 and 6.

Is that a lot? If nobody wrote it down beforehand, each person picks the number that proves them right. Whoever wants to carry on says 6 is few. Whoever was suspicious says 5 was already too many. The data do not settle that argument, because the rule is being chosen after seeing them.

That is why the **signal to roll back** is written in the card **before** starting: what is measured, how often, from which number and what is done.

## Three steps, from smallest to largest

| Step | What is done |
| --- | --- |
| **Review** | Read the failures and look for the cause. The model stays |
| **Roll back** (*rollback*) | Put the previous version back |
| **Switch off** | No model decides. A person does it, or it waits |

Rolling back needs three things prepared beforehand: having the previous file saved, knowing its hash and knowing who makes the change. Without them, the plan says “roll back” and nobody can.

Rolling back does not fix everything either. If the new version turned out badly, the previous one helps. If what changed is the photos that arrive, the previous one may fail just as much or more. You check: the previous one gets the same 40 photos and the failures are compared. If neither is any good, what remains is switching off.

## Chance also moves the number

A small sample goes up and down even if the model does not change. Suppose it fails 6%, as in the test. With 40 photos a week, by chance alone, this happens:

| Threshold | If it fails 6%: weeks with an alert | If it now fails 20% |
| --- | --- | --- |
| 3 of 40 or more | 43 in every 100 | 99 in every 100 |
| 5 of 40 or more | 9 in every 100 | 92 in every 100 |
| 8 of 40 or more | 0.2 in every 100 | 56 in every 100 |

A **low** threshold often alerts for no reason, and people stop paying attention. A **high** one hardly bothers anyone and takes longer to see a real problem. There is no correct one: you choose it according to what an extra alert costs and what an extra failure costs.

That is why the first step should be cheap. Reading five photos can be done nine weeks in every hundred for no reason. Switching off cannot.

## Applying it

When the number arrives, you do what the rule says. If using it shows that it was badly thought out, it is changed **for the weeks to come**, with the reason in writing. Changing it so that the week that already happened does not count is the same as having no rule.

The signal does not see everything either. It looks at 40 photos: a rare problem may not show up in any, and the total may hide the silk again. A serious failure known through some other route, such as a ruined rug, is dealt with without waiting for Monday.

## Now you decide

No help. The workshop's written rule says: at 5 of 40 or more, review; at 8 or more, go back to 1.3; at 12 or more, switch off. The failures over four weeks were 3, 2, 5 and 8.

On Monday someone writes: “8 is right on the edge, it was surely bad luck. Let's move the rollback threshold to 10 and wait another week”. Write down what you do today, what you check about 1.3 and what you do with the proposal. You will compare it in the check.

## To take with you

- A card joins each claim to its evidence: version, cases, rate and, if they were drawn at random, interval. In total and by group.
- What was not tested is written down, and comes from looking at what was left next to each test.
- The decision depends on what happens when it fails. A limit says who does what.
- The signal to review, roll back or switch off is chosen before seeing the data from use. If it is changed, it applies from then on.

> **Sources:** that you document how the system's security is measured, monitored and updated is in §5 of [Guide 11, Cybersecurity](https://aesia.digital.gob.es/storage/media/11-guia-ciberseguridad.pdf), by AESIA, in Spanish, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: summary and translation. The three steps and the rule are our own. The tables come from calculating how many failures chance gives in 40 independent cases (binomial distribution). The workshop is invented.
