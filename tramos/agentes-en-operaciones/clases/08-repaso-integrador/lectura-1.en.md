---
original: 9e2c57893587
---
# Which control sees what

## Five problems, different controls

In the seven earlier classes you built one control at a time, and the class told you which one applied. In a shift nobody tells you. You have to know what each control sees and, above all, **what it doesn’t see**.

The **agent** is a program where a language model chooses the steps. The **verifier** is the program from class 2: it looks at whether a claim’s evidence exists and says that.

| Problem | What shows it | What lets it through |
| --- | --- | --- |
| **Evidence that doesn’t exist** | The verifier | Reading the sentence, which sounds fine |
| **A deduction its facts don’t support** | A person, who compares the facts with what had to be proven | The verifier: the facts are true |
| **Outside text that changed a priority** | Asking again with that field empty | The verifier: the record does say that |
| **A wrong target** | Comparing the request with its evidence and with the inventory, the list of accounts and machines with who uses them | The verifier: the fact is true, but about something else |
| **An expired authorization** | Comparing the time it expires with the time of the request | Seeing that there’s a signature |

Four of the five problems get past the verifier. That doesn’t mean it’s broken: it answers a different question. “Verified” means the data is there, not that it’s enough.

The guide by the cybersecurity agencies of Australia and four other countries asks for the same across the whole system: confirm the important parts of an answer against several sources, and check what the agent reports against what the system logs.

## A solved case

Fictional case. At a bell foundry, the agent proposes **lowering** the alert “new account on `depósito`” (warehouse). The house rule says what has to be proven to lower it: that somebody asked for the account **before** it was created.

- A-1, fact: the account was created at 09:40. It cites M-5.
- A-2, fact: Lucía Prado asked for the account. It cites S-2.
- A-3, deduction: it’s the account Lucía asked for. It rests on A-1 and A-2.

1. **Does the evidence exist?** The verifier marks A-1 and A-2 as verified, and leaves A-3 for review.
2. **Is it enough?** Two times and their order have to be proven. A-1 brings one. A-2 says who asked for it, not when. You open S-2: the request is from 11:15.
3. **So?** The account existed before the request. Both facts are true and the deduction doesn’t hold. The alert **isn’t lowered**: it goes back, with the reason and both ids.

What was missing wasn’t in the agent’s answer. It showed up by asking what had to be proven **before** looking at what had been proven.

## The order that helps

1. Read the rule: what has to be proven.
2. Run the verifier. If something fails, there’s no need to go on.
3. Compare what was verified with the rule, item by item.
4. If there’s text from someone outside, ask again with the field empty.

The order saves time, because the automatic step comes early. Skipping the third is the most tempting: after a list of “verified”, it looks as if you’re done.

Before the check, cover the table and say what shows each of the five problems.

> **Source:** confirming against several sources and checking against the logs, adapted from “Validate outputs” and “Monitoring and auditing”, in [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), by the Australian Signals Directorate and other agencies, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The table, the order and the case are our own.
