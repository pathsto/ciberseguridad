---
original: 17adf965e5b7
---
# Reference: the tree

**Fictional case: La Hornalla.** There are six branches, 14 leaves and eight paths.

**Two cards do not belong.** **f** takes the page out of service: it is another goal and nobody takes the list. **j** is a measure.

```mermaid
flowchart LR
  accTitle: Tree for taking the day's orders
  accDescr: The root is an OR with six branches. All of them are in the numbered list after the diagram, with their AND and OR nodes.
  R["Have name and address<br/>of all the day's<br/>paid orders · OR"] --> A["1 See them in<br/>management · OR"]
  R --> B["2 Read the courier's<br/>messages · AND"]
  R --> C["3 Read a copy<br/>of the list · AND"]
  R --> D["4 Ask the page<br/>for them · AND"]
  R --> E["5 Use the cook's<br/>account · AND"]
  R --> F["6 Get into the server"]
  A --> A1["1.1 With the manager's<br/>account · AND"]
  A --> A2["1.2 On her<br/>computer · AND"]
  A1 --> A11["1.1.1 Get her<br/>password · OR"]
  A1 --> A12["1.1.2 It is enough<br/>to log in"]
  A11 --> A111["1.1.1.1 Leaked from<br/>another site"]
  A11 --> A112["1.1.1.2 Handed over<br/>through deception"]
  A2 --> A21["1.2.1 In the office<br/>without her"]
  A2 --> A22["1.2.2 Open session"]
  B --> B1["2.1 Cell phone within<br/>reach, unlocked"]
  B --> B2["2.2 All the<br/>day's messages"]
  C --> C1["3.1 Reach the copy"]
  C --> C2["3.2 It can be read"]
  D --> D1["4.1 Ask about other<br/>people's orders"]
  D --> D2["4.2 It answers with<br/>name and address"]
  E --> E1["5.1 Get their<br/>password"]
  E --> E2["5.2 It shows<br/>addresses"]
```

| Node | Type | Card | Which place it comes from |
|---|---|---|---|
| **1** See them in management | OR | — | P3, F14 |
| 1.1 Log in with the manager's account | AND | — | |
| 1.1.1 Get her password | OR | — | |
| 1.1.1.1 It leaked from another site where she reuses it | leaf | d | |
| 1.1.1.2 She hands it over, deceived | leaf | m | |
| 1.1.2 The password is enough | leaf | h | |
| 1.2 Use her computer | AND | — | |
| 1.2.1 Be in the office without her | leaf | n | |
| 1.2.2 The session is open | leaf | a | |
| **2** Read the courier's messages | AND | — | E5, F12 |
| 2.1 Have their cell phone within reach, unlocked | leaf | i | |
| 2.2 All of the day's messages are there | leaf | e | |
| **3** Read a copy of the list | AND | — | Q1 |
| 3.1 Reach the place where it is | leaf | c | |
| 3.2 It can be read | leaf | l | |
| **4** Ask the page for them | AND | — | P1, F2 |
| 4.1 Ask about other people's orders | leaf | g | |
| 4.2 It answers with name and address | leaf | o | |
| **5** Use the cook's account | AND | — | P2, F11 |
| 5.1 Get their password | leaf | b | |
| 5.2 That account shows addresses | leaf | k | |
| **6** Get into the server | leaf | missing | D1 and the programs |

**The missing branch is 6.** D1 has the whole list and is on the server, together with P2, which also reads it.

## The eight paths

1. d and h
2. m and h
3. n and a
4. i and e
5. c and l
6. g and o
7. b and k
8. Branch 6 alone

## Common differences

| If this happened to you | Look at this |
|---|---|
| You joined d and m with an AND | With only one of the two, the password is already obtained. |
| You counted d, m and h as a single path | In the OR you choose one at a time. They are two paths that share h. |
| You left out k or o because “that doesn't happen” | Whether a leaf holds or not is the next part. Here you note what it would take. |
| You opened 1.1 and 1.2 as two branches of the root | It is equivalent: an OR inside another OR does not change the paths. Use the reference numbers to go on. |
| You added another branch | It counts if it ends at the root. For example, a text sent in F1 that does something on the management screen, reading F14 on the way, or the F12 messages going to another cell phone: question Q5 from class 10 is still open. |
