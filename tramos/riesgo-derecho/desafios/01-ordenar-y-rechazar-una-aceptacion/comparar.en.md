---
original: 9176b960f602
---

It has the results, an answer that is enough, and what each objective needs to be “achieved”. If you use an assistant, it also helps you review what it tells you.

The calculations, the orders and the rules the sheet breaks are fixed. In the rest there is **one** answer that is enough, not the only one.

## 1. What the deliveries depend on

**The lists:**

| Line | Result | Why |
| --- | --- | --- |
| F1 and C1, orders program and agent | They go in, in two rows | The agent enters and the program stores. Each can fail on its own |
| F2, internet | It goes in | Without the internet the program cannot be used |
| F3 and C2, technician and their account | They go in, together or apart | The technician repairs the labels computer and can get into it |
| F4, hosting | Something has to be found out | What is used there. Ask Irupé, who pays the bills, before 30 July |
| F5, coffee and water | It does not go in | If it is missing, the deliveries leave all the same |

**No line of their own:** the labels computer and the van. The van appears nowhere because it is already paid for. The printer, the paper, the labels or the bottles are fine too.

**If it fails today:**

| What | At 8:30 | At 10:30 | Who answers for it (proposal) |
| --- | --- | --- | --- |
| Orders program | They stop until it is back: there is no list | They continue as usual: the list is already printed | Olga |
| Internet | They stop until it is back | They continue as usual | Irupé, who signs the contract |
| Labels computer | They stop: the repair takes 8 hours or more | They stop | Casimiro |
| Agent | They continue in part: Olga enters by hand and they leave two hours later | They continue as usual | Olga |
| Account `tecnico` | They continue as usual, unless the labels computer also breaks down | They continue as usual, with the same exception | Casimiro |

**Also enough:** “they continue in part” for the program or the internet at 8:30, if you say that some orders may already have been entered or that it comes back in time to leave later. For the labels computer at 10:30, “they continue in part” is fine, if you say that what was already labelled can leave. And another person who answers, if they are in line 5. The agent, the technician, the provider or “systems” are not enough: none of them decides for the factory.

Objective 1 is “achieved” if:

- [ ] each line has one of the three results, and the hosting has what to find out, who to ask and a date before 30 July;
- [ ] the coffee does not go in, with your reason;
- [ ] you named two things without a line of their own;
- [ ] the ten answers in “if it fails today” match, or fall under “Also enough”;
- [ ] each of the five has someone from line 5, and it is clear that it is a proposal.

## 2. Put the risks in order

**C, rewritten:** “Because someone gets hold of the password of `tecnico`, they get into the labels computer and delete the files, and the deliveries are stopped for 40 to 100 hours”. On 31 December you can say whether someone got in and deleted. “We were hacked” is open to argument.

**The calculations:**

| Risk | Times a year | Hours each time | Hours a year | Worst case |
| --- | --- | --- | --- | --- |
| A | 2 to 4 | 4 + 4 = 8 to 6 + 6 = 12 | 2 × 8 = **16** to 4 × 12 = **48** | **12** |
| B | 10 to 14 | 1 to 3 | **10** to **42** | **3** |
| C | 10 ÷ (40 × 5) = 0.05, once every 20 years | 40 to 100 | **2** to **5** | **100** |
| D | 20 to 30 | 3 to 4 | **60** to **120** | **4** |

**By hours a year:** D first, because its minimum, 60, is above everyone else’s maximum. C last: its maximum, 5, does not reach anyone’s minimum. Between A and B **it is not known**: 16 to 48 and 10 to 42 overlap. Writing down for a few months how many hours each internet cut and each breakdown costs would decide it: today the ranges are wide.

**By the worst case:** C (100), A (12), D (4), B (3). The one that was last comes first. A single time of C is more than two weeks of work with no deliveries, and that cannot be seen in an average.

**Also enough:** another piece of data that narrows the range of A or B. For C, the fact that it has never happened at the factory does not make it zero.

Objective 2 is “achieved” if:

- [ ] your C has a cause, an event and a consequence, and it is possible to say whether it happened;
- [ ] the calculations match. In A you added the repair and the measuring;
- [ ] D goes first, C last, and between A and B you wrote “it is not known”, with a piece of data that would decide it;
- [ ] the order by the worst case is C, A, D, B, and you said what it shows.

## 3. What changes and what is left

| Measure | Risk | What it changes | Does it count today? |
| --- | --- | --- | --- |
| M1 | A | The consequence: it breaks down all the same and costs less | **No.** It arrives on 6 September. The row is “in treatment” |
| M2 | D | The event: the agent still misunderstands, and the wrong order is not entered | Yes |
| M3 | C | The event: with the password in other hands, almost always nobody can get in | Yes, but nobody knows how much |
| M4 | C | The consequence, and only in money. The deliveries are stopped for the same hours | Yes, for the money. It lowers neither the times nor the hours |

**Also enough:** “the cause” in M3, if in your scenario the cause is that the account is always open. The same in M2, if your cause is that nobody looks at the doubtful orders.

**What is left today:**

| Risk | Times a year | Hours each time | Hours a year | Worst case |
| --- | --- | --- | --- | --- |
| A | 2 to 4 | 8 to 12 | 16 to 48 | 12 |
| B | 10 to 14 | 1 to 3 | 10 to 42 | 3 |
| C | No more than 0.05. How much less is not known | 40 to 100 | No more than 2 to 5 | 100 |
| D | 6 to 8 | 3 to 4 | **18 to 32** | 4 |

**The new order:** D is no longer first. Now A, B and D overlap, and among the three it is not known. C is still last.

Objective 3 is “achieved” if:

- [ ] each measure has its risk and the part it changes, and that matches the cause you wrote;
- [ ] M1 lowers nothing today;
- [ ] you said that the insurance does not lower the hours with the deliveries stopped;
- [ ] what is left matches, and for C you said that the number for M3 is missing;
- [ ] in the new order, D no longer goes first, and among A, B and D it is not known.

## 4. Casimiro’s sheet

**Why it is not valid:**

| Rule | What fails |
| --- | --- |
| **R3** | It split a single cause into two rows. When the computer breaks down both things happen: that is 6 + 6 = 12 hours |
| **R1** | With 12 hours only Irupé accepts. Casimiro can go up to 8 |
| **R2** | It counts the new computer, which is not there today |
| **R4** | “Until the new computer arrives” is not a date. And it does not say what forces it to be looked at sooner |

**What it does well:** it names the risk, says how many times it happens, gives a reason, and says who accepts and on what day. Whether the reason is a good one is for Irupé to discuss; having it there is already something.

**An acceptance that can be signed:**

> **Risk:** the labels computer breaks down, we cannot print and the batch numbers are lost.
> **What is left today:** 2 to 4 times a year, 8 to 12 hours with the deliveries stopped each time. 16 to 48 hours a year.
> **Reason:** the second computer arrives on 6 September, and renting another until then costs more than waiting.
> **Accepted by:** Irupé, who runs the factory. Signature and day: pending.
> **Until:** 30 September 2027.
> **Looked at sooner if:** the new computer is delayed, there is another breakdown or one goes over 12 hours.

Any date up to 12 January 2028 is fine. An acceptance that adds a measure for today, such as copying the batch numbers on paper, is also enough, if it does not count as done what has not been done yet.

**Nobody can accept C.** Its worst case is 100 hours, and R1 stops at 40. Happening rarely does not change the worst case, and the insurance pays but does not deliver. A measure that lowers the hours: copying the labels and the batch numbers every night to a disk that is then unplugged, and testing now and then that they can be recovered. Until it works and it is known how many hours are left, C is “in treatment”.

**What is not enough:** closing the account `tecnico` better. It lowers the times, not the hours.

Objective 4 is “achieved” if:

- [ ] you named the four rules with their fact and, for R4, the two things that are missing;
- [ ] you said something the sheet does well;
- [ ] your acceptance has the pieces of R4 in a single row, with 12 hours as the worst case, a possible date and Irupé’s signature pending;
- [ ] about C you said that it cannot be accepted, because of the 100 hours, and proposed something that lowers the hours.

## What to do next

- **All four objectives are “achieved”:** the challenge is complete.
- **One is “not yet”:** fix that part and go through its list again.
- **If you use an assistant and it says something else,** look for the line of the case it relies on. If it is not there, the assistant is wrong. If it only prefers another decision, nothing changes.
- **To test yourself another day:** suppose the second computer has arrived and has been tested. Work out what is left of A and say who can accept it.

> **Source:** the case, the numbers and the answers are our own.
