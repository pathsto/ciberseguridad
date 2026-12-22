---
original: 0aaf20e50c49
---
# Reference: states

**Fictional case: La Hornalla.**

## Leaves

| Leaf | State | Record | Access |
|---|---|---|---|
| 1.1.1.1 Password leaked from another site | Possible | N2 | Remote |
| 1.1.1.2 Password handed over through deception | Not on record | Nothing mentions it | |
| 1.1.2 The password is enough | Possible | N1 | Remote |
| 1.2.1 Be in the office without her | Cut | N3 | |
| 1.2.2 Open session | Possible | N3 | Nearby |
| 2.1 Courier's cell phone within reach | Possible | N4 | Nearby |
| 2.2 All of the day's messages | Possible | N4 | Nearby |
| 3.1 Reach the copy | Not on record | N7, Q1 | |
| 3.2 The copy can be read | Not on record | N7, Q1 | |
| 4.1 Ask about other people's orders | Not on record | Q4 is still open and N6 says it was not tested | |
| 4.2 It answers with name and address | Cut | N6, F7: it does not read them | |
| 5.1 Get the cook's password | Not on record | Nothing mentions it | |
| 5.2 That account shows addresses | Cut | N5, F11 | |
| 6 Get into the server | Not on record | N7 | |

## Nodes

| Node | Type | State | Why |
|---|---|---|---|
| 1.1.1 | OR | Possible, remote | 1.1.1.1 is enough |
| 1.1 | AND | Possible, remote | Both its children are possible |
| 1.2 | AND | Cut | 1.2.1 is cut, even though the session is left open |
| **1** | OR | **Possible, remote** | Because of 1.1 |
| **2** | AND | **Possible, nearby** | Both its leaves are possible |
| **3** | AND | **Not on record** | No leaf is cut and both pieces of information are missing |
| **4** | AND | **Cut** | 4.2 is cut: what is unknown about 4.1 does not change the result |
| **5** | AND | **Cut** | 5.2 is cut |
| **6** | leaf | **Not on record** | |
| **Root** | OR | **Possible, remote** | Because of branch 1. Branch 2 alone would also be enough, from nearby |

## The paths

- **Complete (2):** 1.1.1.1 with 1.1.2; 2.1 with 2.2.
- **With a cut (3):** 1.2.1 with 1.2.2; 4.1 with 4.2; 5.1 with 5.2.
- **Missing information (3):** 1.1.1.2 with 1.1.2; 3.1 with 3.2; 6.

## What it does not show

It does not show that anyone got in or that anyone is going to try. N2 says that the password leaked, not that it was used. Nor does it show that no other path exists.

Nor does it say that what is cut will stay that way. For example, 1.2.1 rests on the last week of checks: if another copy of the office key turns up, it has to be checked again.

## If your prediction was different

The cook's account and the queries to the page usually win the first vote: they sound like an attack. Both are cut **for this root**, because the address does not come out that way. With another root they may matter. Q4 is still open, and seeing the status of someone else's order would also be a problem, a smaller one.
