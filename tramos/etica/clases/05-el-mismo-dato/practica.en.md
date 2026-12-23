---
original: 5d77e63b6778
---
**Help allowed:** no help. Use the class, paper and pencil. Do the counting by hand, without spreadsheet software or an assistant. Don't open the solution until you've saved your result.

# A clinic's data (125 min)

**Everything is fictional:** the clinic, the neighbourhoods, the people and both spreadsheets. Don't try to recognise anyone or use data about real people, including your own. This isn't legal advice.

You can stop at the end of each part. Keep your sheet and carry on another day from the next one.

## 1. Six uses, five pieces (42 min)

When they register, every patient reads this notice:

> - Your health data is used by the people who treat you at the clinic, to treat you.
> - We use your phone number to remind you of your appointments.
> - Outside the clinic, we give your test results and scans only to you, or to someone you authorise in writing.
> - We send your health insurer only what it asks for to pay for each visit: the date and the type of visit.
> - Once a year we give the municipality a spreadsheet without names, to organise health talks.

These are the six uses:

1. The orthopaedic doctor passes a patient's X-ray to the clinic's physiotherapist, so that treatment can start.
2. The appointments agent, one of the clinic's programs, sends each patient's mobile the day, time and room of their appointment.
3. The billing office sends the health insurer each patient's complete medical record, to get paid for the month's visits.
4. A shoe shop was given the phone numbers of the patients with diabetes, to offer them a discount. No money changed hands.
5. The company where a patient works calls. The front desk confirms that she was at the clinic yesterday, from 10 to 11.
6. The company that maintains the appointments agent receives every message patients write, to fix errors. Some of them describe symptoms.

For each one:

1. **Write down the five pieces.** If one isn't in the case or in the notice, write “not stated”.
2. **Decide how you see it as it stands:** acceptable, not acceptable or it depends. If it depends, write on what fact.
3. **Change a single piece** and leave the other four as they were. If your decision doesn't change, put it back and try another. Stop when the decision changes. If the use seemed acceptable to you, look for the change that spoils it; if not, the one that fixes it.
4. **Write which piece decided and why**, with a sentence from the notice, a paragraph of Article 4 or a reason of your own.

In uses **5 and 6** there's more than one answer that can be defended. Add the best reason against yours, written the way someone who believes it would say it.

If you changed all five pieces, one at a time, and none of them moved you, write that down: it's a result too. Check whether your reason lies in something you didn't write down as a piece.

## 2. Counting the spreadsheet (18 min)

The clinic is preparing the spreadsheet for the municipality, which wants to decide **in which neighbourhood, at what time of day and about which diagnosis** to give each talk, and whether the audience will be **mostly older or mostly younger**. Each row is a different person.

| Row | Born in | Neighbourhood | Time of day | Diagnosis |
|---|---|---|---|---|
| 1 | 2002 | El Molino | afternoon | asthma |
| 2 | 1994 | La Estación | morning | diabetes |
| 3 | 2001 | La Estación | morning | asthma |
| 4 | 1974 | El Molino | morning | diabetes |
| 5 | 1968 | La Estación | afternoon | diabetes |
| 6 | 1962 | El Molino | afternoon | hypertension |
| 7 | 1951 | El Molino | morning | diabetes |
| 8 | 1985 | El Molino | afternoon | asthma |
| 9 | 1983 | El Molino | morning | asthma |
| 10 | 1949 | El Molino | afternoon | osteoarthritis |
| 11 | 1958 | El Molino | morning | diabetes |
| 12 | 1963 | El Molino | morning | diabetes |
| 13 | 1991 | El Molino | afternoon | diabetes |
| 14 | 1962 | El Molino | afternoon | diabetes |
| 15 | 1977 | El Molino | afternoon | hypertension |
| 16 | 1966 | La Estación | morning | osteoarthritis |
| 17 | 1983 | El Molino | morning | hypertension |
| 18 | 1996 | El Molino | morning | asthma |
| 19 | 1988 | La Estación | morning | asthma |
| 20 | 1971 | La Estación | morning | hypertension |
| 21 | 1953 | La Estación | afternoon | osteoarthritis |
| 22 | 1968 | La Estación | afternoon | osteoarthritis |
| 23 | 1981 | La Estación | morning | hypertension |
| 24 | 1955 | La Estación | morning | hypertension |

The year, the neighbourhood and the time of day are what someone from outside could know. The diagnosis is the sensitive attribute.

1. Before counting, write down how many combinations of year, neighbourhood and time of day you think appear **only once**.
2. Split the rows into four lists, one for each neighbourhood and time of day. In each list, put the years in order and mark the ones that repeat.
3. Write down how many different combinations there are and how many appear only once.

**Check:** the four lists have to add up to 24 rows. If they don't, you missed one or wrote it down twice: cross out each row in the spreadsheet as you copy it.

## 3. Grouping up to three (28 min)

Every combination that's left has to appear **at least three times**. The minimum of three belongs to this exercise; it isn't a general rule. You can do two things, on their own or together:

- change the years into ranges;
- remove one whole column of the three.

Don't delete rows or change diagnoses.

Keep a record of every attempt, including the ones that fail:

| Attempt | What I changed | What I expect | Groups | The smallest | Does it meet the minimum? |
|---|---|---|---|---|---|

After each change, count all the groups again. When one meets the minimum, ask yourself whether the municipality can still decide what it needs to. If it can't, try another.

If you don't get there, remove one more column. Without any of the three there's a single group of 24 left, so there's always a version that meets the minimum. The hard part is meeting it without losing what was needed.

Write the final spreadsheet grouped, with one line per group: range of years, neighbourhood, time of day, how many rows it has and their diagnoses. Below it, write down:

- a question that the original spreadsheet answered and this one no longer does;
- whether the municipality needed that answer.

**Check:** the groups add up to 24, the smallest has three or more and, if you kept ranges, each year in the original spreadsheet fits in only one.

## 4. The group where everyone has the same thing (12 min)

1. In your final version, look for a group in which every row has the same diagnosis. If there isn't one, write that down and do this part with rows 4, 7, 11 and 12 of the original spreadsheet, as if another version had put them together in one group.
2. Someone knows that a person is in the spreadsheet and in that group. Write what they can find out about that person and what they can't.
3. Explain in two sentences why repetition doesn't protect anyone there.
4. Decide what you'd do with that group before handing over the spreadsheet. Write what's lost with your decision. If you change the spreadsheet, count again and look at the diagnoses in every group again.

## 5. A new request (25 min)

This part comes without steps. You decide what to look at first.

An electricity cooperative tells its users: “We measure your consumption to bill you and to fix faults.” With that data it has this spreadsheet of twelve houses, already grouped:

| Street | Meter | Houses | When they use almost no electricity |
|---|---|---|---|
| Sauce | old | 4 | morning, morning, morning, morning |
| Sauce | new | 4 | night, morning, never, afternoon |
| Tala | new | 4 | afternoon, never, morning, never |

An alarm company asks for it and writes: “It has no names and each combination appears four times. We want it to know how many leaflets to print for those two streets.”

Write the cooperative's answer: what it gives, if it gives anything, and why. Then write down the best reason against your decision and a change in the case that would make you decide something else.

## Before you look at the solution

Save your table of uses, the record of attempts, the final spreadsheet, the group from part 4 and your answer to the company. Write down where you think you'll differ from the reference.
