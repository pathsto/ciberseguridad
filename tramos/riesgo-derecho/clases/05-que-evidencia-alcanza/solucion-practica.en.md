---
original: 59e603c286cb
---
# Solution: four controls at the language school

Your words may be different. What has to match are the types, the numbers, the dates and what each piece of evidence does not show.

## 1. The two sources

1. Specifications (papers), mechanisms (equipment or programs), activities (tasks people do) and individuals (people). At the museum: the house rules, the alarm, setting it at closing time and the caretaker.
2. With the desired state or the behaviour that was expected. That is why it helps to write what has to happen first.
3. Coverage: it includes how many things are looked at. Depth is in how much detail.
4. Because many checks are a snapshot of one period, and threats, technologies and use change.
5. In operational, which maintains security while the system is in use. If you chose implementation, bear in mind that it looks at whether it was put in place properly, not at whether it still works months later.

## 2. The twelve pieces of evidence

| No. | Type | What it shows | What it does not show |
| --- | --- | --- | --- |
| 1 | Written down | That the rule has been there since 15 December 2025 | That any account was closed |
| 2 | Worked | That it was done for 4 leavers | What happened with the others; the person who manages the accounts chose them |
| 3 | Exists | That on 16 December the procedure closed an account and the system rejected it | Whether it was used with each leaver, and when |
| 4 | Exists | That on 16 December the daily backup was enabled | Whether it finished properly on any night |
| 5 | Worked | That on 28 of 30 nights the backup was completed | Whether any of them can be restored; what happened before 16 November |
| 6 | None on its own | What the person says | Which backup, which day and what it was compared with |
| 7 | Exists | That on 16 December the option was set for everyone | Whether each person was asked, and since when it has been like that |
| 8 | Exists | That on 16 December two teachers were asked for it | The other accounts and the other days |
| 9 | Worked | That from 1 to 15 December it was asked for in 409 of 412 sign-ins | Why it was not in 3; what happened before December |
| 10 | Written down | What the agent is allowed to do, according to its sheet | What it can really do in the system |
| 11 | Exists | That on 16 December the system did not let it approve a refund | Whether it could on another date |
| 12 | None on its own | What the supplier says | Who approved each refund |

That is 2 written down, 5 that exist, 3 that worked and 2 that are not enough on their own. The control with no evidence of the *worked* type is **D**.

**Where people usually hesitate**

- **2 is “worked”, and still says little.** They are real cases with a date. The problem is not the type, but that there are 4 and that the person who answers for the control chose them.
- **9 is also “worked”, even though it has failures in it.** The type says which question it answers. The result, here, is that it was not always done.
- **7 and 9 seem to contradict each other.** There does not have to be a mistake. The option may have been turned on after those sign-ins, or `p-06` may have an exception that the screen does not show. The evidence is not enough to know: it is a question to ask.
- **8 is “exists” and not “worked”** because the two teachers signed in for the test.

## 3. The twelve leavers

The totals are 12 and 12, and it looks as if everything matches. It does not: among the closures is `sala-2`, which does not belong to a person who left, and `p-28` is missing.

| Result | Accounts | Number |
| --- | --- | --- |
| Closed the same day | `p-09`, `p-12`, `p-14`, `p-17`, `p-20`, `p-21`, `p-24`, `p-25`, `p-31`, `p-33` | 10 |
| Closed later | `p-18`: from 27 May to 5 June, 9 days | 1 |
| Still open | `p-28`: its last day was 30 October. On 16 December it had been open for 47 days | 1 |

The four cases in evidence 2 were true. They did not show the two failures, and the review had no way of finding out by looking only at those four.

If you expected all 12 to be properly closed, look at what led you there: the rule, the four cases and the test sound like a lot, but between the three they cover 4 leavers.

## 4. The draw

1. 12 × 11 × 10 × 9 = 11,880. Each group of four was counted 24 times: 11,880 ÷ 24 = **495**.
2. Without `p-18` and `p-28` there are 10 leavers left: 10 × 9 × 8 × 7 = 5,040, and 5,040 ÷ 24 = **210**.
3. 210 ÷ 495 = 0.424: about **42 out of every 100**. Even an honest draw would hide both failures many times.
4. **No.** The 42% assumes that every group of four had the same chance. Here someone chose. It is not known how, so there is no percentage.
5. Both, no: only one leaver is left out, so at least one of the failures appears. One can stay hidden.

## 5. The four conclusions

| Part | A. Closing | B. Backups | C. Second factor | D. Agent |
| --- | --- | --- | --- | --- |
| Period | 1 January to 15 December 2026 | 16 November to 15 December 2026 | 1 to 15 December 2026 | None: one test, on 16 December 2026 |
| Cases | 12 of 12 leavers | 30 of 30 nights | 412 of 412 sign-ins | 0 real refunds; it is not known how many there were |
| Found | 10 the same day, 1 after 9 days and 1 open | 28 backups completed and 2 with an error | It was asked for in 409; in 3, all from `p-06`, it was not | That day the system did not let it approve |
| Not known | Whether anyone signed in with `p-18` or `p-28` after the last working day | Whether the backups can be restored | Why `p-06` was not asked for it; how it was before December | Whether it approved any earlier |

Three things to look at in yours:

- **In A, part of the doubt can be narrowed down.** The log in evidence 9 has every sign-in from 1 to 15 December. Looking at it account by account shows whether anyone used `p-28` on those days. For earlier dates you have to ask for more.
- **B has two halves.** The sentence says that a backup is made and that it can be restored. The log only talks about the first. For the second you would have to restore one and compare it, or find the record of the one that was restored this year.
- **D is neither wrong nor right.** The data is missing. You can ask for the list of approved refunds, with who approved each one, and get the total from somewhere else, for example from the bank transactions.

**What cannot wait:** the `p-28` account is still open. The person who manages the accounts is told today so that they close it, and the log of its sign-ins since 30 October is kept. Starting with `p-06` is also valid, if you explain which risk worries you. What is not valid is finishing the report first and telling someone afterwards.
