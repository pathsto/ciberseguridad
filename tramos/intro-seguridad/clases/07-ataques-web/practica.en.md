---
original: 8850136d890d
---
Help allowed: No help. Solve it by hand first; after that, use only the records and the checker of the class, or their paper equivalent.

# The duty desk

**Second envelope. Fictional shop La Vuelta.** All the records are synthetic. Do not use accounts, networks or personal data. The exercise tells two decisions apart: authorizing a particular operation and approving a design measure on paper. Neither certifies a real system.

## 3. Contrast the reports (26 min)

Open your previous sheet. These documents arrive together; do not assume anything they do not state.

| Report | What is on record |
| --- | --- |
| A | The shop identified the caller: Teo. The complete permissions record for order 81 and its receipt states that Sol only delegated to Teo picking up order 81 until 17:00 inclusive. There are no other delegations. |
| B | The design of the search fixes the operation of counting by collection and delivers the name separately, as a parameter. |
| C | The dedication arrives over a channel protected with TLS 1.3 and is stored as a value separate from the instruction. |
| D | The warehouse printer issued a label with the same dedication that was on the order. |

For M, decide whether the copy should be sent now. For N and P, decide whether the design documents the control you required for that use. Cite the relevant reports and copy the sentence that carries weight in each decision. Explain why a paper that works on one path might not work on another. For each row write down what it does not show, compare it with your prediction and mark in another color what you confirm or correct. If evidence is missing, ask for a specific record without claiming that an incident happened.

**To pick up again:** keep the rows with the report letters and one question still open for each path.

## 4. Prepare an independent round (12 min)

The manager has to decide on six requests to **read receipts**. The identities have already been checked. Rule for this round: reading is allowed for the buyer or for whoever has a reading delegation for the requested receipt at the stated hour. The final hour is included. Each row is independent, and its only delegation belongs to the requester. Picking up a parcel is a different operation. If no route allows reading, it is denied.

Before opening the table, draw how you would make the decision. Make up two boundary cases that differ in a single fact. Write down what result you expect in each one and why.

**To pick up again:** keep the drawing and choose a single round: the printed one or the local one.

## 5. Resolve the six requests (25 min)

In each row, first write down a decision: **S** (*sí*, yes) if it should be allowed, **N** (*no*) if it should be denied. Then write down which fields you compared, the deciding reason, a minimal variation that would change the result and a fact you cannot establish. Point out two equal decisions you reached for different reasons.

**Optional local round.** Only if you already have Python 3.8 or later and an sh-compatible terminal, work offline from a copy of the stage folder. Go into `labs/07-ataques-web`, read the first step of the README (in Spanish), go over your prediction and run `python3 ronda.py`. Copy the round number and its six rows, without mixing them with the next table. If you do not have those tools, carry on on paper.

The lab keeps its Spanish labels. The header of the local table reads `Fila Solicita Compró Recibo Hora Acción Delegado Hasta` (row, requester, buyer, receipt, hour, delegated action, delegated receipt, until), and the actions are `leer` (read) and `retirar` (pick up).

**Printed round.** All the hours are on the same day. The “until” column limits the delegation, not the buyer's status.

| Row | Requester | Buyer | Requested receipt | Hour | Delegated action | Delegated receipt | Until |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Isa | Leo | 33 | 13 | read | 33 | 13 |
| 2 | Luz | Luz | 67 | 18 | pick up | 67 | 19 |
| 3 | Nil | Zoe | 45 | 16 | read | 45 | 15 |
| 4 | Ada | Eva | 28 | 10 | read | 82 | 12 |
| 5 | Paz | Ian | 52 | 11 | pick up | 52 | 12 |
| 6 | Ari | Max | 24 | 12 | read | 24 | 17 |

**To pick up again:** keep the table, the round you chose and the six reasons. Leave the check for the next step.

## 6. Check and discuss the ruling (14 min)

Before checking, write down how many decisions you expect to uphold and which one you have the most doubts about. On paper, cover your letters and make a second pass another way: first point out the buyers' own purchases; among the rest, cross out delegations for another action, for another receipt or that have expired. Compare the rows left enabled with your first sheet.

In the local round, run `sh check.sh`. When it asks (`Número de ronda`, round number, and then `Decisiones`, decisions), enter the round number and then the six letters together, in order. Write down the result. If there are differences, go back over the comparisons for those rows before checking again. The program only contrasts letters with the rule. It does not assess your reasons.

On either route, choose one row and defend in writing why your variation would change the decision. If there were no differences, state one confusion you avoided and which field resolves it.

Before moving on to the two errands, save in the result field the three decisions with quotes and limits, the six justified rows, the prediction and the contrast. Write down which ruling you would change if exactly the record you asked for arrived.

**To pick up again:** keep both results, your explanation and the fact that made you revise or uphold a decision.

**Reference from class 06.** E. Rescorla, [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html), §1, in English. Link only, for the scope of the TLS 1.3 channel.
