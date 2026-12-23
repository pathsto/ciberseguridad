---
original: c9a32cbe9a26
---
# The flaw in the receipts

The practice adds up to 160 minutes: 150 in six parts and 10 for comparing with the solution. You can stop at the end of any of them: “To pick up again” says what to keep. If you do it in two sessions, the best break is after part 3.

**Help allowed: documentation** in part 1: the texts and a dictionary or a translator. In the others, **no help**: paper, your notes and the readings. Everything is free and needs no account.

**It’s all on paper. Don’t test any system or send any report.** The program, the people and the libraries are fictional, and the addresses end in `.example`, reserved for examples. This isn’t legal advice.

## 1. Reading five texts (35 min)

Read only these parts:

- INCIBE-CERT’s **[Vulnerability Disclosure Policy](https://www.incibe.es/en/incibe-cert/about-us/vulnerability-disclosure-policy)**, in its English edition: from “Actions not allowed” to the two lists in “How to report a vulnerability?”. An example it gives for proving a flaw isn’t permission to test other people’s systems.
- OWASP’s **[Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)**: “Methods of Disclosure”.
- CERT/CC’s **[Public Awareness](https://certcc.github.io/CERT-Guide-to-CVD/topics/phases/public_awareness/)**: “Disclosure Decisions”.
- CERT/CC’s **[Troubleshooting](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/cvd_recipes/)**: the cards “Vendor stops responding” and “Evidence of exploitation for an embargoed report”.
- Project Zero’s **[Vulnerability Disclosure Policy](https://projectzero.google/vulnerability-disclosure-policy.html)**: all of it, it’s one page.

| In the texts | What it means |
|---|---|
| *vendor* | Whoever makes the program |
| *patch* | The fix |
| *embargo* | The agreement not to publish until a date |
| *in the wild* | Used against real people, outside a test |
| *provisional* | That it may change |
| *CVE*, *CNA*, *0day* | A flaw’s public number, who can assign it, and a flaw the vendor doesn’t know about yet. You don’t need them to answer |

Answer in your own words and note where each answer comes from:

1. At INCIBE-CERT, which two pieces of information are required in a report? Who does the publishing?
2. In “Disclosure Decisions”, what is publishing for? In which case might it not be needed?
3. In “Vendor stops responding”, what has to have happened before you can say the vendor isn’t responding?
4. What does CERT/CC say happens to the *embargo* if someone is already using the flaw?
5. OWASP also describes Project Zero’s rule. Where does it not match Project Zero’s page? Which one do you believe, and why?

**If a page doesn’t open**, go on with the others and with the class readings, and note what you couldn’t check.

**To pick up again:** keep the five answers.

## 2. Eight events in 120 days (35 min)

**Fictional case.** Renata runs a club’s library. She installed on her computer a copy of the program the library uses, to practise. The licence allows installing copies and testing them. She entered made-up readers and found a flaw.

**The sheet**

1. A receipt gives the name, phone number and books of whoever took out a loan. On Renata’s copy it can be opened **without signing in**, and changing the loan number in the address brings up someone else’s.
2. “Online receipts” can be turned off in Settings. With that off, the flaw doesn’t happen again on her copy. Loans keep working and the receipt is printed at the desk.
3. About 300 small libraries use the program. Only the vendor has the full list. There’s a public forum where many of them ask each other questions.
4. The vendor is a small company. It publishes an email address for flaws and offers no rewards. Renata has signed nothing with it.
5. There’s a coordinating team that takes cases like this one and accepts that whoever found the flaw may publish it.

**The events.** Day 0 is the day of the first report. At each event, Renata knows only what that row and the earlier ones say.

| No. | Day | What happens |
|---|---|---|
| 1 | 0 | Renata sends the report. An automatic reply arrives: “We’ve received it. Someone will answer you within ten days” |
| 2 | 12 | Nobody has written. Renata hasn’t written again either |
| 3 | 20 | Fabián, from the vendor, answers: he repeated the flaw and estimates the fix for day 75. He asks for nothing to be published until then, and Renata accepts that date |
| 4 | 62 | There’s been no more news since day 20. Renata wrote to Fabián on days 40 and 55, and nobody answered |
| 5 | 75 | Fabián apologizes. The fix fails in libraries with old data; he shows what’s missing, sends a test version and proposes day 110, with news every week |
| 6 | 82 | On the forum, two libraries report the same thing: someone called their readers pretending to be the library and named the books they had. One library’s log shows hundreds of receipts opened at night, one after another, without signing in |
| 7 | 96 | Version 4.3 comes out. On Renata’s copy the flaw no longer happens. The notes say only: “Improvements to receipts” |
| 8 | 120 | The vendor reports that 240 of the 300 libraries have updated. It has written twice to the other 60 |

Before starting, write down **on which day you think you’ll publish something for the first time**.

For each event choose one main action: **wait**, **insist**, **ask a coordinator for help**, **publish a warning without details** or **publish everything**. Build the table with the rows that follow covered up:

| No. | Action | The fact that decides it | Who is left exposed by that choice | What fact would make you choose another |
|---|---|---|---|---|

If you choose to wait, say until which day. If you choose to publish a warning, write in one line what whoever reads it can do today.

**If you get stuck on a row**, use the three questions from reading 3 in order and note which one stopped you.

**Check it with this list:**

- no fact in the third column is from a later day;
- every “wait” has a date;
- every publication says what whoever reads it can do;
- in no row does the last column say “nothing”;
- if you put the same action for events 5 and 6, you’ve reread what changed between the two.

At some events more than one action can be defended.

**To pick up again:** keep the prediction and the table.

## 3. Now, with a fixed deadline (25 min)

**The rule for this exercise**, similar to Project Zero’s: **everything** is published 90 days after the report, or 7 days after the first sign of use, whichever comes first, whether there’s a fix or not. Nothing is published before that date.

1. On which day does this rule publish in Renata’s timeline? Write out the calculation.
2. How many days pass between that publication and the fix on day 96?
3. If event 6 hadn’t existed, on which day would it publish, and how many days before the fix?
4. If the deadline were 60 days instead of 90, with all the events, on which day would it publish and how many days before the fix?
5. Next to your table, put what the rule does at each event. Mark **where they differ** and write, for each difference, who one protects and who the other protects.
6. Change one event: after day 20, Fabián never answers again and nobody uses the flaw. What does the fixed rule do? What would you do, and from which day? Who does the rule protect better in this case?
7. Write in four lines the best reason in favour of the approach you **don’t** prefer. Someone who does prefer it should be able to sign it.

One caution: if it’s published earlier, what follows could be different. The vendor could hurry, or more people could use the flaw. The calculation compares dates; it doesn’t prove what would have happened.

**To pick up again:** keep the calculations and the differences.

## 4. The first report (30 min)

Write the report Renata sends on day 0, in twenty lines at most. These are her notes, just as she took them:

> - 1 March, 4 p.m. Version 4.2, my computer, not connected to the club’s network.
> - Two made-up readers: Reader One and Reader Two. One loan each. Numbers 1 and 2.
> - Opened receipt 1 with my user. Signed out. Opened the same address again: it showed just the same!!
> - Changed the 1 to 2 in the address → got Reader Two’s, with phone and book. Not signed in.
> - Turned off “Online receipts”, in Settings → the address says “not available”. Turned it on again → it happens again.
> - It surely happens at the club’s library too (didn’t look). And in the old versions?
> - Can data be changed as well as seen? Didn’t test.
> - Contact: renata@correo.example

Then **cover the notes** and check the report against this list. Mark the sentence that meets each point:

- [ ] what was seen and what was expected;
- [ ] in which version and where it was tested;
- [ ] the steps for repeating it on a copy of one’s own, with what has to be entered first;
- [ ] which data is left in view;
- [ ] the measure for the meantime, and where it was checked;
- [ ] at least two things that weren’t tested;
- [ ] how to answer Renata, and one specific question;
- [ ] no condition, threat or request for payment;
- [ ] no suspicion written as if it were a fact.

**The final test:** follow your steps one by one as if you didn’t know the case. If at any of them you have to guess what to enter, what to open or what should appear, something is missing. Correct it and go through the list again.

**To pick up again:** keep the corrected report.

## 5. It turns up in someone else’s system (12 min)

Go back to day 30. Renata is also a reader at the municipal library, which isn’t the club’s. She renews a book on its page, clicks “View my receipt” and someone else’s appears, with a name, a phone number and three books. She didn’t touch the address or test anything. She doesn’t know which program or which version that library uses.

A friend tells her: “Change the number and see if it’s the same flaw. And take a photo, so they believe you”.

Write:

1. What Renata does at that moment and what she doesn’t do. Name two things for each.
2. What she answers her friend, in two lines.
3. The report for the municipal library, in six lines, without any of that person’s data.
4. Why she can’t write “it’s the same flaw I found on my copy”.

**To pick up again:** keep the four answers.

## 6. Another case, without guidance (13 min)

**Fictional case.** A program controls water pumps. It’s used by 14 irrigation cooperatives and nobody else; no other program contains that part. Hugo found a flaw on a device of his own, not connected: someone from outside could switch on a pump.

It’s day 100 since his report. The vendor made the fix on day 40 and visited the cooperatives one by one. Thirteen have already installed it. The last one can’t stop its pump until day 110, because of the harvest; it knows about the flaw and has someone watching the pump day and night. There are houses downstream. There are no signs that anyone has used the flaw.

A colleague tells Hugo: “The 90 days are up and there’s a fix. Publish everything today: that’s what serious people do”.

In eight lines: what Hugo does today, which fact decides it, what he does on day 110 and what news would make him change sooner.

Before opening the solution, mark the answer you have most doubts about.

> **Source:** the texts in part 1 are by [INCIBE-CERT](https://www.incibe.es/en/incibe-cert/about-us/vulnerability-disclosure-policy), [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html), CERT/CC ([Public Awareness](https://certcc.github.io/CERT-Guide-to-CVD/topics/phases/public_awareness/) and [Troubleshooting](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/cvd_recipes/)) and [Project Zero](https://projectzero.google/vulnerability-disclosure-policy.html), all by link. The cases, the rule for the exercise and the instructions are our own.
