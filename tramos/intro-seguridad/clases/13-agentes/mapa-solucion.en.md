---
original: 7292bb30c0ef
---
# Reference: the entries

**Fictional case: La Hornalla.** There is outside text in three of P4's four readings.

```mermaid
flowchart LR
  accTitle: La Hornalla's Assistant and its flows
  accDescr: P4 Assistant reads from D1 Orders, E6 Review site, D4 Missing products and E8 Any site. It writes to D5 Summaries, D2 Menu, E7 Any cell phone and E8. The customer's text reaches D1 through P1, and what is written in D2 goes back to the customer through P1. The tables detail each flow.
  E1["E1 Customer"] -->|F1| P1("P1 Order<br/>taking")
  P1 -->|F6| D1[("D1 Orders")]
  D1 -->|"F19 · outside"| P4("P4 Assistant")
  E6["E6 Review<br/>site"] -->|"F20 · outside"| P4
  D4[("D4 Missing<br/>products")] -->|F21| P4
  E8["E8 Any<br/>site"] -->|"F26 · outside"| P4
  P4 -->|F25| E8
  P4 -->|F22| D5[("D5 Summaries")]
  P4 -->|F24| E7["E7 Any<br/>cell phone"]
  P4 -->|F23| D2[("D2 Menu")]
  D2 -->|F5| P1
  P1 -->|F2| E1
```

| What P4 reads | Flow | Who wrote it, and by which route it arrived | Outside text? |
|---|---|---|---|
| Order notes | F19 | The customer, without an account: F1 → P1 → F6 → D1 → F19 | **Yes** |
| Name, phone number and address | F19 | The customer, by the same route | **Yes** |
| Products, amount, number | F19 | P1 puts them together from the menu | Not by themselves. See the menu row, below |
| Payment result | F19 | The payment company, through F4 | It comes from outside. It is two values, approved or declined; Q3 is still open |
| Reviews | F20 | Anyone | **Yes** |
| Missing products | F21 | The cook, with checkboxes | No |
| Opened pages | F26 | Whoever made each page | **Yes** |

The manager's task also arrives as text. It is not outside text: the manager is the one who can give it the task.

**Is D1 trustworthy?** For knowing where the order is, yes. For knowing who wrote the order notes, no: they were written by someone without an account. Saving them in a list of your own does not change that. Nor does the fact that F19 does not cross the server boundary: the text had already crossed it in F1.

## Common differences

| If this happened to you | Look at this |
|---|---|
| You marked only F20 and F26 | You looked at where the arrow starts. F19 carries text that was born in F1. |
| You marked the order notes, but not the name or the address | The customer writes those too. A field being called “name” does not stop anyone from typing something else. |
| You marked F21 because a person fills it in | The cook is on the team and only ticks. No sentence gets in that way. |
| You marked the menu | P4 does not read it directly. If you thought that a name changed through F23 can come back in later orders (F5, F6, F19), well spotted: it is stored text that gets read again. |
| You marked the payment result | That is prudent. It comes from another organization. With two possible values it cannot carry a written command, if P1 checks that it is one of the two. That is not on record. |
