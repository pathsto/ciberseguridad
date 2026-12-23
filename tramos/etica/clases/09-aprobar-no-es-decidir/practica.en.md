---
original: c871c653f3ab
---
# The shift with 240 approvals

The practice adds up to 150 minutes in eight parts. You can stop at the end of any of them: “To pick up again” says what to keep. If you do it in two sessions, the best place to stop is after part 4.

**Help allowed: documentation** in part 1: the three texts, a dictionary or a translator if you need one. In the others, **no help**: paper, a calculator, your notes and the readings. Everything is free and needs no account.

The case is fictional. Do not use data from real people. This is not legal advice.

## 1. Read three texts (40 min)

Read only these parts:

- **[Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689)**, in English: Article 14(4). Search the page for “effectively overseen by natural persons”: it is the beginning of the article.
- **[The flaws of policies requiring human oversight of government algorithms](https://arxiv.org/abs/2109.05067)**, by Ben Green, in English: §4.1, with its three parts. Open “View PDF”: it is on pages 7 and 8 by the printed number. Stop where 4.2 begins.
- **[Moral Crumple Zones](https://estsjournal.org/index.php/ests/article/view/260)**, by Madeleine Clare Elish, in English: “Discussion”, pages 50 to 52, up to “Robots on the Road”. It talks about real accidents with deaths.

| In the texts | What it means |
|---|---|
| *override* | To depart from what the system proposes |
| *rubber stamping* | Approving without reviewing |
| *omission / commission errors* | Not acting because the system gave no warning / following wrong advice |
| *outcomes* | Results |
| *Therac-25* | A radiation therapy machine that gave excessive doses because of a software failure |
| *TMI* | Three Mile Island, a nuclear power plant in the United States that had an accident |

Answer in your own words and write down where each answer comes from:

1. Which five things does the person who oversees have to be able to do, according to Article 14(4)? Next to each one write information, time or power. Which of the three conditions is not named?
2. According to Green, why is a rule that only forbids “solely” automated decisions easy to get around?
3. Green names three requirements of “meaningful” oversight. What are they, and what problem does he see in each one?
4. What finding does Green cite that goes against his general idea?
5. Compare Therac-25 and TMI according to Elish: what did the operators know and what did they lack in each case?

**If a page does not open**, go on with the others and with reading 3, and write down what you could not check.

**To pick up again:** keep the five answers.

## 2. The sheet and the calculation (10 min)

A fictional dairy plant uses an agent that proposes changes to accounts and access. This is **the sheet**:

1. Each change waits for Rocío to press “Approve”. She works alone, from 14:00 to 20:00. Breaks are separate: the six hours are for reviewing.
2. Reviewing a proposal properly, whatever its type, takes **four minutes**: seeing the fact that is needed, comparing it with the proposal and deciding.
3. Proposals open one at a time and cannot be skipped. Rocío sees only what the screen shows: she cannot look anything else up.
4. For alerts, emails, renewals and new access, “Reject” always works. For blocks, deletions and changes to the plant network, Julián, the plant manager, has to enable it. He answers right away, but he leaves at 17:00. After that there is nobody to ask.
5. Anything left unanswered is done automatically at 20:00.

Yesterday’s shift, by type of proposal:

| Type | How many | Fact needed to review it | If it is undone later |
|---|---|---|---|
| Close a repeated alert, the same as another one that a person already reviewed that week | 120 | What triggered it and when the previous one was reviewed | It is reopened with one click |
| Set aside a suspicious email | 66 | Who sent it and why it looks dangerous | It is returned with one click. It arrives late |
| Renew for one week an access that already existed | 24 | Who uses it and what they still need it for | It is cut off with one click. That person could already see the same things |
| Give a new access | 12 | Who asked for it and what for | It is cut off with one click. Whatever was copied has already been copied |
| Block an account (of the 10, 3 are used by machines) | 10 | Who or what uses it, and what it did | It is unblocked with one click. Meanwhile, nothing that depends on it works |
| Delete an account and everything it stores | 6 | What it stores and whether there is another copy | It cannot be undone |
| Change the network that connects the plant’s machines | 2 | Which machines it reaches and how to go back | It can be changed back. Meanwhile, a machine may be left stopped |

Rocío approved all 240. Before calculating, write down how many you think she could review properly. Then work out:

1. How long did she have for each one, on average?
2. How many hours would it take to review all 240 properly?
3. How many complete reviews fit in the shift? How many proposals are left out?
4. In the first hour she approved 30, and in the last one, 45. How long did she have for each one in those two hours?

**To pick up again:** keep your prediction and the calculations.

## 3. Mark twelve approvals (25 min)

Management picked out these twelve. “Open” is the time between the proposal appearing and Rocío pressing “Approve”.

| No. | Time | Type | Everything the screen showed | Open |
|---|---|---|---|---|
| 12 | 14:21 | Alert | Three wrong passwords at checkout 2. Same as Monday’s, which Rocío reviewed | 4 min 30 s |
| 25 | 14:47 | New access | Customer orders, for Nadia. The head of sales asked for it: Nadia starts in that area today | 5 min |
| 38 | 15:13 | Renewal | Delivery spreadsheet, for Bruno. Still covering a colleague’s vacation | 40 s |
| 71 | 16:06 | Email | Suspicious email for the administration office | 4 min 10 s |
| 96 | 16:41 | Deletion | Test account. Stores two sample files. Another copy: yes | 4 min 20 s |
| 118 | 17:17 | New access | Pay slips, for L. Ferreyra | 35 s |
| 133 | 17:41 | Plant network | The office will be able to see the four scales. Does not touch other machines. To go back, the previous rule is restored | 6 min |
| 160 | 18:14 | Block | Account srv-02. It logged in at 3:10 in the morning | 50 s |
| 177 | 18:38 | Alert | Expired card at the warehouse door. Same as Tuesday’s, which Rocío reviewed | 20 s |
| 204 | 19:12 | Deletion | Account laboratorio-viejo. Unused for 90 days. Stores three years of milk tests. Another copy: no | 4 min 5 s |
| 219 | 19:31 | Block | Account of Damián, from deliveries. It sent 300 emails in one minute | 1 min 10 s |
| 231 | 19:48 | New access | Warehouse cameras, for Mirta | 15 s |

On 204, Rocío left a note: “There are three years of tests here. Can anyone stop this?”

Mark each one with the letters that apply. It can have more than one, or none:

- **D, without the data:** the screen did not show in full the fact that the sheet requires for that type.
- **T, without time:** it was open for less than four minutes.
- **N, without being able to say no:** at that time, “Reject” did not work for that type and there was nobody to ask. It counts even if the proposal seems good to you.

Next to each letter write down the cell or the line of the sheet that shows it. Your opinion on whether it was right to approve does not go in this table.

**To pick up again:** keep the table with the letters.

## 4. What came out the next day (12 min)

Before reading on, choose the three that seem most dangerous to you and write down why.

> - **118.** L. Ferreyra works in deliveries and nobody had asked for that access. It was cut off in the morning, but by then L. Ferreyra had copied the pay slips of the whole staff.
> - **160.** The account was used by the alarm of cold room 2, which logs in by itself every night. The room warmed up, the alarm could not give warning and the milk had to be thrown away.
> - **204.** The only copy of the tests was deleted.
>
> The other nine were fine. Among the 228 that are not on the list there was no serious error.

1. For each of the three, what did Rocío lack?
2. Fill in with “yes” or “no”: **could** she have noticed the error and stopped it if only one thing changed? Everything else in that row stays the same, including how long it was open, except in the first column. Write “yes” only if, with that change, all three conditions are met in that row: the screen shows the fact, it was open for four minutes or more and she can say no.

| No. | She was only given four minutes | She was only shown the fact | She was only able to reject |
|---|---|---|---|
| 118 | | | |
| 160 | | | |
| 204 | | | |

3. 231 turned out fine. Does that show that Rocío reviewed it?
4. Management writes: “All three carry Rocío’s approval: it was human error.” Answer them in four lines, without saying who is responsible for everything: only what she could stop and what she could not.

**To pick up again:** keep the table and your answer to management.

## 5. Redesign the control (28 min)

Tomorrow 240 proposals arrive, with the same number of each type. Inés, the systems manager, agrees to let you change:

- what the screen shows: the missing facts exist and can be displayed;
- who can press “Reject”;
- what happens to anything nobody answers;
- what the agent can do on its own, and what it is not given.

She cannot add people or hours. The four-minute review cannot be shortened either. If a task **is not given to the agent**, Rocío does it by hand and it takes her **ten minutes**, review included.

Make a table with the seven types:

| Type | Destination: waits, sample or not given | What the screen shows | Who can say no, and what happens if nobody answers | How many Rocío looks at | Minutes |
|---|---|---|---|---|---|

You can split a type in two. Wherever you use a sample, write how it is chosen and what is done if an error turns up. Below the table, write a reason for the destination you found hardest to decide.

Before adding up, write down whether you expect it to fit in the shift.

**To pick up again:** keep the table without the total.

## 6. Check it against the same log (10 min)

Your redesign is finished when you can tick all five:

- [ ] The quantities of the types add up to 240.
- [ ] The minutes add up to 360 or less. I counted four for each proposal Rocío looks at, before or after, and ten for each one she does by hand.
- [ ] 118, 160 and 204 go through Rocío **before** they are done. A sample does not count: it is looked at afterwards, and that one may not be drawn.
- [ ] In all three, Rocío sees the fact that was missing, has four minutes and can say no at that time.
- [ ] For anything that waits for permission, if nobody answers, it is not done.

If one is not met, change just one thing in the table and go through all five again. If it does not fit in the shift, do not shorten the review: change a destination.

**Then, a different day.** 20 new accesses arrive instead of 12, and everything else is the same. How many minutes does it add up to now? If it no longer fits, what would you move first?

## 7. Require it or not count on it? (15 min)

A fictional town council is discussing this rule: “Every agent the town uses must have a person who approves each action.”

1. Write the best version of **“it must be required: it is a safeguard”** and the best version of **“it reassures without protecting”**. Four lines each, with the same care. Each one with a fact from Rocío’s shift and an idea from the texts.
2. Decide. In eight lines: whether you would vote for the rule, change it or reject it; the strongest reason of the other position and what you answer; and which fact would make you change.

**Check it:** cover your conclusion and read the reasons. If they would work just as well for the opposite position, the one that decides is missing.

## 8. One more, without a guide (10 min)

Fictional case. A rowing club uses an agent that proposes whether the river is open for going out. It decides with the water level and the wind. Teresa, who runs the dock, receives eight proposals spread over the day. The screen shows her the level, the wind and the club’s limits. Reviewing one takes three minutes, and she has them. If she presses “No”, the sign stays red. If she does not answer, it does too. In three months she has not rejected any.

A member says: “She approves everything. It is a rubber stamp, just like at the plant.”

Answer them in five lines. Say what is not known and how you would find out without waiting for an accident. Then change one fact so that the member is right.

Before opening the solution, mark the answer you are least sure of.

> **Source:** the three texts are [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689), EUR-Lex; [The flaws of policies requiring human oversight of government algorithms](https://arxiv.org/abs/2109.05067), by Ben Green, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en); and [Moral Crumple Zones](https://estsjournal.org/index.php/ests/article/view/260), by Madeleine Clare Elish, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en): link only. The case, the numbers and the instructions are our own.
