---
original: e6f6bcb6b7f9
---
**Help allowed:** no help. Use a spreadsheet, or paper and a calculator, and this class’s readings. In part 1 you open two texts. Write each answer before checking it.

# Two sites and an incident that didn’t happen (136 min)

**Fictional case.** A hat factory has two sites, Norte and Sur. Norte started using a filter that holds back emails with harmful files. Sur didn’t. An **incident** is a computer on which someone opened a harmful file and which had to be cleaned. Both sites count them the same way, before and after.

You can stop at the end of part 3 and carry on another day. Save the sheet and your predictions.

## 1. Two short readings (22 min)

**[Annex A of the Magenta Book](https://www.gov.uk/government/publications/the-magenta-book/magenta-book-annex-a-analytical-methods-for-use-within-an-evaluation-html).** Look for “A2.7. Difference-in-difference” and read only that section.

1. In the unemployment example, what was looked at before the intervention and what was checked during it?
2. What assumption does the method depend on? Why can’t it be fully checked?

**[NIST SP 800-55, volume 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-55v1.pdf).** Read §§3.3.1 to 3.3.4, on pages 17 and 18 of the document.

3. Why does an organization never fully abandon implementation measures?
4. Write down two examples of impact measures in your own words.

**If either doesn’t open,** write that down and use this summary. Magenta Book: an area that received help to find employment is compared with another that didn’t. Before, unemployment in the two moved in parallel. During the study no major changes were seen in other things, such as the number of businesses. So it’s assumed that, without the help, they would have stayed in parallel. The method depends on that and often needs a lot of data. NIST: implementation measures show how much progress has been made and are a record of what exists and what still needs improving, so they’re never fully dropped. Effectiveness measures say whether the controls work and achieve what was wanted. Efficiency measures, how quickly they warn and things get resolved. Impact measures, what it meant for the organization: savings, cost of incidents, fines or public trust.

## 2. How much each one fell (16 min)

| Incidents | Quarter 6, without the filter | Quarter 7, with the filter at Norte |
| --- | --- | --- |
| Norte | 40 | 26 |
| Sur | 38 | 30 |

1. How much did each site fall?
2. How many incidents would Norte have had if it had changed the same way as Sur?
3. How much could be attributed to the filter? Write the condition in one sentence.
4. Predict: if Sur had fallen by the same amount as Norte, how much would be attributed to it?

## 3. The six previous quarters (26 min)

Copy this table into the sheet, with the header in row 1:

| Quarter | Norte | Sur |
| --- | --- | --- |
| 1 | 45 | 41 |
| 2 | 42 | 45 |
| 3 | 46 | 40 |
| 4 | 44 | 43 |
| 5 | 39 | 41 |
| 6 | 40 | 38 |
| 7, with the filter at Norte | 26 | 30 |

Column D holds the gap and column E, how much it changed. Type `=B2-C2` in D2 and copy it down to D8. Type `=D3-D2` in E3 and copy it down to E8.

**Before looking at the results,** write down whether you think the change in E8 is going to stand out.

1. **Were they moving alike?** Look at it in two ways. Over the longer run: compare the average gap in quarters 1 to 3 with the one in quarters 4 to 6. Is one moving away from the other? From one quarter to the next: in how many of the five changes did both go up or both go down?
2. **How much did it change by itself?** Find the largest change between E3 and E7, upwards or downwards.
3. Write the conclusion about the filter in one sentence.
4. **How many more quarters?** Use the table in the second reading. How many are needed on each side, and how many are still missing after quarter 7?

**Check the sheet:** put in C8 the number Sur would have if it had fallen by the same amount as Norte. E8 has to give 0. If it doesn’t, check whether any formula has a number typed in by hand. Then put 30 back.

**Two more quarters go by.** In quarter 8, Norte had 27 and Sur, 33. In quarter 9, Norte had 22 and Sur, 30.

5. Work out the average gap in quarters 4 to 6 and in quarters 7 to 9. How much did it change? Is it more than an average of three would change by itself?
6. The filter costs 750 per quarter and each incident costs 150. How many does it have to prevent per quarter to cover its cost? What would you say with the result from point 5, and how sure are you?

## 4. Eight measures (12 min)

Someone gathers this data to show that the filter did some good. Put each item in one of the four kinds: it was installed, it works, it saves time or it changed something for the organization.

| | Measure |
| --- | --- |
| **A** | The filter is active on 94 out of every 100 mailboxes at Norte. |
| **B** | Of 50 test emails with a file that imitates a harmful one, it held back 46. |
| **C** | Orders that left late because of an incident went from 9 to 4 per quarter. |
| **D** | Of 200 emails held back, 14 were legitimate. |
| **E** | From when someone gives warning to when the computer is isolated takes 50 minutes; before, 3 hours. |
| **F** | Both mail servers have the rule that holds back programs in place. |
| **G** | Norte’s incidents went from 40 to 26 per quarter. |
| **H** | 1,800 less was paid for repairing computers than in the previous quarter. |

Then answer: which ones compare a before with an after? What is each of those missing in order to attribute the change to the filter?

## 5. The incident that didn’t happen (14 min)

The factory also bought a defence against an attack that would erase all its data. Without it, the probability of that happening was 20% each year, whatever happens in the other years. It didn’t happen.

1. Predict and then work out: without the defence, how likely was it not to have that incident in one year? And in three?
2. How many years in a row without an incident would be needed for that to happen fewer than 5 times out of 100 without the defence? Multiply by 0.8 until you go below 0.05.
3. Someone says: “Three years without incidents: the defence works”. Answer them in two sentences.
4. Propose something that can be measured this quarter and says more.

## 6. Your measurement plan (26 min)

The factory has two other sites, Este and Oeste. At Este it wants to try a program that stores and fills in passwords, from 1 January. It hasn’t bought it yet. This is what’s known:

- Each time someone forgets their password, the help desk records a request. In the last six quarters, Este had about 100 per quarter and Oeste, about 96. They went up and down together.
- The gap changed by 24 at most from one quarter to the next.
- Resolving each request costs 20. The program costs 600 per quarter.

Write half a page, at most, with:

1. what is measured, who records it and how it’s counted;
2. the baseline;
3. the comparison and what would ruin it;
4. the date on which the decision is made, and how many quarters go in on each side;
5. the result that would make you stop paying, with the calculation it comes from;
6. something the plan won’t be able to tell you.

**Check your plan** with three results you invent. Put how many each site had, on average, before and after:

- one in which you’d keep paying;
- one in which you’d stop paying;
- one in which Oeste falls by the same amount as Este: the effect has to be 0 and the plan has to say that you stop paying.

If in any of them the plan doesn’t say what to do, a number or a date is missing. Also see whether the cut-off result is larger than what changes by itself with your quarters: if it isn’t, add quarters.

## 7. Two hotels, without a guide (20 min)

**Fictional case.** A company has two hotels, Lago and Bosque. Lago hired a service that monitors its computers and gives a warning when it sees something odd. This is everything that’s known:

1. Incidents recorded in the four previous quarters: Lago, 12, 14, 11 and 12; Bosque, 11, 12, 11 and 11.
2. In the first quarter with the service, Lago recorded 21 and Bosque, 12.
3. Before, both hotels recorded only what a person reported. Bosque still does the same.
4. Of Lago’s 21, 11 were reported by a person. The other 10 were seen only by the service.
5. Nobody recorded how much each incident cost.

Management writes:

> “Lago went up by 9 and Bosque, by 1. The gap between them had never changed by more than 2. The service brought us 8 more incidents: we have to cancel it”.

Answer them in no more than eight lines. Say which part of their calculation is right, what can and can’t be concluded, and what you’d do next quarter in order to be able to decide.

Before opening the solution, write down which answer in the whole practice you’re least sure about.
