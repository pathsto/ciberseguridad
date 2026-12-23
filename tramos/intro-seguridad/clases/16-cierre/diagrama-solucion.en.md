---
original: 72343a872f60
---
# Reference: the diagram

## To check any diagram

There is no single correct drawing. Yours works if it passes these checks. One that fails tells you what to correct.

| Question | If the answer is no |
|---|---|
| Does every arrow have a process on at least one end? | The program that reads or saves is missing |
| Does each arrow say what data it carries, and not which button is pressed? | Change the label |
| Did everything that leaves a process come in on another arrow, get typed by someone or get created by that process? | An arrow or a question is missing |
| Are two tasks with different permissions in different processes? | Split the process, or explain why they go together |
| Does every company or person that receives data appear? | Add it, with its arrow |
| Does each arrow have its record? | Turn it into an open question |
| Was each record used, or left beside the drawing? | Read the leftover ones: they often show a missing piece |
| Does it still serve for the harm that worries you? | You drew another part of the system |

Between six and ten pieces is a guide for this project. Five is valid too, if it is enough to follow the data.

## The full example: Cordel Azul

**Fictional case.** There are 9 pieces and 12 flows. Nine of the 12 cross at least one boundary.

```mermaid
flowchart LR
  accTitle: Data flow diagram of Cordel Azul
  accDescr: Three external entities, E1 Driver, E2 Neighbor and E3 Employee, are outside boundary L1, The shop's programs. Inside are P1 Lookup, P2 Loading, P3 Pickups, P4 Backup, D1 Packages and D2 Disk. Flows F1 to F12 are in the table that follows.
  E1["E1 Driver"]
  E2["E2 Neighbor"]
  E3["E3 Employee"]
  subgraph L1["L1 The shop's programs"]
    P1(["P1 Lookup"])
    P2(["P2 Loading · L3"])
    P3(["P3 Pickups · L2"])
    P4(["P4 Backup"])
    D1[("D1 Packages")]
    D2[("D2 Disk")]
  end
  E1 -->|F1| P2
  P2 -->|F2| D1
  P2 -->|F3| E2
  E2 -->|F4| P1
  D1 -->|F5| P1
  P1 -->|F6| E2
  E3 -->|F7| P3
  P3 -->|F8| E3
  D1 -->|F9| P3
  P3 -->|F10| D1
  D1 -->|F11| P4
  P4 -->|F12| D2
```

The hand drawing also has the boxes for L2 and L3. Here they are noted beside their process.

| Flow | From → to | Data | Record | Crosses |
|---|---|---|---|---|
| F1 | E1 → P2 | Username and password; number, name, email | R1 | L1 and L3 |
| F2 | P2 → D1 | Number, name, email, code | R2 | L3 |
| F3 | P2 → E2 | Number and code | R2 | L1 and L3 |
| F4 | E2 → P1 | Number | R4 | L1 |
| F5 | D1 → P1 | Name and whether it arrived | R4 | — |
| F6 | P1 → E2 | Name and whether it arrived | R4 | L1 |
| F7 | E3 → P3 | Username and password; code; “picked up” | R5, R6 | L1 and L2 |
| F8 | P3 → E3 | Number and name; sheet with name, number and code of all the pending packages | R5, R9 | L1 and L2 |
| F9 | D1 → P3 | Pending: number, name, code | R5, R9 | L2 |
| F10 | P3 → D1 | “Picked up”, day and time | R5, R6 | L2 |
| F11 | D1 → P4 | Full list | R13 | — |
| F12 | P4 → D2 | Full list | R13 | — |

**Boundaries.** L1 encloses what the shop controls: the four programs, the list and the disk (R14). L2 encloses P3, which is used with the “pickups” account. L3 encloses P2, which is used with “deliveries”. D1 is outside L2 and L3, because Lookup, open to anyone, uses it too.

**Open questions.** Where the accounts are stored (R14). Whether the “deliveries” password changes (R3). What is done with the sheet at closing time (R10). What is done if someone lost the code (R11). Who else can write to D1. Whether what travels to Lookup and Loading uses TLS: the technician said so and nobody tested it (R15).

**Following the pickup code.** It is born in P2. It goes to D1 (F2) and to the neighbor (F3). From D1 it goes to P3 (F9), to the sheet (F8), and to the disk (F11 and F12). The neighbor says it to the employee, and she types it (F7). Two places are surprising: **the sheet and the disk**.

### What made you hesitate

- **The code said out loud** goes from person to person. It is not an arrow: there is no program on either end. Note it beside the drawing.
- **The sheet** is not one of the system's data stores. It comes out of P3 and the employee receives it: it is in F8. If you drew it separately, as a place where the data stays, that is valid too, as long as you say who sees it.
- **R7, R8 and R12** are about controls. They add no arrows. They are used in the parts that follow.
- **The neighbor's email** goes through another company's service. Here it was left as a path, noted on F3. If you drew it as an entity, that is valid.
