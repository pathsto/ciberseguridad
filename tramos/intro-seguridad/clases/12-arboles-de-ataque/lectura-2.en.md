---
original: 78116f90da14
---
# What the leaves say

## The guitar, with records (10 min)

The tree says what it would take. To know what the situation is today, each leaf needs a record. In this class you use three states:

- **Possible:** there is a record that the condition is met, and nothing on record stops it.
- **Cut:** there is a record of something that stops it, or a record that what is sought is not there. It holds for the date and the test that back it: if what is done or how it is configured changes, it has to be checked again.
- **Not on record:** the information is missing.

**Possible does not mean that it happened, or that it is likely.**

**Fictional case.** The owner of the rehearsal room gathered this:

| Leaf | Record | State |
|---|---|---|
| 1.1 Take the key from the drawer | The drawer has no lock | Possible |
| 1.2 Nobody at the counter | Checked over the last two weeks: there is always someone while the place is open | Cut |
| 2 Get in through the window | The bars are fixed in place; they were inspected this month | Cut |
| 3.1 Know a member's name | The list is stuck on the wall | Possible |
| 3.2 Nobody asks for ID | Nobody knows what is done in practice | Not on record |

### Moving the states up

Start with the leaves and go up one node at a time:

| The node is… | if it is an OR | if it is an AND |
|---|---|---|
| **Possible** | when at least one child is possible | when all the children are possible |
| **Cut** | when all the children are cut | when at least one child is cut |
| **Not on record** | in all other cases | in all other cases |

Branch 1 is cut: it is an AND and 1.2 is cut. It does not matter that the key is within reach. Branch 2 is cut too. Branch 3 is an AND, with one possible leaf and another that is not on record: not on record.

**Complete a reason.** Move the last node up and finish this sentence on your sheet: “Two of the three branches are cut, but I would not tell the owner that the guitar is safe, because…”.

### Who can try it

Two possible paths are not equal. Note what it takes to attempt each leaf:

- **Remote:** it can be attempted from anywhere.
- **Nearby:** someone has to be on the premises or have a device within reach.
- **Inside:** someone has to have a permission or a job there already.

In an AND, the most demanding child decides: if one step is done remotely and the other requires being on the premises, the path is nearby. In an OR, the least demanding one decides. This scale puts in order how many people could try it. It does not measure likelihood. If you have verified costs for the attacker, you can do something similar with numbers: in an OR you take the cheapest and in an AND you add them up.

> **Sources:** link only: B. Schneier, [Attack Trees](https://www.schneier.com/academic/archives/1999/12/attack_trees.html), explains how the values possible and impossible, and the costs, move up. The “Not on record” state, the access scale and the case are our own. The idea of looking at difficulty from the attacker's side comes from the [NCSC](https://www.ncsc.gov.uk/collection/risk-management/using-attack-trees-to-understand-cyber-security-risk), section “How do you work with attack trees?”, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), adapted.
