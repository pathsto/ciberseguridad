---
original: 2dad636421e7
---
# Rehearse the plan and put it on paper

## Two ways to check it

The sums tell you whether the plan makes it **on paper**. You still need to know whether someone can follow it.

- **Test:** something is really done and measured. Restoring the backup in a separate place, with a clock, tells you how long it takes.
- **Tabletop exercise:** you describe an invented failure and walk through the plan, without touching any system. It shows what is not written down.

One does not replace the other. The tabletop exercise does not prove that the backup can be restored in an hour: only that the plan says so. The test does not show that nobody knows who to call.

You can do the exercise on your own, with a **clock made of cards**. Each card brings a time and some news. Before turning over the next one, answer:

1. Which line of the plan says what to do now?
2. Is what that line uses working at this moment?
3. What time is it when it finishes?

If there is no line, or if it uses something that is down, you found a gap. Write it down and carry on: the plan is corrected at the end.

## What the plan needs in order to be used

Fictional case, the same workshop. The plan says: “Call the person who maintains the network”. The phone number is in the schedule, and the schedule is what went down.

It is the easiest gap to miss, because on a normal day everything is at hand. Question 2 finds it. It also keeps you from exaggerating: if something is stored in a system that **comes back before** it is needed, it does not hold anything up.

## A sheet that can be read without any systems

The plan goes on a printed sheet. It has to be enough to get started even if nothing works:

- who decides that it starts, who gets called and who replaces each person;
- the two limits, the order and the hours;
- where the backups are and where the key to open them is kept;
- what gets written on paper in the meantime;
- how people are told, by a means that works during the failure;
- how you know it is over;
- a date, and when it will be looked at again.

**The key is not written on the sheet.** What you write is where it is and who can open it. The sheet also has people’s phone numbers: it is kept in two or three known places, not on the noticeboard.

It is rehearsed again every so often and when something changes: a person, a system, a supplier. Phone numbers go out of date sooner than the rest.

## To take away

1. There are two limits: how long the service can be down and how much work can be lost. They are decided by whoever answers for the service, looking at the harm.
2. Time is added up along the chain, until what was written on paper has been entered.
3. What gets lost depends on how often you back up, not on how fast you recover.
4. A plan is useful if it can be followed when everything else is down. That is what you rehearse.

> **Source:** tests, tabletop exercises and plan reviews are summarized from [SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf), §§3.5 and 3.6, pages 27 to 32, by NIST, in English, [public domain in the US](https://www.nist.gov/open/license#techpubs). Changes: summary. The guide describes the tabletop exercise as a group discussion; doing it on your own with cards, the three questions and the contents of the sheet are our own.
