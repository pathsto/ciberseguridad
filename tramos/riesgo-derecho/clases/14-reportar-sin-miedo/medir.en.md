---
original: 7e52d754e2bc
---
# Six reports and a meeting

The whole practice of this class has four steps: measuring (50 min), rewriting (60 min), designing (65 min) and a new case (20 min). You can stop between one step and the next: each one brings what it needs. This one has two parts.

**Help allowed: documentation** in part 1: the linked texts, the readings and a dictionary. In part 2, **no help**: only your notes, the readings and a calculator. Paper is enough. Everything is free and needs no account.

The cases are fictional. Do not add names or data of real people or organizations. None of this is legal advice.

## 1. Read the two sources (25 min)

**The NCSC’s principle 2.** Open [the page](https://www.ncsc.gov.uk/collection/cyber-security-culture-principles/principle-2) and read all of it: it is short.

1. Which three “self-preserving” behaviours appear when people do not feel safe?
2. What does it ask you to do with the routes for reporting, besides having them?
3. Which two things does it suggest doing with the person who reported?

**Chapter 15 of *Site Reliability Engineering*.** Open [the chapter](https://sre.google/sre-book/postmortem-culture/) and read from “Google’s Postmortem Philosophy” to the box “Avoid Blame and Keep It Constructive”, included. An *outage* is when the service goes down; *on-call* means being on duty; the *root cause* is the underlying cause.

4. Why is it better to decide **before** an incident when a report gets written?
5. Compare the two examples, “Pointing fingers” and “Blameless”. Both ask for the same thing. What changes?
6. What does that text assume about people’s intentions?

**If a page does not open**, go on to part 2: the readings are enough. Note which questions were left unanswered.

## 2. Are reports arriving later than before? (25 min)

**The school’s fact sheet.** Fictional case. This is everything that is known:

1. A school teaches languages by video call. It has 22 people working there and 900 adult students.
2. Eight people work at the office, Monday to Friday from 9 to 18: Elvira runs the school; Darío is Support; Tomás coordinates Enrolment; Nora coordinates Administration; Bruno coordinates the 14 teachers, who work from home.
3. On Saturdays there are classes from 9 to 13. There are two people at the office then, and one of them is Tomás or Nora. Elvira and Darío do not work on Saturdays. On Sundays nobody works.
4. The teachers have no access to the platform. Everyone else does.
5. Until Sunday 8 November, anyone with a problem spoke or wrote to Darío.
6. On Wednesday 4 November there was a general meeting. In front of everyone, Elvira named the person who had made report 3 and told what they had done. She ended with “this must not happen again”.
7. Since Monday 9 November, every report is made with a form on the platform. It has 14 required fields. One is called “Person responsible for the incident”.

**The reports from October to December 2026**

| No. | Who | What it was | It happened | The person noticed | They reported |
| --- | --- | --- | --- | --- | --- |
| 1 | Administration | Sent a spreadsheet of fees to another student’s email address | Mon 5 Oct, 16:10 | Tue 6 Oct, 10:20 | Tue 6 Oct, 10:32 |
| 2 | Teacher | Left the computer in a café | Wed 14 Oct, 12:50 | Wed 14 Oct, 13:10 | Wed 14 Oct, 13:30 |
| 3 | Enrolment | Typed their password into a fake page | Mon 2 Nov, 9:05 | Mon 2 Nov, 9:40 | Mon 2 Nov, 9:55 |
| 4 | Teacher | Shared their group’s list with a link anyone can open | Fri 13 Nov, 10:00 | Fri 13 Nov, 11:00 | Fri 13 Nov, 12:30 |
| 5 | Teacher | Lost the phone they use to log in to the systems | Sat 21 Nov, 11:40 | Sat 21 Nov, 12:00 | Mon 23 Nov, 9:30 |
| 6 | Administration | Opened a malicious file | Thu 3 Dec, 9:40 | Thu 3 Dec, 9:45 | Thu 3 Dec, 12:45 |

The time they noticed is the one each person gave. Afterwards, those who made the last three reports were asked in private: “What did you do in that time?”.

- **Report 4:** “I closed the link straight away. I can’t get into the platform, so I asked Bruno to fill in the form, and he couldn’t do it until 12:30”.
- **Report 5:** “Darío isn’t there on Saturdays, and I can’t open the form. I thought there was nobody to tell until Monday”.
- **Report 6:** “I remembered the meeting. I wanted to know exactly what it was before saying anything. I restarted the computer twice”.

**Before calculating**, write down how long you think it took to report before the meeting and how long after it.

Then:

1. Work out the delay of each report, from when the person noticed. Use minutes.
2. Write the median of the three from before the meeting and of the three from after it. Also work out the average of the last three. Which of the two numbers describes them better?
3. For each of reports 4, 5 and 6, write what delayed the person: fear, an obstacle or something else, with the line or the answer that shows it.
4. Elvira wants to write: “Reports take longer because the meeting scared people”. Correct it so that it says only what the data supports.
5. What other explanation is there, and why can this table not separate it from the meeting? What would you look at to separate them?
6. Which incidents are not in the table? Does that change what you can say?

**If a delay comes to more than a day**, count the whole days first and then the rest. **If it comes out negative**, you have swapped the columns.

Save the six delays, the medians and your answers in the practice field. Only then does the solution open. You will use them in the next step.
