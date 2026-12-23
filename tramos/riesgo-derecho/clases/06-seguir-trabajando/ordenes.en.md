---
original: cafdef5fa102
---
# Enrolment has to come back

**Help allowed: documentation** in part 1: the linked texts, the readings and a dictionary. In parts 2 to 4, **no help**: your notes, the readings and a calculator. Paper is enough. Everything is free and needs no account.

The case is fictional. Do not add data of real people or organizations.

## 1. Read the two guides (25 min)

**The continuity guide.** It is written for US government systems: look for the ideas, not the formalities. Open the [PDF](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf). Printed page 16 is page 30 of the file: always add 14.

Read figure 3-2 (page 16), from “Maximum Tolerable Downtime” to the end of the main text (page 17), the beginning of §3.5 (page 27) and “Tabletop Exercises” (page 29).

1. In the figure, which component has the shortest recovery time objective (RTO)? Is it shorter than the maximum tolerable downtime (MTD) of every process?
2. Which of the three terms does not count as part of the MTD, and what is it about?
3. Why does the RTO normally have to be shorter than the MTD?
4. What is not done in a tabletop exercise?

**The guide for small businesses.** Open the [PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf) and read “Recover”, page 8 of the file.

5. What does it ask you to look at in the backups before using them?
6. Which documentation helps decide the order?

**If a PDF does not open**, go on to part 2: the readings are enough. Note which questions you did not answer.

## 2. Two orders (20 min)

**Fact sheet.** Fictional case. A language school enrols students online at any time of day.

1. Management decided the limits, which apply to any day and time: **up to 8 hours** without enrolling and **up to 4 hours** of lost data. Exactly 8 or exactly 4 still comply.
2. One Tuesday at 16:00, a maintenance mistake wipes the configuration of four systems. The data has to be brought back from the backup.
3. People enrol on the platform, which confirms on the screen. Email is needed later, to send the link to the room. This is a change: in class 1, the same school confirmed by email.
4. While there is no platform, requests are taken by phone and written on paper. Entering them takes 2 hours, always.
5. **Enrolment is back** when the platform works and the requests on paper have been entered.
6. Darío does everything, entering included, one thing at a time and without breaks. He starts at 16:00.

| What | How long it takes | What it needs first |
| --- | --- | --- |
| Identity: whoever administers the other systems goes through it | 2 h | Nothing |
| Database | 3 h | Identity |
| Enrolment platform | 2 h | Database |
| Email | 1 h | Identity |
| Entering the requests on paper | 2 h | Platform |

**Before calculating**, write down whether you think it makes it in 8 hours.

Put together two orders with the five rows: the one you think is best for enrolling and another that puts email before the entering. For each one note what time each thing finishes, how many hours enrolment takes to come back and whether it complies. Then answer:

1. Is there an order that takes less than your best one? Show it with the chain.
2. To comply with the 8 hours, how many hours after the failure, at the latest, does the platform have to be working?

## 3. Look backwards (10 min)

7. The database backup is made every day at 3:00. It is ready immediately, is stored at another company and opens properly.
8. What was entered on the platform after the backup is not anywhere else.

Work out how many hours of data are lost that Tuesday and how many can be lost in the worst case. Does it comply?

## 4. Three improvements (20 min)

- **A.** Back up the database every 4 hours: at 3:00, 7:00, 11:00, 15:00, 19:00 and 23:00.
- **B.** Have the database restore prepared in advance. In two tests it took 1 and a half hours instead of 3.
- **C.** Hire a second person who recovers email while Darío carries on with the rest. They do nothing else.

**Before calculating**, mark which one you would choose if you could pay for only one.

Use your best order and complete a table with the seven combinations: A, B, C, A+B, A+C, B+C and all three.

| Improvements | Enrolment is back in… | Lost that Tuesday | Lost in the worst case | Does it meet both limits? |
| --- | --- | --- | --- | --- |

Then:

1. Say which ones, together, meet both limits and which is the smallest combination.
2. Compare with the improvement you had marked: which limit did it leave out?
3. Think of an improvement that is not on the list and that, added to A, complies. Write the sum.

Save in the practice field the two orders, the data calculation, the table and the three answers. Only then does the solution open.
