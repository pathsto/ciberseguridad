---
original: b660f0cb8609
---
**Help allowed:** no help. You can go back to the readings. Do not open the solution until you finish.

# The school’s record

**Fictional case.** A language school in Argentina wants to know what data about people it has. In 2023 someone started a sheet and left it. Everything you need is in this fact sheet.

## The school’s fact sheet (8 min)

**The 2023 sheet, complete.**

| Use | What it said |
|---|---|
| Enrol and teach | Database, in Argentina |
| Collect payments | Accounting program, in Argentina |
| Answer enquiries | Enquiries mailbox, in Argentina. Administration reads and answers |
| Send news | “Our own list” |

**What the team said in November 2026.**

1. The school has 22 people and 900 adult students. People enrol every week. It teaches by video call to people who live in Argentina and also sells its classes to people who live in Spain.
2. **Enrolment.** The form asks for name, email address, phone number, course, level and marital status. That is used to set up each group and to tell people if a timetable changes. Marital status is not used: it has been there since the first form and nobody knows why it was put in.
3. That data goes to the database, which runs on a hosting company’s computers, in Argentina. The file is deleted 12 months after the last course, in case the person comes back.
4. The hosting company backs up the database every night at 3:00 and keeps each backup for 30 days. Then it deletes itself. A single person cannot be taken out of a backup.
5. At the start of each course, administration downloads a spreadsheet from the database with name, email address and phone number, to call anyone who does not show up. It leaves it in the shared folder of the email service, in Argentina. The rule is to delete it when the course ends.
6. **Payment.** People pay by bank transfer. The receipt has the name, course, amount and date, and is kept for ten years from that date. It is in an accounting program that runs at another company, in Argentina. The accounting firm looks at it there and does not download copies. What the bank keeps is the bank’s decision: it is outside this exercise. The school is obliged to keep accounts.
7. **Enquiries.** They arrive in the enquiries mailbox, in the email service. The messages have a name, an email address and whatever the person tells. They are deleted after 12 months.
8. Since May they have been answered by an agent contracted from a supplier. It works for the school and does not use the messages for anything else. Its servers are in Argentina. The contract says it keeps the history of each conversation for 90 days.
9. The director added: “The agent doesn’t keep anything else.” The systems person opened the agent’s panel and found a section called “memory”, with notes such as “Studies Portuguese, works nights, asked about a refund”. According to the panel’s help page, each note is deleted 6 months after that person’s last message, or earlier, by hand.
10. **News.** Anyone who ticks a box on the form gets one email a month. Name and email address are used. The list is in a mailing service: the invoice is from a company in the United States, and its website says it stores the lists in that country. People are deleted when they ask to leave.
11. **Recordings.** Classes are recorded for those who missed them. You can see each participant’s face and name and hear their voice. They are useful until the final exam. They are at the same hosting company as the database, with no backup. All of them are there, since 2023: nobody ever said when to delete them.

The school decides all these uses. The hosting, email, accounting, agent and mailing services are contracted and work on its behalf.

## 1. One row per use (22 min)

Build the table with these columns:

**What for · Which data · Whose · Who decides · Who else receives it · Country · When it is deleted · Where the copies are**

- Count the uses first and write down how many you expect.
- In each cell put the number of the line it comes from. If the fact sheet does not say, write “no data”. Do not fill it in from memory.
- Do the rows in order. If you get stuck on one, go on to the next and come back.

**Check:** a person’s name has to appear in every row. If it is missing from one, go back to the fact sheet.

## 2. The four gaps (12 min)

Look for a piece of data with no purpose, one with no deletion date, a copy in the agent’s memory that nobody wrote down and a transfer to another country that was not written down either. For each one write:

1. which line it is in and which row of your table it falls into;
2. what you would do this week;
3. what you do **not** know yet.

## 3. What the old sheet said (8 min)

Compare your table with the 2023 sheet. In the enquiries row, note which columns have changed since the agent started working. Then answer in two lines: did the director lie? What does the panel show, and what does it not?

Before opening the solution, choose any line from 2 to 11 and look for it in your table. If it is not there, something is missing.
