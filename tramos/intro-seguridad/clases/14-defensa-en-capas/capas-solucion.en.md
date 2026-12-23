---
original: 7e3a1ac35cfb
---
# Reference: layers and common causes

**Fictional case: La Hornalla.**

## Today's grid

| | Prevents | Detects | Response |
|---|---|---|---|
| 1 Deception | Empty. K2 has been started; K1 does not cover this event | Empty. K5 exists and nobody looks at it | Empty |
| 2 False payment | Empty: there is no record of how the notice is checked (Q3) | Empty. K9 is available and nobody compares | Empty |
| 3 Price | In part: K1, for anyone who has the leaked password. Also, the cook's account does not open management (C8, N5). There is no record of who else can write to the menu | K8 | Empty: there is no record of who corrects it or what is done about what was charged wrong |
| 4 Outage | Empty | K6, if the server is still running | K7 |
| 5 Loss | Empty | Empty | Empty. K4 has been started: nothing was ever recovered |

Rows 1, 2 and 5 have no filled cell. “Empty” says that nothing that counts is on record. It does not say that the app has nothing.

If in row 5 you put K6 under “Detects”, state when: if the list is lost and the page also stops responding. If it is lost without the page going down, there is no warning.

If you put K7 under “Response”, state what for: it is useful for taking new orders if the page went down too. It does not bring back the ones on the list.

## The two failures

| | Failure A: the server breaks | Failure B: someone misuses “hornalla” |
|---|---|---|
| The order list | Falls | Falls: they can delete it |
| K4 Copies | Falls: they are on the same server | Falls: that account opens them |
| K5 Login log | Falls | Falls: they can delete it |
| K6 Outage warning | Falls: the program lives there | Falls: they can stop it |
| K7 Kitchen sheet | Stays | Stays |
| K8 Price check | The sheet stays, with no page to compare | Stays: it shows a changed price |
| K9 Payments | Stays: it is at another company | Stays |

**The sentence.** The list, its copies, the login log and the warning are on the same server and depend on the same account: a single failure takes all four. For those two causes, the list and the copy count as one.

## The proposals

| Code | What it fills | What it shares the cause with |
|---|---|---|
| W1 | Row 5, response | Nothing on the server, if “hornalla” cannot delete there |
| W2 | Row 2, detect and response. You find out at closing time, when the order may already have gone out | Nothing on the server as far as the payments go. It needs the list to compare |
| W3 | Nothing new against A or B | Same server and same account as K4 |
| W4 | Row 4, detect also if the server goes off | Nothing on the server |
| W5 | Nothing: it is a request | — |
| W6 | Row 1, detect in part: it shows the account and the time, not who used it | The server and “hornalla”: whoever uses it can delete the login log |

W3 may help if a copy comes out damaged. It does not add a layer for the two failures you looked at.

**The choice.** **W1 goes first**: today a single failure wipes out the list and there is nothing left to recover it from. There are 30 minutes left and two good options:

- **W1 and W2.** It fills an empty cell: it gives row 2 a way to find out and a step to follow.
- **W1 and W4.** It covers the cell that failure A leaves empty: the warning stops depending on what it has to watch.

Both add up to two hours. With W1 and W6, also defensible because row 1 has no way to detect, ten minutes are left over; row 1 also has the key on Thursday. W2, W4 and W6 together fit and fill more cells, but the list is still lost with a single failure: they do not follow the rule.

## A possible note

> This week we leave a copy off the server and compare the payments at closing time. The copy is checked by recovering a test order; the comparison, with a signed sheet per day. Still empty are what to do if someone logs in with the manager's password and how to correct a changed price. The outside copy has to be looked after too: it is another place where someone can read the list.

## A common cause that is not a machine

K8 is done by the manager, who is the one who can change the prices. If she made the change, by mistake or on purpose, the person checking is the same one. It says nothing bad about her. The owner can look at the sheet one day a week.
