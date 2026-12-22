---
original: 7d6031847d9c
---
# Reference: from the questions to the rows

**Fictional case: La Hornalla.**

| Question | Place and category | What could happen | Row | What record would close it |
|---|---|---|---|---|
| Q1 | D1, Information disclosure | An outsider reads a copy | 14 | A list of where each copy is and which accounts can open it, with a date |
| Q2 | D3, Tampering | Someone without permission creates or changes an account | 19 (new) | Which program creates them, who can use it and a test with an account without that permission |
| Q3 | E2, Spoofing | Someone who is not the company gives notice of a payment | 1 | The part of the design that says how it is checked and a test with a false notice, made in an environment of their own |
| Q4 | F2, Information disclosure | Someone sees the status of another person's order | 4 | What data the page asks for and a test with two test orders |
| Q5 | F12, Information disclosure | The message goes to a number that is not the courier's | 17 | Where that number is kept and who can change it |

**The missing one is Q2.** D3 was not in the selection. Its full row:

| No. | Place | Category | What could happen | Is a control on record? | What is left to ask |
|---|---|---|---|---|---|
| 19 | D3 | Tampering | Someone without permission creates or changes an account | Not on record. C8 says who reads the accounts, not who writes them | Who creates and changes the accounts, and with which program? (Q2) |

**Other valid answers.**

- **Q1** also touches row 15: if nobody knows where the copies are, there is no record either that they serve to recover the list.
- **Q2** as Elevation of privilege, if your sentence says someone ends up doing what their account did not allow. The place is then the program that lets them.
- **Q5** as Tampering, if your sentence says someone changes the saved number. The place is wherever it is kept, and today that is unknown: note it that way.

## New questions

Eight rows in “Not on record” do not come from Q1 to Q5: 3, 5, 7, 8, 11, 12, 16 and 18. For example:

- Row 3: is it recorded which account changed each price, and when?
- Row 18: how does the kitchen find out that a message did not arrive?

In class 10 you looked for data without a source. STRIDE added other questions because it also looks at what is denied, what goes down and what is impersonated.

## A possible scope

“P2, D1, F12 and seven separate cells were reviewed. The rest of the 91 questions were not looked at. The list shows what could happen and what is on record according to C1 to C13. It does not show that anything happened, that a control is missing or that there are no other threats.”

If you wrote “the app is secure except for these rows”, you made a claim about what you did not look at.
