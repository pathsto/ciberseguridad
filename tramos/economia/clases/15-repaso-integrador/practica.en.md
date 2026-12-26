---
original: e40e5ad8582a
---
**Help allowed:** no help. Use a spreadsheet, or paper and a calculator, and this class’s readings. In part 1 you open a page and you can use a dictionary. Write each prediction before doing the calculation.

# The request for the agent (142 min)

**Fictional case.** A network of toy libraries lends games in several neighbourhoods. Its Systems team wants to hire an agent to handle the security alerts. The agent is a program that uses an AI model to read each alert, look up data and decide on a step. They’ve presented a two-page request, with its spreadsheet. It sounds convincing and it has **six flaws**. Your job is to find them, correct the sheet and say whether the decision changes or only the number.

All the data is made up. The amounts have no currency.

You can stop at the end of part 3 and carry on another day. Save the original sheet, the corrected one and your predictions.

## 1. What the source says (12 min)

Open [“Presentation of results”](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#presentation-of-results), chapter 9 of The Green Book 2026. It’s a guide for British public spending: we take the method, not its rules. Read the introduction and “Appraisal summary tables”, with table 12. Words that help: *appraisal*, comparing options before deciding; *shortlist*, the options left to compare; *unmonetisable*, what can’t be turned into money; *business as usual*, carrying on as now.

Answer in your own words:

1. Apart from the costs and the benefits, what else has to be explained about the preferred option?
2. Which mistake does the summary table help to avoid?
3. In which three ways does it suggest saying what isn’t known for certain?
4. Which option takes the first row of table 12?

**If the page doesn’t open,** make a note of it and use this summary. Whoever decides has to be able to see the costs, the benefits and the risks of each option, presented in the same way, and why one is recommended and not the others. The summary table keeps everything from being reduced to comparing a single ratio of benefits to costs. It also includes what can’t be turned into money and who each effect falls on. What’s uncertain can be said with words, with approximate ranges or with confidence intervals. The first row is business as usual.

## 2. Read the request with suspicion (36 min)

### The request

> **An agent to handle the alerts**
>
> **1. What we’re asking for.** To hire, for 24 months, an agent that reads each alert, looks up data and closes it or passes it to a person. Systems is asking for it and pays for it. Management approves it. The duty shift is the one whose work changes most: they’ve read this request and given their opinion.
>
> **2. Where we are.** 600 alerts arrive per month and the shift spends 10 minutes on each. That’s 100 hours per month that are needed for other work. We count each hour at 20.
>
> **3. The options.** We compare three: carrying on as now, adjusting the rules that generate the alerts, and hiring the agent. Adjusting the rules buys nothing: it takes out the repeated notices and leaves 450 alerts per month. It takes 60 hours to prepare and 3 per month to maintain.
>
> **4. What the agent costs.** 600 per month, with no initial payment. Installing it takes 80 hours and maintaining it, 15 per month. Our latest jobs took 25% longer than estimated, so the 60 and the 80 hours of preparation already have that 25% added.
>
> **5. What it saves.** Since the agent takes care of the 600 alerts, the shift no longer spends any time on them. That row goes to zero.
>
> **6. What we’ve already put in.** Last year we spent 6,000 on a one-month trial. If we don’t hire the agent, that money is lost. That’s why it’s in the other two options.
>
> **7. The incidents.** If we don’t hire the agent, over the next two years we’re going to lose 7,200 to incidents. That’s the amount we need to have in reserve.
>
> **8. How much they go down.** The agent looks at each alert as soon as it arrives, and so it halves the probability of having an incident each month. It’s proven: it’s in the provider’s data sheet.
>
> **9. The benefit.** The loss from incidents goes down from 7,200 to 3,600. In addition, hiring it saves us from losing 3,600, which we subtract in the next row.
>
> **10. The budget.** Systems has 800 per month unassigned for the 24 months. The agent uses 600, so it fits every month. The hours come from the team and don’t come out of that money.
>
> **11. How the provider charges.** The price is fixed. It doesn’t depend on how many alerts the agent closes, so that closing too many doesn’t pay.
>
> **12. If it doesn’t work.** The contract lets us leave with one month’s notice. On that day we stop paying and there’s no other cost.
>
> **13. How we’ll know whether it worked.** Before starting, for three months we write down all the hours the shift spends on the alerts and on the agent, per 600 alerts. Six months after installing it we measure the same thing. No other change is planned by that date. If they haven’t gone down by at least 30 hours, which are worth the 600 of the price, we stop paying.
>
> **14. Recommendation.** Hire the agent. Over 24 months it costs 23,200, against 51,840 for adjusting the rules and 61,200 for carrying on as now.

### What you found out

You asked in Systems, on the shift and in management. This is true:

- The request isn’t mistaken about the numbers of alerts, the minutes, the hours of preparation and maintenance, the price, the budget or the conditions for measuring. Nor about who asks, pays and approves.
- One of the network’s rules says that a person reviews every alert the agent handles. It was measured in the trial: 4 minutes per alert, including whatever has to be redone.
- Last year’s trial is paid for. Nobody gives those 6,000 back, whatever is chosen. It left nothing that can be used or sold.
- Leaving the agent, at any time, takes 50 hours: the records have to be downloaded and the rules that stayed inside it rebuilt. That exit is counted within the 24 months. The other two options have no exit cost.
- In the last five years there were two incidents. From that, Systems estimates a probability of 3% per month, which could be between 1 and 5%. There’s never more than one per month. Each one costs 2,000, 8,000 or 20,000, equally likely: 10,000 on average.
- That the probability is halved is in the provider’s data sheet, which doesn’t say how it was measured. There were no incidents during the month of the trial.
- The notices taken out by adjusting the rules are exact copies of another one that stays. That’s why that option doesn’t change the probability of an incident.
- The agent uses its own rules. Adjusting the network’s rules changes nothing about what it receives or what it costs: there’s no point in doing both things.

### The request’s sheet

The data goes in column B:

```text
B1   24       Months
B2   20       Value of an hour
B3   600      Alerts per month
B4   10       Minutes per alert, today
B5   3        Probability of an incident per month, in %
B6   10000    Average cost of an incident
B7   450      Alerts per month with the rules adjusted
B8   600      Price of the agent per month
B9   15       Hours per month to maintain the agent
B10  =B5/2    Probability with the agent, in %
```

The costs over the 24 months, one column per option:

```text
     A                       B: carry on as now    C: adjust the rules     D: agent
13   Prepare                 0                     =60*B2                  =80*B2
14   Price                   0                     0                       =B8*B1
15   Maintain                0                     =3*B2*B1                =B9*B2*B1
16   Handle alerts           =B3*B4/60*B2*B1       =B7*B4/60*B2*B1         0
17   Last year's trial       6000                  6000                    0
18   Leave at the end        0                     0                       0
19   Loss from incidents     =B5/100*B1*B6         =B5/100*B1*B6           =B10/100*B1*B6
20   Loss avoided            0                     0                       =D19-B19
```

The total, in row 21, adds up the eight above:

```text
B21  =B13+B14+B15+B16+B17+B18+B19+B20
C21  =C13+C14+C15+C16+C17+C18+C19+C20
D21  =D13+D14+D15+D16+D17+D18+D19+D20
```

### What to do

1. Copy the sheet, with the formulas. It has to give 61,200, 51,840 and 23,200. If it doesn’t, compare it with the formulas row by row before going on.
2. Read the request once from start to finish, without taking notes. Write in one sentence what’s most convincing about it.
3. Read it again with the four questions: does it change depending on what’s chosen?, is it already counted?, where does it come from?, what’s missing?
4. Write down the six flaws in a table:

| Paragraph and cell | The sentence | Which fact contradicts it, or what it lacks | How to correct it |
| --- | --- | --- | --- |

Some flaws are in the sheet and others only in the text. The recommendation in paragraph 14 repeats the totals: don’t count it separately. Some paragraphs look weak and hold up with what you found out: write down at least two and why you left them alone.

If after 25 minutes you have fewer than six, go on with the ones you have and look again at the end of part 3.

## 3. Correct the sheet (32 min)

1. Save a copy of the original sheet. Look at your flaws and predict: does any of them, corrected **on its own**, stop the agent from being the cheapest option?
2. Correct them one at a time, always from the original:

| Correction | Carrying on as now | Adjusting the rules | Agent | Winner |
| --- | --- | --- | --- | --- |
| None | 61,200 | 51,840 | 23,200 | Agent, by 28,640 |
| (one row for each flaw that changes a cell) | | | | |

That the agent halves the probability is only stated by the provider. For now leave B10 as it is and write next to it “the provider says so”.

3. Now correct them all together. Which wins, and by how much?
4. Are they all needed for the decision to change? Leave one uncorrected at a time and see whether the result changes anyway.
5. **Redo each total by another route.** For each option, add up what’s spent only once. Separately, add up everything a month costs, with the incidents on average, and multiply it by 24. It has to give the same as the sheet. If it doesn’t, find the row before deciding which of the two calculations is right.
6. **Test what’s already spent.** In the corrected sheet, the 6,000 shouldn’t be in any option. To see that it makes no difference, put it in all three: the gap between the options shouldn’t move.
7. Also try it with the provider’s sentence wrong: in B10 put `=B5`. Does the winner change? Go back to `=B5/2`.
8. Rewrite the sentence in paragraph 7 as two sentences that give the average, its range and how likely it is to lose nothing in the 24 months. For that last part: if each month there’s a 97% probability that nothing happens, it’s 24 months in a row with nothing. In the sheet, `=(97/100)^24`.
9. Write to Systems in three lines what changed: the decision, the number or both.

**To pick it up again:** save the corrected sheet, with 600 in B8, 15 in B9, 3 in B5 and `=B5/2` in B10. You can stop here.

## 4. Three figures that change (36 min)

The corrected sheet gives an answer with today’s data. A short program draws three others at random: the agent’s price, its maintenance hours and the probability of an incident per month.

**Before drawing, check your sheet.** With today’s data, the corrected totals are 55,200, 45,840 and 47,000. If yours are different, a correction is missing or there’s one too many. If carrying on as now or adjusting the rules doesn’t match, look at row 17 again. If the agent doesn’t match, rows 16, 18 and 20. Look in “What you found out” for what it says about that row, correct it and note that you only saw it here.

You need a terminal and Python 3.8 or newer. If you don’t have the path on your computer yet, first run `git clone https://github.com/pathsto/ciberseguridad.git`, which downloads a copy. Don’t read `pedido.py`: the calculations are inside.

```sh
cd ciberseguridad/tramos/economia/labs/15-repaso-integrador
python3 pedido.py sortear
```

The first command enters the folder. The second one draws, shows the three figures and creates `trabajo/respuestas.txt`. On Windows, if there’s no `python3`, use `py pedido.py sortear`. With a number at the end, the same draw is always repeated. This is how draw 7 comes out (real output, macOS with Python 3.14.3):

```text
$ python3 pedido.py sortear 7
Sorteo 7
  Precio del agente, por mes: 540 (era 600)
  Mantenimiento del agente, en horas por mes: 12 (eran 15)
  Probabilidad de un incidente por mes: 1 % (era 3 %)
Escribí tus predicciones en trabajo/respuestas.txt antes de tocar la hoja.
```

The program writes in Spanish. Those lines say, in order: the agent’s price per month is 540 (it was 600); its maintenance, in hours per month, is 12 (it was 15); the probability of an incident per month is 1% (it was 3%); write your predictions in the file before touching the sheet. In the file, `precio` is the price, `horas` the hours, `frecuencia` the probability and `todos` all three. `prediccion` is your prediction and `gana`, which one wins: write `reglas` or `rules` for adjusting the rules, and `agente` or `agent` for the agent.

**If you can’t run it,** use those three figures on paper. The solution has their results.

1. Open `trabajo/respuestas.txt` with a text editor. It has four cases: only the price changes, only the hours, only the probability, or all three things together.
2. **Before calculating**, fill in the four `prediccion` lines with `reglas` or `agente`: the one you think will cost less. On your sheet, note next to it which way each total moves. Watch out with the probability: how many options does it touch?
3. Put each change into the corrected sheet, one at a time and going back to the original value before the next. Then all three together. Fill in `reglas`, `agente` and `gana`.
4. Write what you expect from the checker and run it:

   ```sh
   python3 pedido.py revisar
   ```

   Each line starts with `bien` (right) or with `FALLA` (fails). A prediction that doesn’t match isn’t a failure: explain in one line what you hadn’t seen. If a total fails, first look at whether you went back to the original values between one case and the next.
5. Find the three values that tie adjusting the rules with the agent, changing a single figure each time: which price, how many maintenance hours and which probability. Check them in the sheet. If you round, the totals will end up almost equal. One way: see how much closer the two totals get when the figure changes by 1, and divide the 1,160 by that.
6. Which of the three would you find out first? Look at which one is least known, and whether what’s known today leaves the tie inside its range.

**To pick it up again:** put the original data back and write down the three ties.

## 5. A request to stop paying, without a guide (26 min)

**Fictional case.** A company that rents out water bikes pays for a defence against programs that encrypt files and demand a ransom. Someone proposes cutting it:

> “We’ve been paying 1,800 a year for three years and nothing has happened. That’s 5,400 thrown away. That already proves the risk was much lower than we were told. Let’s stop paying for it and we gain 1,800 a year. Next year isn’t going to be any different”.

What’s known:

- There can be at most one incident of this kind per year, and it costs 30,000. The company can pay up to 25,000 in a year; if it’s more, it closes.
- The numbers come from a register of similar companies, for the last year. Without that defence, 8 out of 40 had an incident. With it, 2 out of 40.
- With so few cases, the probability without the defence could be between 10 and 30% per year. For this decision, take as fixed the one for those that have it.
- There’s a reduced version: it costs 900 a year and leaves the probability at 10%. It’s as well tested as the full one.
- The company has always had the full defence, and the probability for one year doesn’t depend on what happened in the previous ones. The contract is renewed for one year.

Decide what’s best for next year. Answer which part of the note is true and which isn’t, with calculations. Write from which value you’d change your mind if you only looked at the average, and whether that’s enough to decide in this company.

Before opening the solution, compare your six flaws from part 2 with your sheet: each one has to have its sentence or its cell. Write down which one you’re least sure of.
