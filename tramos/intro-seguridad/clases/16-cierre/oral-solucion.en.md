---
original: c2d2ac452a11
---
# Reference: the rehearsal

## The list to compare yourself with

It works for any system. Tick a box only if you can copy beside it **the sentence you said**, or point to the place in the drawing. “I thought it” does not count.

**The diagram**

- [ ] I separated the people and companies, the programs and the places where something is stored.
- [ ] The arrows say what data they carry.
- [ ] I marked at least one boundary and said why it is there.
- [ ] I left beside it, as a question, something I had not been told.

**The three threats**

- [ ] They are three different facts, each in a place in the drawing.
- [ ] The category comes from what is lost in each one.
- [ ] For each one I said whether a control is on record and which fact I rely on.

**The priority**

- [ ] I compared it with another: harm, who can try it and what is on record.
- [ ] I said what would make me change my mind.
- [ ] I said what is still unresolved.

**The new fact and the follow-up questions**

- [ ] I said what changes and also what stays the same.
- [ ] I answered with a fact from the case, or said that I do not know and who I would ask.

The ones left empty tell you what to rehearse. There is no passing score. When none is left empty with a new system, the oral is done: you decide, with your own sentences in front of you.

## What could be drawn

**Fictional case.** The drawing shows what is enough in ten minutes: ten arrows, with the three programs and the two places where something is stored. The table has all fifteen and was made without a clock.

```mermaid
flowchart LR
  accTitle: Summarized data flow diagram of the Tres Aljibes gate
  accDescr: Four external entities, E1 Neighbor, E3 Whoever looks at the screen, E4 Building manager and E5 Maintenance company, are outside boundary L1, The building's programs. Inside are P1 Page, P2 Gate, P3 Management, D1 Codes and D2 History. Flows F1, F3, F6 to F10, F12, F14 and F15 are shown. The table that follows adds E2 Visitor and the rest.
  E1["E1 Neighbor"]
  E3["E3 Whoever looks<br/>at the screen"]
  E4["E4 Building manager"]
  E5["E5 Maintenance<br/>company"]
  subgraph L1["L1 The building's programs"]
    P1(["P1 Page"])
    P2(["P2 Gate"])
    P3(["P3 Management · L2"])
    D1[("D1 Codes")]
    D2[("D2 History")]
  end
  E1 -->|F1| P1
  P1 -->|F3| D1
  D1 -->|F6| P2
  P2 -->|F7| D2
  D2 -->|F8| P2
  P2 -->|F9| E3
  E4 -->|F10| P3
  E5 -->|F12| P3
  P3 -->|F14| D1
  D2 -->|F15| P3
```

| Flow | From → to | Data |
|---|---|---|
| F1 | E1 → P1 | Username and password; request for a code |
| F2 | P1 → E1 | Code for the visitor |
| F3 | P1 → D1 | Code, apartment, expiry |
| F4, F5 | E1, E2 → P2 | Code typed on the keypad |
| F6 | D1 → P2 | Codes with their apartment |
| F7 | P2 → D2 | Apartment, day and time |
| F8 | D2 → P2 | Last twenty openings |
| F9 | P2 → E3 | Apartment, day and time of the last twenty |
| F10 | E4 → P3 | Username and password; codes added and removed |
| F11 | P3 → E4 | Full history |
| F12 | E5 → P3 | The same account as F10; codes added and removed |
| F13 | P3 → E5 | Full history |
| F14 | P3 → D1 | Codes added and removed |
| F15 | D2 → P3 | Full history |

L1 encloses what belongs to the building. L2, inside L1, encloses P3, which is used with the manager's account. There is no record of where the programs or the accounts are. The code the neighbor passes on to the visitor goes from person to person: it is noted beside the drawing.

## Threats that were valid

| Place | Category | Fact | What is on record |
|---|---|---|---|
| E4 | Spoofing | Someone from the previous company gets in with the manager's account | There is no record of whether the password was changed |
| F9 | Information disclosure | Anyone walking past sees what time the gate opens for each apartment | It is on record that it can be seen from outside |
| E4 | Repudiation | Someone adds a code and nobody can show whether it was the manager or the company | They use the same account |
| D1 | Tampering | Someone without permission adds a code to the list | Partly: a neighbor's account does not open P3 |
| P2 | Denial of service | The power goes out and nobody can get in | Yes: the hand key was used in August. It depends on the caretaker being there |
| E1 | Spoofing | Someone types numbers until one opens | No limit on attempts is on record |
| E1 or P2 | Spoofing or Tampering, depending on how you tell it | Someone opens it with a device | There is no record of whether this motor allows it |

There are others. They are valid if they name a place, a fact and what is on record.

**The one that does not hold up:** “a visitor uses the code the next day”, stated as open. On Tuesday it was tried and did not open. It stays on the list, with its control.

## How it could be defended

> “I would address first the account the manager and the company share, before the screen. With that account, codes are created and the whole history is visible, and it can be used from far away. Today there is no record that the previous company has lost access. I would change my mind if I were shown that the password was changed in March. What is still unresolved is who has used that account until now.”

**Starting with the screen can be defended too:** it is the only thing that is certainly happening today, anyone walking past can see it and it is fixed by turning it around or showing less. You have to say why it goes before an account that allows codes to be created.

**Starting with the motor cannot be defended with these facts.** The video is frightening, and there is no record that this gate opens like that. What goes first there is a question to the company, not a purchase.

## What changed with the new fact

- **What changes** is the threat about the account: the old password is no longer enough. It gets a control when someone tries the previous one and it does not open.
- **What does not change** is what could have been done before. The list of codes has to be reviewed: one created earlier would still open.
- **Something new appears:** if the gate fails, the company cannot get in to fix it. It needs its own account, which does only what its task needs, and the password should not be passed on again.
- **In the drawing,** F12 and F13 are cut until that account exists.
- **What goes first** may become the screen or the review of codes. If you had already chosen the screen, it stays the same: saying so is an answer too.

## If you ran out of time

- **The drawing took you more than fifteen minutes.** Start with the data that worries you and draw only what it touches.
- **You said loose threats.** Before each one, put your finger on a place in the drawing.
- **You went silent.** Say what you are looking at: “I'm looking for who else uses this account”.
- **You changed your mind with every follow-up.** Go back to number 1: which fact are you relying on?
