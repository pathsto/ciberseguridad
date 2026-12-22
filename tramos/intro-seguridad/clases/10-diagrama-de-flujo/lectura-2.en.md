---
original: 711707fe3ff4
---
# Where trust changes

## The laundry, with two lines (8 min)

**Fictional case.** The laundry added a program that shows the owner the month's total. She logs in with her password; the employee cannot open it. Both programs and the tickets are on a computer the laundry manages.

A **trust boundary** marks where the level of trust changes. It is drawn as a box with a dashed line and a name. In this class its code is L, for *limit*. To place it, ask two questions about each pair of neighboring pieces:

1. Does **who controls** the piece change?
2. Does **who is allowed** to use it change?

If either answer is yes, a boundary runs between those two pieces.

![The laundry with two boxes in dashed lines. L1, The laundry's programs, encloses P1 Register, D1 Tickets and P2 Summary. L2, Owner only, is inside L1 and encloses P2. E1 Employee, E2 Customer and E3 Owner are outside. F6 goes from D1 to P2; F7 and F8 go back and forth between the owner and P2.](img/lavadero-limites-en.svg)

| New flow | From → to | Data |
|---|---|---|
| F6 | D1 → P2 | The month's prices |
| F7 | E3 → P2 | Password and chosen month |
| F8 | P2 → E3 | The month's total |

**L1 comes from the first question.** The laundry controls its programs and its tickets. It does not control what a person types or the cell phone where a message is read.

**L2 comes from the second.** The register is used by the employee; the summary, only by the owner.

**Data stores follow whoever uses them.** A data store goes inside a boundary when every process that, according to the records, reads or writes it is inside. If one is outside, the data store stays outside. D1 is inside L1 but outside L2, because the register uses it too.

A flow **crosses** a boundary when one end is inside and the other outside. F2 crosses none. F6 crosses L2, even though it never leaves the computer. F7 crosses L1 and L2.

**Complete a reason.** Finish this sentence on your sheet: “The employee is outside L1, even though she works on the premises, because…”.

### What the line does not say

- **It is not a wall.** Drawing the boundary protects nothing. It points to a place where it is worth asking what is checked and whether there is a record of it.
- **It does not depend on distance.** A server rented in another city can be inside, and a computer in the shop next door, outside.
- **It does not disappear with a protected channel.** TLS looks after the data on the way and lets you check which server you are talking to. It does not say whether what the sender typed is correct or whether they have permission.

> **Sources:** adapted from [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), section “Data Flow Diagrams”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary, cases and the two questions. Link only: Microsoft, [Secure by Design](https://www.microsoft.com/en-us/securityengineering/sdl/practices/secure-by-design), point 3.2, on what is checked at a crossing, and [Trust boundary](https://learn.microsoft.com/en-us/training/modules/tm-create-a-threat-model-using-foundational-data-flow-diagram-elements/6-trust-boundary-the-trust-zone-change-element), on the parts reserved for administrators; E. Rescorla, [RFC 8446](https://www.rfc-editor.org/rfc/rfc8446.html), §1, on the scope of TLS 1.3.
