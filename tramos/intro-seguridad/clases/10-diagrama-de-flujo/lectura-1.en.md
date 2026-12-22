---
original: 3207b7df0cd6
---
# Three drawings of the same page

## The greengrocer's (4 min)

**Fictional case.** A greengrocer's takes orders through a web page. The owner asks: “Where does a customer's address go?” Three people answer with a drawing.

- The shop assistant draws the screens: menu, cart, thank you for your purchase.
- The technician draws the equipment: a cell phone, an antenna, a server.
- The delivery person draws the steps: choose, pay, pack the crate, deliver.

All three drawings say something true. Before going on, write down which one you would use to answer the owner and what it is missing. Look at the drawing you made in the opening question too: which of the three is it most like?

## The laundry (8 min)

Threat modeling starts with a question: **what are we working on?** Only then do you ask what can go wrong. In this class you answer just the first one. A common tool for that is the **data flow diagram** (DFD): it shows which data moves, between whom, and where it is kept.

You will use four symbols and a code for each piece:

| Piece | How it is drawn | What it is |
|---|---|---|
| **External entity**, E | Rectangle | A person or system the team does not control and that sends or receives data |
| **Process**, P | Rectangle with rounded corners | A program of your own that receives data and does something with it |
| **Data store**, D | Cylinder | A place where data is kept: a file, a list, a database |
| **Data flow**, F | Arrow | Data going from one piece to another |

Other texts draw the process as a circle and the data store as two parallel lines. The shape changes, not the idea.

**Worked example · fictional case.** At a laundry, the employee types the name, phone number, garments and price into a program. The program keeps a ticket. When the clothes are ready, the employee marks them and the program sends the customer a message. The employee can see the pending tickets on screen.

![Two rectangles, E1 Employee and E2 Customer; one process, P1 Register, and one data store, D1 Tickets. F1 goes from the employee to the register and F5 comes back. F2 goes from the register to the tickets and F3 comes back. F4 goes from the register to the customer.](img/lavadero-en.svg)

| Flow | From → to | Data |
|---|---|---|
| F1 | E1 → P1 | Name, phone number, garments, price; “ready” mark |
| F2 | P1 → D1 | The full ticket and its status |
| F3 | D1 → P1 | Pending tickets; the customer's phone number |
| F4 | P1 → E2 | Notice that the clothes are ready |
| F5 | P1 → E1 | Pending tickets |

1. **I look for who is outside.** The employee and the customer are people: nobody programs them. Both are external entities, even though one of them works at the laundry.
2. **I look for what works and what keeps.** The program acts: it is a process. The ticket waits: it is a data store. A data store does not send messages or write itself. That is why every arrow has a process on at least one end.
3. **I label with data.** “Press Save” is an action. “Name, phone number, garments, price” says what travels.

**Drawing rules for this class.** They let two people reach the same diagram:

- One single arrow for each source → destination pair, with all the data that goes in that direction. The way back is another arrow.
- Reading a data store is drawn as an arrow from the data store to the process. The read request is not drawn.
- The cell phone or computer goes inside the entity that uses it.
- Networks are not a piece. The route (internet, text message) is noted in the table.
- A flow's number is there to name it. It does not show the order in which things happen.

Cover the drawing and redo it from memory. Then go on to the check.

> **Sources:** adapted from [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), sections “Data Flow Diagrams” and “Scope your work”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), and from [Modelado de amenazas en la práctica](https://devguide.owasp.org/es/04-design/01-threat-modeling/01-threat-modeling/) (in Spanish), by OWASP Developer Guide, CC BY-SA 4.0. Changes: translation, summary, our own cases and drawing rules. Link only: the symbols follow [DFD3](https://github.com/adamshostack/DFD3), by Adam Shostack; the alternative shapes and the role of the process between two pieces are in [Microsoft Learn](https://learn.microsoft.com/en-us/training/modules/tm-create-a-threat-model-using-foundational-data-flow-diagram-elements/2-process-the-task-element).
