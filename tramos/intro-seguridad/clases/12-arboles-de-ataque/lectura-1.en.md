---
original: 9b0e5cfee44f
---
# One goal and its paths

## The guitar in the storeroom (10 min)

A diagram shows where the data goes. It does not say what someone would have to achieve to take it. For that you draw an **attack tree**: at the top goes what the attacker is after and, going down, the ways to get it.

**Worked example · fictional case.** A rehearsal room keeps a guitar in a storeroom. The owner wants to know how it could be taken while the place is open.

```mermaid
flowchart TD
  accTitle: Tree for the guitar in the storeroom
  accDescr: The root, take the guitar without permission, is an OR with three branches. Branch 1, open with the key, is an AND with two leaves, take the key from the drawer and nobody at the counter. Branch 2, get in through the window, is a leaf. Branch 3, borrow it under another name, is an AND with two leaves, know a member's name and nobody asks for ID.
  R["Take the guitar<br/>without permission · OR"] --> A["1 Open with the key<br/>AND"]
  R --> B["2 Get in through<br/>the window"]
  R --> C["3 Borrow it under<br/>another name · AND"]
  A --> A1["1.1 Take the key<br/>from the drawer"]
  A --> A2["1.2 Nobody at<br/>the counter"]
  C --> C1["3.1 Know a<br/>member's name"]
  C --> C2["3.2 Nobody asks<br/>for ID"]
```

1. **I write the root.** There is only one, and it says what is achieved and on what. “Attack the rehearsal room” is no use: it does not let you decide whether a branch belongs.
2. **I ask “how?”.** Each answer is a node further down. I repeat the question at each new node.
3. **I ask “is one enough?”.** If any one of the nodes below is enough, the node is an **OR**. If all of them are needed, it is an **AND**. With the key in hand and someone watching, branch 1 does not work: it is an AND.
4. **I stop.** A node with nothing below it is a **leaf**. I stop opening when I can check that leaf with a record or with a concrete question.

The number shows which node each one hangs from: 1.2 is under 1. It does not indicate the order in which things happen.

### Reading the paths

A **path** is a group of leaves that is enough to reach the root. At each OR you choose one child; at each AND you take all of them. Here there are three: 1.1 with 1.2; 2 alone; 3.1 with 3.2. That is five leaves and three paths.

### Three nodes that do not belong

- **A measure.** “Put bars on the window” is something the owner does. It is noted alongside, not as a branch.
- **Another goal.** “Break the guitar” does harm, but nobody takes it. It needs its own tree.
- **A step that does not get there.** “Look at the guitar through the window” can be done and brings nobody closer to the root.

Nor does a tree prove that every path is there. It is worth having someone else read it and look for the one that is missing.

Cover the drawing and redo it from memory, with its ANDs and ORs. Then go on to the check.

> **Sources:** adapted from [Using attack trees to understand cyber security risk](https://www.ncsc.gov.uk/collection/risk-management/using-attack-trees-to-understand-cyber-security-risk), by the UK National Cyber Security Centre, sections “What are attack trees?” and “How to build attack trees”. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: translation, summary, case and list of nodes that do not belong. Link only: B. Schneier, [Attack Trees](https://www.schneier.com/academic/archives/1999/12/attack_trees.html) (1999), on the AND and OR nodes and on giving the tree to someone else to look for what is missing.
