---
original: 443c4d50b47a
---
# What the program doesn’t check

To compare with your notes from reading 2: on `oficina` it holds because one stretch covers the whole period. On `taller` it doesn’t, because 21:15 to 21:40 is missing. The state is rejected, and about `taller` you can say that there are no recorded sign-ins in the complete stretches and that for those 25 minutes it isn’t known.

## An inference with true facts

Fictional case, the same one. Two checked facts and what the agent concludes:

- The `depósito` account deleted the list on Thursday at 22:10.
- Three people use the `depósito` account.
- **Inference:** it was a slip.

The program can see that the two facts exist. Whether they support the conclusion is another question, and there’s no field to look it up in. “Slip” doesn’t appear in any record; with the same facts, it could have been on purpose, or someone from outside with the password.

That’s why every inference is left **for review**, even the one that seems obvious. The person asks:

1. What state are the claims it rests on in?
2. If those are true, could the conclusion be false? With what other explanation?
3. What piece of data would separate one explanation from the other?

Asking another agent to confirm it adds another opinion. It doesn’t add data.

## Three more limits

- **The question may be a different one.** A checked absence answers that query, on those machines and at those hours. If another account should have been searched, the query gives zero just the same. It also gives zero if that source never records what was searched for, such as a password change in a record of sign-ins.
- **The data is taken as good.** The verifier compares with what’s saved. If the agent can write to the records, the saved answers or the table of complete stretches, it’s checking itself.
- **What wasn’t said doesn’t show up.** Fourteen checked claims don’t warn you that a fifteenth was missing.

## To decide without help

Fictional case. An ice rink keeps the sign-ins to `boletería`, complete for the whole of Saturday. At 15:20 the `caja` account failed a sign-in (event P-8) and at 15:21 it got in fine (P-9). The agent hands over four claims. Write down the type, the state and the reason for each one:

- **a)** “The caja account got in fine at 15:20.” It cites P-8, field `resultado`, value `correcto` (successful).
- **b)** “The caja account failed and then got in.” It cites P-9, field `resultado`, value `correcto`.
- **c)** “The gerencia account didn’t get in all weekend.” It searched for `gerencia` on `boletería`, on Saturday from 00:00 to 24:00, and it gives zero.
- **d)** “Whoever was at the counter mistyped the password.” It rests on b.

## To take away

- Ask for separate claims, with type and evidence. A paragraph can’t be checked.
- Zero rows counts if the source was complete on every machine and for the whole period.
- “Checked” is about the evidence. The program builds the text, and a person reads what the agent added.
- Rejected doesn’t mean false: look at the reason.
- Every inference is left to a person, even if its facts are true.

> **Source:** that a record written by whoever is being checked is still their own word, adapted from questions 1 and 5 of [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation, summary and application to this verifier. The questions for reviewing an inference and the cases are our own.
