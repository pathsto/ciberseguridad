---
original: 9e92f55f216b
---
# The school that did not know what it depended on

The practice adds up to 170 minutes in seven parts. You can stop at the end of any of them: “To pick it up again” says what to save. If you do it over two days, the best place to stop is after part 3.

**Help allowed: documentation** in part 1: the linked texts, the readings and a dictionary. In parts 2 to 7, **no help**: only your notes, the readings and what the instructions show. Paper is enough; a spreadsheet is more convenient for part 4. Everything is free and needs no account.

The cases are fictional. Do not add names or data of real people or organizations. None of this is legal advice.

## 1. Read the two sources (20 min)

**The guide for small businesses.** Open the [PDF](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.1300.pdf) and read the “Identify” page, which is the fourth in the file.

1. Which six pieces of information does the sample table ask for about each asset?
2. Which of those columns is similar to “person responsible”, and which to “what happens if it is missing”?
3. In “Questions to Consider”, which one helps you find a tool nobody wrote down?

**The full framework.** Open the [PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf) and look for “Asset Management (ID.AM)” in Appendix A, page 18 by the printed number (23 of the file).

4. Which outcome asks for an inventory of what suppliers provide? And which one, for an inventory of data?

The guide asks whether each asset requires **multi-factor authentication**, that is, another proof besides the password. In this practice we leave that column out.

**If a PDF does not open**, go on to part 2: the readings are enough. Note that you did not answer these questions.

**To pick it up again:** save your answers.

## 2. Three services, from what management says (25 min)

**The school’s fact sheet.** Fictional case. This is everything management said:

1. The language school has 22 people and 900 adult students. All classes are by video call. The 14 teachers work from home and the other eight people, at the premises, which are an office.
2. **Enrolling.** Anyone who wants to study fills in a form on the enrolment platform. The platform saves their data in a database and sends them an email with a link. The enrolment is confirmed when the person opens that link.
3. Then someone from Enrolment assigns them a group on the platform. At that point the platform emails them the link to their group’s room. It is sent only once and works for the whole course.
4. **Teaching.** Each teacher opens the video call room with their school account. Their students come in with the link they already received.
5. **Collecting payments.** On the 5th of each month, the platform emails each student a link to pay on the payment gateway, the service that takes card payments. That link works until the end of the month. There is no other way to pay.
6. The gateway tells the platform directly who has paid, without using email. At the end of the month, Administration enters the totals in the accounting program.
7. To get into the mail, the platform and the video calls, people who work at the school go through the identity system. It asks for a password and a code shown by a phone app.
8. The platform and its database run on a hosting service: another company’s computers. The platform’s messages go out through the school’s mail service.
9. The mail and the platform use the school’s domain, which is the name after the at sign. It is rented by the year. If it is no longer in the school’s name, neither of them works.
10. In August, Darío replaced Gastón in support.

For each service (enrolling, teaching and collecting payments) draw its dependencies with arrows that read “needs”. Start from the service and repeat “and what does that need?” at least twice. Next to each arrow write the line that shows it.

Then mark:

- the dependencies that appear in more than one service;
- at least one person a service depends on;
- something the school uses that is **not** needed for any of the three.

**To pick it up again:** save the three drawings.

## 3. Cross-check the three lists (35 min)

They are from 1 December. All three are complete for what each one looks at.

**Invoices paid in November**

| No. | What was paid | Contact listed | How it was paid |
| --- | --- | --- | --- |
| P1 | Hosting for the platform and its database | `dario@` | Direct debit from the school |
| P2 | Mail service | `dario@` | Direct debit from the school |
| P3 | Identity system | `dario@` | Direct debit from the school |
| P4 | Payment gateway fee | `nora@` | Direct debit from the school |
| P5 | Accounting program | `nora@` | Direct debit from the school |
| P6 | Video calls | `bruno@` | Direct debit from the school |
| P7 | Domain, one-year renewal | `gaston@` | Direct debit from the school |
| P8 | Internet at the premises | `dario@` | Direct debit from the school |
| P9 | Automatic enquiries assistant, monthly plan | `tomas@` | Direct debit from the school |
| P10 | Online whiteboard, plan for ten teachers | Lucía’s personal email | Lucía’s card; the school paid her back |
| P11 | Rent for the premises | `elvira@` | Bank transfer |
| P12 | Coffee and water for the premises | `celia@` | Cash |

**Active accounts.** They come from the identity system: it has all the mail, platform and video call accounts, and none from other services. An email to a school address that is not on the list is rejected.

| No. | Account | What it can do | Who uses it |
| --- | --- | --- | --- |
| A1 | 22 personal accounts | Mail and video calls; those of Enrolment and Administration, also the platform | One for each person on the organization chart |
| A2 | `enquiries@` | Receive and answer enquiries | Tomás and Ivana |
| A3 | `enquiries-agent` | Read and answer what arrives at `enquiries@`; read each student’s data and payments on the platform; leave a refund proposed | Automatic. Tomás asked for it |
| A4 | `payments@` | Receive and answer questions about payments | Nora, Raúl and Celia |
| A5 | `identity-admin` | Create and close accounts | Darío |
| A6 | `platform-admin` | Change everything on the platform and in the database | Darío |
| A7 | `printer@` | Email what is scanned at the premises | Automatic. Gastón asked for it |
| A8 | `platform-mailer` | Send the platform’s messages | Automatic. Darío asked for it |

**Organization chart**

| Area | People | What the coordinator decides about |
| --- | --- | --- |
| Management | Elvira | Contracts, premises and anything that has no area |
| Administration | Nora (coordinator), Raúl and Celia | Collections, payments and accounting |
| Enrolment | Tomás (coordinator) and Ivana | How people enrol, student data and how enquiries are answered |
| Academic | Bruno (coordinator) and 14 teachers, including Lucía | What is used to teach |
| Support | Darío | Equipment, internet, mail, accounts and access |

Make a list with the twenty numbers, P1 to P12 and A1 to A8. Next to each one write its **destination**: which row it goes to, or why it does not need one. Several can go to the same row.

Choose the **three surprises** that worry you most: things that management’s fact sheet did not mention, or that only show up when you compare. Look at who pays, who can read data and who gets the notices. If you find more, note them separately. For each one write:

- what is known, with the numbers that show it;
- what is not known;
- who you would ask, and what.

**To pick it up again:** save the list of destinations and the three surprises.

## 4. Build the inventory (45 min)

Put everything into a table with these columns:

| What it is | What it is used for | What data it touches | What it depends on | If it is missing, what happens | Person responsible | Where it came from |
| --- | --- | --- | --- | --- | --- | --- |
| Video calls (example) | Teaching | The sheet does not say | Identity system; its supplier | There are no classes | Bruno | Lines 4 and 7; P6, A1 |

- There have to be rows for systems, for data, for a person and for the agent. Suppliers can go in “what it depends on”.
- Where the case does not answer, write “does not say”.
- In **person responsible**, use the three conditions from reading 3. If it is not assigned to anyone, write “proposed” and who confirms it.
- Above the table write the date and which lists it came from.

**To pick it up again:** save the table.

## 5. A day without mail (20 min)

Imagine the mail service is down all day: no message goes out or comes in. **Without looking at your drawings**, write what happens to each service (it stops, continues in part or continues as usual) on two different dates:

| | If it is the 5th | If it is the 12th |
| --- | --- | --- |
| Enrolling | | |
| Teaching | | |
| Collecting payments | | |

Now follow the arrows and check the six cells. For each one name someone who **cannot** finish, or say why everyone can, with the line. Then answer:

1. Which cell did you get wrong, and which line had you not taken into account? If you got all six right, which one did you doubt most?
2. Can the people who work there get into the platform that day?
3. If what is missing is not the mail but the domain, what changes on the 12th?

## 6. Check the inventory (10 min)

Before opening the solution:

- [ ] The twenty numbers have a row or a written reason.
- [ ] Following the rows, each service reaches some supplier, and there is at least one row for a person.
- [ ] No person responsible is “IT”, “everyone”, a supplier or the agent.
- [ ] Each person responsible can decide about that row according to the organization chart, or it says “proposed”.
- [ ] Nothing you assumed is written as a fact.

If something does not pass, correct it and note what was missing.

## 7. Another case, without a guide (15 min)

Fictional case. A rowing club lends boats on Saturdays. This is everything that is known, and the lists are complete:

1. To take out a boat, each member first signs up in a spreadsheet shared on the internet. Hugo hands over the boats by looking at that spreadsheet: if someone is not on it, he does not give them one.
2. The spreadsheet is free. Sandra created it with her personal account when she was on the committee. She left the committee in October and is still a member.
3. The boathouse has an electronic lock. Every morning, the lock’s system emails Hugo a new code. The previous day’s code stops working and there is no other way to open it.
4. An agent reads the spreadsheet and sends a summary with the weather forecast every Friday.
5. This month’s invoices: the lock, the agent, internet and insurance for the boats.
6. The committee is Irma, who chairs it and decides about contracts and tools, and Hugo, who is in charge of the boathouse and the loans.

Answer with the lines in view:

- Two systems needed to lend boats do not appear in the invoices. Which ones? Write the full row for the one that today depends on someone who is no longer on the committee.
- What happens on Saturday if the mail is down from Friday night until Sunday?
- What happens on Saturday if the agent did not work all week?

When you finish, save in the practice field the destinations, the surprises, the inventory, the table for the day without mail and this last case. If you worked on paper, you do not need to copy everything: write the three surprises and the table for the day without mail, and note where the rest is. Only then does the solution open.
