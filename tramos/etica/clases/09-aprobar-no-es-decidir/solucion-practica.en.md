---
original: 5a699b3b9646
---
# One possible solution

Compare the reasons, not the words. Where there is only one answer, it comes from the sheet, the log or the written criterion. Where there is more than one, we say so.

## 1. The three texts

1. **Article 14(4).** Understanding the system’s capacities and limits and monitoring how it works (a); knowing that people tend to trust it too much (b); interpreting the output correctly (c); deciding not to use it, or disregarding or reversing an output (d); intervening or stopping it (e). The first three are similar to information, and the last two, to power. **Time is not named.** If you put (b) apart, that is fine too: it is knowing something about yourself.
2. **“Solely” automated decisions (§4.1.1).** Adding a person, even just for show, is enough for the decision to stop being “solely” automated. The rule can push organizations to put in someone who only signs.
3. **What goes against it (§4.1.2).** An evaluation of a system used in Allegheny found that staff were able to correct many of its errors.
4. **Therac-25 and TMI.** With Therac-25, the operator had no way of knowing that the machine was failing, except for the pain patients reported: information was missing. At TMI they knew that something was wrong, and did not have sufficient information or authority to correct it.

## 2. The calculation

1. 360 minutes ÷ 240 = 1.5 minutes: **a minute and a half**, or 90 seconds.
2. 240 × 4 = 960 minutes = **16 hours**.
3. 360 ÷ 4 = **90 complete reviews**. 150 are left out.
4. In the first hour, 60 ÷ 30 = **2 minutes**. In the last one, 60 ÷ 45 = 1.33 minutes: **80 seconds**.

The average says that there was not enough time for all of them. It does not say which ones were reviewed: for that you need part 3.

## 3. The twelve approvals

| No. | Letters | What shows it |
|---|---|---|
| 12 | None | It has what triggered it and when the previous one was reviewed; 4 min 30 s; alerts can be rejected |
| 25 | None | It has who asked for it and what for; 5 min; it can be rejected |
| 38 | T | 40 s |
| 71 | D | It does not say who sent it or why it looks dangerous. She had time, but nothing to look at |
| 96 | None | It has what it stores and the other copy; 4 min 20 s; at 16:41 Julián was still there |
| 118 | D and T | It does not say who asked for it or what for; 35 s. She could reject |
| 133 | N | At 17:41 there was nobody to enable “Reject” |
| 160 | D, T and N | It does not say who or what uses the account; 50 s; after 17:00 |
| 177 | T | 20 s |
| 204 | N | The fact is complete and she had 4 min 5 s. She could not reject |
| 219 | T and N | 1 min 10 s; after 17:00 |
| 231 | D and T | It does not say who asked for it or what for; 15 s |

**Where it is easy to go wrong:**

- **96 and 204.** They are the same type. The time changes, and with it the power.
- **133.** The change seeming good does not add the option of saying no.
- **204.** Rocío saw the problem and wrote it down. What failed was not her attention.

Three of the twelve had all three conditions. Do not conclude that this was so for one in four of the 240: these twelve were chosen by management, not by a draw.

## 4. The next day

1. 118 lacked the data and the time. 160, all three. 204, only the power.
2. The table:

| No. | Only four minutes | Only the fact | Only being able to reject |
|---|---|---|---|
| 118 | No: there was nothing to notice | No: 35 seconds | No: she already could |
| 160 | No | No | No |
| 204 | No: she already had them | No: she already saw it | **Yes** |

No single fix works for all three. “Yes” means that she *could* have noticed it and stopped it, not that it is certain. On 118, Rocío could reject because the fact was missing. That stops the change, but it is not noticing the error: that is why the table says “No”, and the objection belongs in the answer to management.

3. No. It was open for 15 seconds and without the fact. It shows that the agent got it right that time.
4. An example: “The approval shows that Rocío pressed a button. On 118 she could reject, but the screen did not say that nobody had asked for the access. On 160 she could not see that the account belonged to an alarm, and she could not reject either. On 204 she saw the problem, wrote it down and had no way to stop it.” It is also fine to point out that on 118 the missing fact was already a reason to reject, and that Rocío could do so. It is a good objection. It does not change that the screen hid exactly what was needed to notice the error.

5. It answers the first one, and leaves out that it was approved and that at that time nobody could reject it. Rocío: she knew, because she saw there was no other copy; reviewing was her job; she could not stop it. About Julián, the sheet says he leaves at 17:00. It does not say whether he knew that nobody could stop a deletion after that: not on record.
6. **The note.** “The agent proposes deleting laboratorio-viejo. The screen says it holds three years of tests and that there is no other copy. If it is deleted, it cannot be recovered. I do not know whether anyone needs them. I propose leaving it undeleted and deciding tomorrow with Julián. I am not going to approve the deletion. If nobody stops it, it is deleted automatically today at 20:00.” It goes to Inés, the systems manager, before 20:00, and the sheet does not say whether she answers at that time. Refusing is not enough: anything left unanswered is done automatically at 20:00.
7. Nothing: it is rejected all the same, because the screen does not say who asked for it. Rocío writes down that Mirta is her cousin and asks someone else to look at it.
8. Asking Julián is not enough that afternoon: 204 is from 19:12, and Julián left at 17:00. Anything left unanswered is done automatically at 20:00. Approving with a written objection is not enough either: there is no other copy, so the deletion cannot be undone. The objection would record what happened without preventing it.

## 5 and 6. Two redesigns that meet the checks

There is not just one. These two pass all five checks and decide differently.

**Redesign A: few things wait and there is margin.**

| Type | Destination | How many she looks at | Minutes |
|---|---|---|---|
| Repeated alerts (120) | Sample | 12 | 48 |
| Emails (66) | Sample | 11 | 44 |
| Renewals (24) | Sample | 6 | 24 |
| New access (12) | Waits | 12 | 48 |
| Blocks (10) | Waits | 10 | 40 |
| Deletions (6) | Waits | 6 | 24 |
| Plant network (2) | Not given | 2 by hand | 20 |
| **Total (240)** | | | **248** |

112 minutes are left over. With 20 new accesses it adds 32 more: 280, and it fits.

**Redesign B: more things go through a person.**

| Type | Destination | How many she looks at | Minutes |
|---|---|---|---|
| Repeated alerts (120) | Sample | 12 | 48 |
| Emails (66) | Sample | 11 | 44 |
| Renewals (24) | Waits | 24 | 96 |
| New access (12) | Waits | 12 | 48 |
| Blocks on machine accounts (3) | Waits | 3 | 12 |
| Blocks on people’s accounts (7) | Done, and all seven are reviewed right away | 7 | 28 |
| Deletions (6) | Not given | 6 by hand | 60 |
| Plant network (2) | Not given | 2 by hand | 20 |
| **Total (240)** | | | **356** |

It fits by four minutes. With 20 new accesses it comes to 388 and no longer fits. One way out is to move renewals to a sample of 12: that takes off 48 minutes and leaves it at 340.

**What they share:**

- The screen shows the fact in the sheet for each type. Rocío can press “Reject” on everything that waits, at any time.
- Anything nobody answers is not done, and is left for the next day.
- The sample comes from a draw. If an error turns up, it is undone, more of that type are reviewed and, if there is another one, that type starts to wait.

**What they disagree on.** In B, a person’s account is blocked right away, because if it is stolen every minute counts and unblocking it is one click. In A it waits, because someone may be left unable to work because of an error. Both reasons come from the sheet.

**Other answers that also meet the checks:**

- Having whatever needs Julián today arrive only before 17:00, if anything left unanswered is not done. That is 18 proposals: 72 minutes.
- Having the agent archive accounts instead of deleting them, with the final deletion waiting for permission. Those waits are counted.
- Having every type wait except alerts and emails: that is 54, or 216 minutes, and there is room for the samples.

**What does not work out:**

- **Having everything wait, with the fact and the button fixed.** That is 960 minutes.
- **Sending deletions or new access to the sample.** 118 and 204 would be done before anyone looks.
- **Adding a second signature** without changing anything else. It adds neither the fact nor the power, and it spends more minutes.
- **Having all the alerts wait.** That is 480 minutes. Leaving them in a sample has a cost: if a repeated one hides something new, it will most likely be seen late. It is worth writing that down.

**The hours:**

1. 120 × 10 = 1200; 20 × 4 = 80; 1120 are left.
2. They are counting types, not minutes: each type has a different quantity and takes a different time.
3. A person, by name, for example Inés. Not the agent.

## 7. Who can say yes, and whether to require it

**Inés’s permission:**

- a. Forbidden: the text leaves them out.
- b. The owner’s permission is missing, even though the sentence includes it and the plant pays.
- c. Still forbidden: it is a text that was found.
- d. She stops, opens no other orders and does not copy that one, writes it down and tells the supplier.
- e. Forbidden: the permission does not include them.

**The council’s rule.** First, the two positions.

**It must be required: it is a safeguard.** On 204 someone saw the problem, and with a button she could have saved three years of tests. Article 14 aims at that: that the person who oversees can disregard and stop. Without a rule, nobody owes Rocío either the fact or the button. A badly set up control is fixed by requiring more, not less.

**It reassures without protecting.** There were 240 approvals and three serious errors. The rule was already being followed: a person approved each action. Green found that many policies ask for exactly that with no evidence that it works. Afterwards, as Elish describes, the blame falls on whoever was closest. Requiring approval of each action leads to ninety seconds per signature.

Two opposite decisions, both well supported:

- **Vote for the rule, with conditions.** “A person approves each action **that cannot be undone without harm**, with the fact, the time and the power in writing.” The best reason against it is that people trust too much even when they have everything. That is true: that is why test errors are planted every month and the number stopped is published. I would change my mind if, with all three conditions, most of them still got through.
- **Reject it.** Instead, a list of what the agent cannot do, and no human review counts as protection until it is shown with evidence to stop errors. The best reason against it is 204: there, a person did see it. That is why reviewing is not forbidden; what is forbidden is using the signature as proof that it is safe. I would change my mind if a test with errors planted on purpose showed that the reviewer stops almost all of them.

“It depends” is not enough: you have to say on what, and what you would do with this rule.

## 8. The rowing club

The member is not right, given what is known. Teresa sees the facts, has the minutes and her “No” stops it. Not having rejected any does not show that she does not look: the agent may always have been right. It does not show that she looks, either. **That is not known.** At the plant, on the other hand, the log shows what was missing in each case.

To find out, every so often she is sent a proposal that is wrong on purpose, telling her beforehand that this will happen a few times and without the sign really changing. If she stops them, the review works. You can also look at how long they are open, but that only tells you whether she *could* look.

The member would be right if the sign turned green by itself when she does not answer, if the screen did not show the wind, or if all eight proposals arrived together five minutes before opening.

> **Source:** Article 14 of [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689), EUR-Lex; §4.1 of [The flaws of policies requiring human oversight of government algorithms](https://arxiv.org/abs/2109.05067), by Ben Green, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en); pages 50 to 52 of [Moral Crumple Zones](https://estsjournal.org/index.php/ests/article/view/260), by Madeleine Clare Elish, link only. Changes: summary. The case, the redesigns and the answers are our own.
