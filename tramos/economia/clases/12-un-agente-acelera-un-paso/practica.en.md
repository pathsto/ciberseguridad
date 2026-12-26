---
original: 3a3733473397
---
**Help allowed:** no help. Use paper, a calculator, a spreadsheet if you like and this class’s readings. In part 1 you open three pages and you can use a dictionary. Write each prediction before doing the calculation.

# Ninety requests per day (138 min)

**Fictional case.** At a chain of cinemas, whoever needs to get into a folder or a program makes a request. One person sorts it. Another drafts the reply, with the right permissions. Another reviews it. The last one sends it, and with that the permission is granted. They want an agent to do the drafting. You have to say what will change in the whole process.

You can stop at the end of part 4 and carry on another day. Save the fact sheet, your tables and your predictions.

## The fact sheet

| Step | Can do per day |
| --- | --- |
| Sort | 120 |
| Draft | 60 |
| Review | 75 |
| Send | 200 |

1. 90 requests come in per day, every day.
2. What a step finishes reaches the next one that same day.
3. In each situation, day 1 starts with every queue empty, unless stated otherwise.
4. The reviewer has 375 minutes per day and takes 5 per reply: that’s where the 75 come from.
5. Only whole replies count. One that can’t be finished that day is started the next day.
6. The numbers are made up.

## 1. What each study lets you claim (28 min)

**First,** open [Bottleneck (production)](https://en.wikipedia.org/wiki/Bottleneck_(production)), on Wikipedia, and read only the first paragraph.

1. What does the bottleneck determine, according to the text?

**Then,** read the abstract of [Generative AI at Work](https://arxiv.org/abs/2304.11771). Words that help: *staggered introduction*, not everyone got it at the same time; *issues resolved per hour*, cases resolved per hour; *heterogeneity*, the effect changes a lot from one person to another.

2. What happened with those who had the most experience?

**Lastly,** read [METR’s February 2026 report](https://metr.org/blog/2026-02-24-uplift-update/), from the start to “Selected developer quotes”. Words that help: *speedup*, how much faster it gets; *confidence interval*, the range of values compatible with the data; *selection effects*, those who take part aren’t like those left out; *lower bound*, the real value is probably higher. A speedup of −18% means the tasks took 18% less time.

3. Which two things did some people stop doing, and which way does that push the result?
4. What does the team believe about 2026, and how strong does it say its evidence is?

Complete the table:

| Study | Who and when | What it measured | A sentence it allows | A sentence it doesn’t allow |
| --- | --- | --- | --- | --- |
| Generative AI at Work | | | | |
| METR, first study (2025) | | | | |
| METR, February 2026 report | | | | |

The row for METR’s first study is completed with reading 3. If an abstract doesn’t say when, write “it doesn’t say”: that’s information too.

**Check it:** each allowed sentence says who and what was measured. If you take that out and it still sounds fine, it says too much.

**If a page doesn’t open,** write that down and use reading 3, which has the data from the last two. Wikipedia’s first paragraph says it’s a process in a chain whose limited capacity reduces the capacity of the whole chain, and that it leads to stalls and build-ups.

## 2. Before the agent (18 min)

1. Without calculating, predict how many requests come out per day and where the queue builds up.
2. Go through the first day. At each step, what comes out is the smaller of what it has to do and what it can do:

| Step | Arrive | Can do | Come out | Queue left |
| --- | --- | --- | --- | --- |
| Sort | 90 | 120 | | |
| Draft | | 60 | | |
| Review | | 75 | | |
| Send | | 200 | | |

3. Follow the drafting queue on days 1, 2, 3 and 10, with these columns: yesterday’s queue, arrive, come out, queue left.

**Check:** in each row, yesterday’s queue plus what arrives equals what comes out plus the queue left. And over the ten days, the 900 requests that came in are the ones that came out plus the ones left in all the queues. If it doesn’t match, see whether day 2 started with the queue from day 1.

## 3. The agent drafts (22 min)

The agent drafts 400 replies per day. For now, reviewing still takes 5 minutes.

1. Predict how many requests come out per day.
2. Redo the table of the four steps and the queue table, now at the step where it builds up. How many requests are waiting after ten days, and where?
3. By how much was what drafting can do multiplied? And what comes out?
4. Instead of the agent, someone offers a program that sends 2,000 per day. How many would come out?
5. The agent might arrive when there’s already a queue. Suppose it starts at the end of day 10 of part 2. How many requests are waiting ten days later, and where? Careful: on the first day the agent can draft up to 400.

If you like, build the sheet. Sorting and sending never hold things back with these numbers, so two steps are enough. Put in B1 the ones that arrive per day, in B2 what drafting can do and in B3 what reviewing can do. Row 5 has the headings. Row 6 is day 1:

```text
A6  1            Day
B6  0            Yesterday's queue, drafting
C6  =$B$1        Arrive at drafting
D6  =B6+C6       To draft
E6  =$B$2        Can draft
F6  =MIN(D6:E6)  Come out of drafting
G6  =D6-F6       Queue left, drafting
H6  0            Yesterday's queue, reviewing
I6  =F6          Arrive at reviewing
J6  =H6+I6       To review
K6  =$B$3        Can review
L6  =MIN(J6:K6)  Come out of reviewing
M6  =J6-L6       Queue left, reviewing
```

In row 7, the day is `=A6+1`, and yesterday’s queue is the one that was left: B7 is `=G6` and H7 is `=M6`. The other columns are copied from row 6. Then copy row 7 down to row 15, which is day 10.

**Check the sheet** with other numbers before trusting it: 10 arrive, drafting can do 4 and reviewing can do 3. On day 10 there have to be 60 left in the drafting queue and 10 in the reviewing one, and column L has to add up to 30. The three add up to 100, the ones that came in.

## 4. Reviewing takes longer (14 min)

They timed it. Reviewing a reply by the agent takes **7 minutes** instead of 5. The 375 minutes per day are the same.

1. Predict: will more or fewer requests come out than before the agent?
2. Work out how many are reviewed per day, how many come out and how many are waiting after ten days.
3. From how many minutes per reply does less get finished than before the agent? Check it: with exactly that number, the same as in part 2 have to come out, and with one tenth more, fewer.
4. With how many minutes per reply would everything that comes in be reviewed?

**To pick up later:** save how many come out and how many are waiting before the agent, with 5 minutes and with 7.

## 5. Three changes (24 min)

We carry on with the agent and with 7 minutes per reply. This is what’s known:

- The person who used to draft now has **300 minutes per day** free. They’d also take 7 per reply. Nobody measured whether they find the same errors.
- They tried the agent with 200 old requests. In **20** it had given one permission too many. The reviewer found those 20 and corrected them within the 7 minutes. It isn’t known whether they missed any.
- Of the 90 requests each day, **25** are to see salaries or customer data. Which ones they are is known from the moment they’re sorted.

The changes are:

- **A. Help with the review.** The person who used to draft uses their 300 minutes to review.
- **B. Review a sample.** Half are drawn at random and reviewed. The rest are sent without review.
- **C. Take in less.** Each day only as many are accepted as can be reviewed. The others are told to ask again another day.

1. Predict which one finishes more requests and which one risks more.
2. Complete the table, one change at a time:

| Change | Reviewed per day | Come out per day | Queue after ten days | What’s gained | What’s risked |
| --- | --- | --- | --- | --- | --- |
| None | | | | | |
| A | | | | | |
| B | | | | | |
| C | | | | | |

3. In A, how many minutes of help per day are enough for the queue not to grow?
4. In B, if the agent gets things wrong as it did in the trial, how many excess permissions would be granted in ten days?
5. In C, how many requests were left out in ten days? Did it finish more work than with no change?
6. Propose a better sample than the random draw, with the same 375 minutes and no help. Say how many of each kind it reviews and what can still happen.
7. Choose one of the three changes, or a combination, and write what fact would make you choose another.

**Check:** in each row, the review minutes don’t go over the ones available. And what comes in over ten days is what comes out plus the queue. In C only the accepted ones count as coming in.

## 6. What happens to spending (12 min)

Each of the four people costs 90 per day. The agent costs 40 per day. Nobody stops being paid or changes their hours.

1. Complete, with two decimals:

| Situation | Spending per day | Come out | Spending per finished request |
| --- | --- | --- | --- |
| Before the agent | | | |
| With the agent, 5 minutes | | | |
| With the agent, 7 minutes | | | |
| With the agent, 7 minutes and change A | | | |

2. In which rows is less spent per day than before? In which ones does each request cost less?
3. Someone proposes to stop paying for the position of the person who used to draft, with reviewing at 7 minutes. How much would be spent per day and per request? What happens to the queue and to change A?

## 7. The flaw reports, without guidance (20 min)

**Fictional case.** A company makes a program for gyms. Each day it gets 20 reports of possible security flaws. Each report passes through four steps, in order, with these daily capacities: sort, 25; reproduce, 12; fix, 8; publish the fix, 30. Reproducing is checking that the flaw exists. All the reports are about different, real flaws. The queues start empty and each person does only their own step.

There’s money for only one of these two things, and both cost 100 per day:

- **An agent that reproduces 100 reports per day.**
- **Half a day more of someone who fixes:** that step goes from 8 to 12.

Someone wrote:

> “The bottleneck is at reproducing: it’s where the queue grows most. With the agent we’ll fix more than twice as many. And since it does the work of several people, we’ll spend less.”

Decide what’s best if what matters is how many flaws end up fixed. Answer with your calculations which part of the note is true and which isn’t. Work out the queues after ten days with each option. Write what the company would still gain with the agent and one fact that would make you choose it, with its number.

Before opening the solution, write down which part of your calculation you’re least sure about.
