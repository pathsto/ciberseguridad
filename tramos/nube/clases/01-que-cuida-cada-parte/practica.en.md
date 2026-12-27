---
original: da1f05d7391c
---
# Four services, twelve situations

The practice adds up to 110 minutes in five parts. You can stop at the end of any of them. The best place is after part 3.

**Help allowed: documentation** in parts 1 and 2: the two linked pages, the readings and a dictionary. In parts 3 to 5, **no help**: only your notes, your table and these instructions. Paper or a spreadsheet is enough. It is free and you don't need any cloud account. Only part 1 uses the internet.

**All the cases are fictional.** Don't add real data. This is a guide for splitting tasks, not legal advice.

## 1. Read the two sources (20 min)

**Microsoft's page.** Open [Shared responsibility in the cloud](https://learn.microsoft.com/en-us/azure/security/fundamentals/shared-responsibility) and read the introduction, “Division of responsibility”, with its table, and “Responsibilities you always retain”.

1. Which four responsibilities do you always retain?
2. Which rows of the table say “Customer” in all four columns?
3. What does the note at the beginning say about contracts?

**NIST's definition.** Open [SP 800-145](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-145.pdf), in English, and read “Service Models” in §2, pages 2 and 3 by the printed number.

4. In which of the three types does the customer control the operating system? Copy the short phrase that says so.
5. Under which type does each source put the storage that is contracted? Microsoft gives two examples, in two different types.

**If one doesn't open**, carry on with the other one and with the readings. Note which one was missing.

**To pick up again:** save the five answers.

## 2. The table (15 min)

The **Red de Bibliotecas Populares Calafate**, “the Network” from here on, brings together six community libraries. Celia Brizuela coordinates it and Nahuel Ortiz takes care of the systems. They contracted four services from the same provider:

| Service | What they use it for |
| --- | --- |
| **Virtual machine** | With Debian, a Linux operating system. It runs “catalogo-web”, the catalogue program, and “asistente-consultas”, an agent: a program that uses an AI model to answer enquiries |
| **Managed database** | Holds members and loans |
| **File storage** | Every night the program “copias” leaves a copy of the database there. There are also photos and spreadsheets |
| **Ready-to-use email** | 14 accounts |

Make a table with the four services as columns. Above each one put its type: IaaS, PaaS or SaaS. File storage goes as PaaS, as on Microsoft's page. In the rows:

- who updates the operating system;
- who configures access;
- who looks after the data;
- who answers for the building.

In each cell write **provider** or **us**. “Us” is the Network. Next to each row, note which row of Microsoft's page supports it.

**Before going on**, write how many rows change from one service to another, and which ones.

**To pick up again:** save the table.

## 3. The first six (30 min)

Nahuel found this summary of what was contracted:

> - **C1.** Virtual machine: without management. The provider doesn't get into it or install anything.
> - **C2.** Managed database: the provider updates the operating system and the database program. The Network defines who connects and from where.
> - **C3.** File storage: the provider maintains the system and the machines. The Network defines which files are public.
> - **C4.** Email: the Network creates and closes the accounts.
> - **C5.** This is a summary. The full contract has more, and nobody at the Network has read it yet.

First see whether any line contradicts your table. If one does, the contract counts.

It is 10 December. For each situation, fill in a line with these columns:

| Column | What goes in it |
| --- | --- |
| Task | What has to be done, with a verb |
| Whose? | **Provider**, **us** or **both**. With “both”, what each one does |
| Row | The row of your table and the service that justify it |
| We check | What the Network can look at or test itself, or “nothing” |
| We ask for | What has to be asked of the provider, or “nothing” |

**In two of the twelve you would need to know what the contract says.** Don't choose in those: write the question you would put to the contract or to the provider.

| No. | Service | What happens | What has to be achieved |
| --- | --- | --- | --- |
| 1 | Storage | Monday's copy of the database opens from any browser, without an account | That only the right people can open it |
| 2 | Storage | The provider reports that a disk in the data centre broke. The files still open | That the broken disk is replaced |
| 3 | Email | Valentina left the Network on Friday. That account is still open | That nobody can get in with that account any more |
| 4 | Virtual machine | Debian publishes a security fix for the operating system | That this machine has it |
| 5 | Managed database | A security fix comes out for the operating system the database runs on | That this system has it |
| 6 | Storage | In October someone deleted the folder of opening-day photos by mistake. There is no other copy, and the dashboard no longer shows it | Knowing whether the provider can still return it |

**To pick up again:** save the six lines. **You can stop here.**

## 4. The other six (25 min)

As before, with the same columns.

| No. | Service | What happens | What has to be achieved |
| --- | --- | --- | --- |
| 7 | Virtual machine | The physical machine it ran on burned out, and what was inside was lost. The provider offers a new, empty virtual machine | That there is a healthy physical machine, and that the catalogue works again |
| 8 | All | The provider reports that a service door at the data centre was left unlocked one night | That the door closes, and that someone reviews who went through |
| 9 | Managed database | “asistente-consultas” can read the loans. Its task is to answer with what is published in the catalogue | That it can't read them |
| 10 | Managed database | A notice says two things: the database's operating system is missing a fix, and the database accepts connections from any internet address | That the system has the fix, and that the database accepts only the connections that are needed |
| 11 | Storage | There is a spreadsheet from 2019 with the members' identity documents. Only Celia and Nahuel can open it. Nobody knows what it is kept for | Deciding whether to go on keeping it |
| 12 | Email | Celia needs to know where an account was accessed from in September. The dashboard shows only the last 30 days | Knowing whether the provider still has those September sign-ins and hands them over |

When you finish, count how many you put in each group. **Note which one you are least sure of** and what detail would make you sure.

**To pick up again:** save the twelve lines and the two questions.

## 5. The car service cooperative (20 min)

Fictional case, new and with no questions to guide you step by step.

A car service cooperative rents a virtual machine with Debian. It is 15 April 2027. This is all the contract says about maintenance:

> Management included. On the first Tuesday of each month, the provider installs all the operating system fixes published up to that day.

The trips program was written by one of the members, and it runs on that machine. This is known today:

- **a.** The operating system is missing fixes published on 10 February.
- **b.** The trips program shows each passenger everyone else's trips.
- **c.** Ramón left the cooperative in January, and can still get into the machine with the same account.
- **d.** The provider wrote: “With management included, we take care of your machine's security”.

Write, in no more than one page:

- whose task it is to fix **a**, **b** and **c**, and what supports that;
- what the cooperative can check itself in each one, and what it has to ask for;
- which part of **d** is backed by the contract and which isn't;
- the message you would send the provider today.

**To pick up again:** save everything before opening the solution. Then compare line by line. Where you differ, don't copy: note which detail in the case would make you change, or why your answer also holds.
