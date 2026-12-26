---
original: 83664fce488f
---
# What a reviewer needs

An approval shows that someone pressed a button. To know whether that person **could stop an error**, you have to look at something else: what they had to work with when they pressed it.

In this class, an **agent** is a program that decides on steps and proposes or makes changes in a system. A person who reviews it can stop it if they have three things:

| Condition | It is met if… |
|---|---|
| **Information** | Before answering, they see the fact that makes the error noticeable |
| **Time** | They have as long as it takes to look at that fact and decide |
| **Power** | They can say no, and then the action does not happen |

If one is missing, we call that approval a **rubber stamp**: the person’s name stays in the log, but that approval does not show that they could notice the error and stop it.

Two things to be careful about:

- **A good result does not prove that someone reviewed it.** The agent may have been right.
- **Having all three does not guarantee that the error is noticed.** People tend to trust what an automatic system proposes too much. That is called **automation bias**. The three conditions say that it *could* be stopped, not that it was going to be stopped.

It is a criterion put together for this class with ideas from several sources. It is not the law of any country, and none of this is legal advice.

## A worked case

Fictional case. A theater uses an agent that proposes refunding tickets. Omar approves or rejects. This is all that is known:

1. On Saturday he approved 60 refunds in one hour.
2. Reviewing one properly takes two minutes.
3. The screen shows the name and the amount. It does not show whether that person already went into the auditorium, which is what decides whether a refund is due. Omar has nowhere to see it.
4. “Reject” always works, and then the money does not go out.

**The time calculation.** It is three short divisions or multiplications:

- *How long he had for each one, on average:* 60 minutes ÷ 60 refunds = **1 minute**.
- *How long all of them would take:* 60 refunds × 2 minutes = 120 minutes = **2 hours**.
- *How many complete reviews fit:* 60 minutes ÷ 2 minutes = **30**.

**The three conditions:**

- **Information: no.** Whether the person went into the auditorium is missing.
- **Time: not enough for all of them.** 30 reviews fit and he approved 60. Be careful with the average: it does not say how long one particular refund had. For that you have to look at how long *that one* was open. It is the same with any average: if 100 requests were reviewed over five shifts, that does not prove that 20 were reviewed on Tuesday. To state that, you have to look at Tuesday.
- **Power: yes.** He can reject, and the rejection counts.

It is a rubber stamp. Now the test that matters: **is it enough to fix just one thing?** If he is given two hours, Omar looks calmly at a name and an amount. He still does not see what gives the error away. If he is only shown who went in, he can notice it in the ones he gets to look at, and he does not get to all of them. Both fixes are needed.

> **Source:** the conditions bring together ideas from two texts. Understanding what the system does, knowing that people tend to trust it too much, and being able to disregard or stop it: Article 14(4) of [Regulation (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689), EUR-Lex; Article 26(2) also requires the person who oversees to have competence, training and authority. Operators who did not have sufficient information or authority to correct a failure: page 51 of [Moral Crumple Zones](https://estsjournal.org/index.php/ests/article/view/260), by Madeleine Clare Elish, in English, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.en): link only. Article 14 does not name time: that condition, the table and the case are our own.
