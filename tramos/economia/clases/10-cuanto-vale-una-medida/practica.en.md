---
original: bcbe588564a4
---
**Help allowed:** no help for the calculations and the decisions. Use paper, a spreadsheet or Python, and this class’s readings. In parts 1 and 5 you open pages in English and you can use a dictionary. For the spreadsheet or Python, documentation is fine. Write each prediction before doing the calculation.

# Five options for the same risk (141 min)

**Fictional case.** A weavers’ cooperative sells online. Every so often an incident stops the shop and the warehouse from working. You have to compare four ways of dealing with that risk, add an insurance policy and decide twice.

You can stop at the end of part 4 and carry on another day. Save the fact sheet, your table, the draws and your predictions.

## The fact sheet

- Each month there’s a **3%** probability of an incident, and never more than one in the same month. What happens in one month doesn’t change what happens in another.
- An incident costs one of these ten amounts, all with the same probability: 2,000, 3,000, 4,000, 5,000, 6,000, 8,000, 12,000, 20,000, 40,000 and 100,000 pesos. The average is **20,000**.

| Option | Cost per year | What it does |
| --- | --- | --- |
| Nothing | 0 | Carry on as now |
| Frequency: a second factor to get into every system | 3,000 | Halves the number of incidents |
| Each loss: separate backups and a rehearsed plan to start selling again | 2,500 | Halves what each incident costs |
| Both | 5,500 | Each one works the same with or without the other |

1. “Loss” is what the cooperative pays for the incidents in a year. The cost of the measure is always paid and is kept separate.
2. “Total” is the cost of the measure plus the average loss.
3. The numbers are made up, including the measures halving anything. Don’t use them for a real organization.

## 1. What two sources say (16 min)

Open [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#expressing-uncertainty-in-quantitative-terms), a British guide for comparing public spending, and read “Expressing uncertainty in quantitative terms”. Words that help: *expected value*, the average you get by multiplying each value by its probability and adding up; *range*, the lowest and highest reasonable values; *P90*, the value that nine out of ten cases don’t go over.

1. Which two things does it suggest giving as the simplest way to show that something is uncertain?
2. What are *tail risks*, and what does it say about intervals and the P90 when there is one?

Then open [Embracing Risk](https://sre.google/sre-book/embracing-risk/), from Google’s book on how to keep services running, and find the **first** section called “Cost”. It compares what it costs to raise availability, the share of requests that are served properly, with what’s gained.

3. Where do the 900 dollars come from? What would you do if the improvement cost 1,200?
4. Which number on your fact sheet plays the part of those 900 for the frequency measure? Say it in words; you’ll work it out in part 3.

**If a page doesn’t open,** write that down and use this summary. The Green Book asks for a central estimate and a range around it, with the assumptions explained. Tail risks are rare results with extreme costs; intervals and the P90 often don’t reflect them well. In Google’s book, a service that brings in a million dollars goes from serving 99.9% of requests properly to 99.99%. That’s 0.09% more, and 0.09% of a million is 900. If the improvement costs less, it’s worth it; if it costs more, it isn’t.

## 2. Before the calculation (5 min)

Without calculating, write down:

1. the order of the four options, from the lowest total to the highest;
2. which one leaves the fewest years with losses over 60,000;
3. whether both together save the same as, more than or less than the sum of each one separately.

Don’t change it afterwards.

## 3. The average, by hand (20 min)

1. Work out how many incidents there are per year on average and how much is lost per year when doing nothing.
2. Complete the table:

| | Cost | Average loss left | Loss avoided | Total |
| --- | --- | --- | --- | --- |
| Nothing | 0 | | 0 | |
| Frequency | 3,000 | | | |
| Each loss | 2,500 | | | |
| Both | 5,500 | | | |

3. Add up what each measure avoids on its own and compare it with what both avoid together. Explain the difference in one sentence, without using the word “percentage”.
4. If the second measure is already in place, how much does adding the first avoid? Is it worth it, going by the average?
5. How much would the first measure, on its own, have to reduce the frequency to pay for itself? Check it: with that number, the total has to be the same as doing nothing.

**Check:** in every row, the loss left plus the loss avoided gives the same number. If it doesn’t, go over that row.

## 4. The very bad year, with draws (34 min)

The average doesn’t say how many years go over 30,000 or over 60,000. For that you’re going to draw a thousand years of twelve months. Choose **one** of the three routes.

### Route A: spreadsheet

Each row is a year. Columns A to L hold one random number per month: if it’s lower than the probability, there was an incident that month. Columns M to X hold what it would cost. Z to AC hold the year’s loss with each option.

First put these **check values** in row 1, to know whether the formulas are right:

```text
A1         =1/100
B1         =2/100
C1 to L1   =1/2
M1         40000
N1         100000
O1 to X1   2000
```

Then, the four formulas:

```text
Z1    =SUMPRODUCT((A1:L1<3/100)*M1:X1)       Nothing
AA1   =SUMPRODUCT((A1:L1<15/1000)*M1:X1)     Frequency
AB1   =Z1/2                                  Each loss
AC1   =AA1/2                                 Both
```

`SUMPRODUCT` goes through the twelve months and adds up the cost of only the months that meet the condition. With the check values it has to give **140,000, 40,000, 70,000 and 20,000**. If it doesn’t, correct it before going on.

Now replace the check values with the draws and copy row 1, from A to AC, down to row 1000:

```text
A1 to L1   =RAND()
M1 to X1   =CHOOSE(RANDBETWEEN(1,10),2000,3000,4000,5000,6000,8000,12000,20000,40000,100000)
```

`RAND` gives a number between 0 and 1. `RANDBETWEEN` gives a whole number, and `CHOOSE` takes the amount in that position in the list.

Finally, the results. Put the names of the options in AG1 to AJ1. Write these formulas in AG and copy them across to AJ:

```text
AG2   =COUNTIF(Z$1:Z$1000,0)/10           % of years without losses
AG3   =COUNTIF(Z$1:Z$1000,">30000")/10    % of years over 30,000
AG4   =COUNTIF(Z$1:Z$1000,">60000")/10    % of years over 60,000
AG5   =AVERAGE(Z$1:Z$1000)                average loss over these thousand years
```

If your program is set to another language, the names may be different. If it shows an error at the commas, separate with semicolons.

**The five runs.** Every time you change a cell, the sheet draws everything again. Make use of that: copy the block of results and paste it further down with paste special, **values only**. Do it four times. Then select A1:X1000, copy it and paste it in the same place, values only: the draws are now fixed. The block you see now is the **fifth run** and it’s the one you’ll use. Check it: write something in an empty cell and see that no result changes.

### Route B: Python

Save this as `medidas.py` and run `python3 medidas.py`:

```python
import random

valores = [2000, 3000, 4000, 5000, 6000, 8000, 12000, 20000, 40000, 100000]


def sortear(semilla, anios=1000):
    azar = random.Random(semilla)
    return [[(azar.random(), valores[int(azar.random() * 10)]) for mes in range(12)]
            for anio in range(anios)]


opciones = {
    "nada": (0.03, lambda monto: monto),
    "frecuencia": (0.015, lambda monto: monto),
    "cada perdida": (0.03, lambda monto: monto / 2),
    "las dos": (0.015, lambda monto: monto / 2),
}

print("corrida opcion        sin perdidas  mas de 30000  mas de 60000  promedio")
for semilla in range(1, 6):
    anios = sortear(semilla)
    for nombre, (probabilidad, queda) in opciones.items():
        totales = [sum(queda(monto) for suerte, monto in anio if suerte < probabilidad)
                   for anio in anios]
        cero = sum(total == 0 for total in totales) / 10
        mas30 = sum(total > 30000 for total in totales) / 10
        mas60 = sum(total > 60000 for total in totales) / 10
        promedio = sum(totales) / 1000
        print(f"{semilla:<7} {nombre:<13} {cero:>10.1f} % {mas30:>11.1f} % {mas60:>11.1f} % {promedio:>9.0f}")
```

`sortear` builds a thousand years with twelve pairs each: a random number and an amount. The **seed** (`semilla`) is the number the draw starts from: with the same one, it always comes out the same. Each option has its probability per month and a short function, `lambda`, which says how much of each loss is left to pay. All four use the same draws. The names in the output are, in order, nothing, frequency, each loss and both; the columns are run, option, without losses, over 30,000, over 60,000 and average. Run 5 is the one you’ll use.

### Route C: the ready-made output

If you can’t do either of them, use the one at the end of this page. Run 5 is yours.

### Reading the results

1. **Check.** When doing nothing, a year without losses is twelve months in a row without incidents: 0.97 to the power of 12. Work it out. In the sheet, `=(97/100)^12`. Your fifth run has to be within 5 points. If it isn’t, go over the formulas.
2. Copy the fifth run into your table: years without losses, over 30,000 and over 60,000.
3. Which measure doesn’t change the years without losses? Why?
4. For each option, note the lowest and the highest value of the five runs in “over 30,000”. What’s between the two is **how much it moves on its own**.
5. Compare in pairs: nothing with frequency, frequency with each loss, each loss with both. If the difference in the fifth run is smaller than how much the one that moves more of the two moves on its own, don’t rank them. Which ones can’t you rank?
6. Do the same in “over 60,000”, only with each loss and both.
7. Add the cost of the option to each **drawn** average and rank them. Does it give the same order as your calculation in part 3 in all five runs? Which of the two orders do you use, and why?

**To pick up again:** save the table, the five runs and the sheet with the fixed draws, or the program.

## 5. What insurance leaves out (12 min)

Open [Understanding cyber insurance policies](https://www.ncsc.gov.uk/collection/cyber-insurance-what-you-need-to-know/understanding-cyber-insurance-policies#inclusions-and-exclusions), by the NCSC, the United Kingdom’s cyber security centre. It’s about insurance in that country: elsewhere it may be different. Read “Inclusions and exclusions” and, further down, “Common policy exclusions”.

1. What’s an exclusion, and what happens to a loss that falls under one?
2. Note two kinds of loss that the page says may be excluded or limited.
3. What can insurance do about reputation, and what doesn’t it cover?

**If the page doesn’t open,** write that down and use this summary. An exclusion is a situation that falls outside the policy: if the loss comes from there, the insurance doesn’t pay. Some policies don’t cover money that someone hands over because of a deception. Failures of essential services, such as electricity, and attacks linked to states may also be left out. With reputation, it can help to communicate what’s being done, but it doesn’t cover what the company loses in value.

## 6. Adding the insurance (22 min)

The cooperative receives a fifth option, **without either of the two measures**:

- the premium is **4,500** a year;
- it has an excess of **20,000**: the cooperative pays up to that amount of each incident;
- the insurance pays whatever goes over that, and pays at most **80,000 per incident**. There’s no maximum per year;
- it requires security updates to be installed within 30 days. If any was missing when the incident happened, it pays nothing.

1. Predict: does the total for the average year go down? Does the share of years over 60,000 go down?
2. For each of the ten amounts, note how much the cooperative pays and how much the insurance pays. Work out the average of each column.
3. Work out the average loss per year that’s left, and the total. How much does the insurance give back in an average year, compared with the premium?
4. Add the insurance to your fixed draws:
   - **Sheet:** put the formula below in AD1, copy it down to row 1000 and copy the results column AJ into AK. Try it first in a separate sheet with the check values from part 4: it has to give 40,000.

     ```text
     AD1   =SUMPRODUCT((A1:L1<3/100)*((M1:X1<=20000)*M1:X1+(M1:X1>20000)*20000))
     ```

     It says: if the amount doesn’t go over 20,000, it’s paid in full; if it does, 20,000. It works because no amount on the fact sheet is over 100,000.
   - **Python:** add this line at the end of `opciones` and run it again (`seguro` is insurance):

     ```python
         "seguro": (0.03, lambda monto: monto - min(max(monto - 20000, 0), 80000)),
     ```

   - **Ready-made output:** it’s at the end of the page.
5. With the insurance, how many incidents in the same year does it take to pay more than 60,000? Can it happen? Compare with what the draw gave.
6. When an incident is looked into, it turns out that an update was missing. If that always happens, what’s the total for the average year? And the share of years over 60,000?
7. If the insurance paid at most 30,000 per incident, how much would the cooperative put in for one of 100,000?
8. Name a harm from an incident that the insurance doesn’t repair, even if it pays.

## 7. Two decisions (14 min)

Build a table with the five options: total, years over 60,000 and **what it depends on** to work.

Before deciding, work out one condition: how much does the second measure have to reduce each loss for an incident of 100,000 not to go over 60,000? Compare it with the half the fact sheet promises.

Decide for two cooperatives with this same risk:

- the **first** has savings: it can pay for a very bad year and carry on, and it wants to spend as little as possible over many years;
- the **second** closes if it pays more than 60,000 for incidents in a year.

For each one write the option, the reason with numbers and which figure would make you change. It can be the same option for both, if the reason holds for each one.

## 8. The production company’s note, no guide (18 min)

**Fictional case.** A podcast production company has at most one incident a year, with a 20% probability. It costs 5,000, 10,000, 15,000 or 90,000 pesos, each with the same probability. If it pays more than 50,000 for incidents in a year, it closes. It’s going to choose only one of these options, or none:

- a measure costing 1,500 a year that halves the probability of an incident;
- an insurance policy costing 3,500 a year, with an excess of 10,000, that pays at most 30,000 per incident. The company does everything the policy asks for.

Someone wrote:

> “The measure is cheaper, but it lets incidents through. The insurance takes care of the big ones, which are the ones that can close us down. It costs 2,000 more a year and it’s worth it: with it we don’t close”.

Decide what’s best for the company. Answer with your calculations which part of the note is true and which isn’t. Write down which figure in the policy would have to be different, and from what value, for the note to be right that the company doesn’t close.

Before opening the solution, write down which part of your calculation leaves you with the most doubts.

## The ready-made output

It’s from the program in part 4, on macOS with Python 3.14.3. Look at it only if you chose route C. The options are, in order, nothing, frequency, each loss and both; the columns are run, option, without losses, over 30,000, over 60,000 and average.

```text
corrida opcion        sin perdidas  mas de 30000  mas de 60000  promedio
1       nada                69.6 %         6.0 %         3.1 %      6383
1       frecuencia          82.9 %         2.7 %         1.5 %      3088
1       cada perdida        69.6 %         3.1 %         0.3 %      3192
1       las dos             82.9 %         1.5 %         0.0 %      1544
2       nada                69.4 %         7.1 %         3.3 %      7082
2       frecuencia          83.0 %         3.6 %         1.9 %      3753
2       cada perdida        69.4 %         3.3 %         0.4 %      3541
2       las dos             83.0 %         1.9 %         0.0 %      1876
3       nada                68.9 %         7.6 %         3.3 %      7121
3       frecuencia          82.2 %         3.7 %         1.3 %      3437
3       cada perdida        68.9 %         3.3 %         0.1 %      3560
3       las dos             82.2 %         1.3 %         0.0 %      1718
4       nada                69.3 %         6.4 %         3.5 %      6826
4       frecuencia          83.8 %         3.2 %         2.0 %      3592
4       cada perdida        69.3 %         3.5 %         0.2 %      3413
4       las dos             83.8 %         2.0 %         0.1 %      1796
5       nada                71.3 %         6.2 %         3.2 %      6442
5       frecuencia          84.0 %         3.4 %         2.0 %      3615
5       cada perdida        71.3 %         3.2 %         0.1 %      3221
5       las dos             84.0 %         2.0 %         0.0 %      1808
```

For part 6, after writing your prediction (`seguro` is insurance):

```text
corrida opcion        sin perdidas  mas de 30000  mas de 60000  promedio
1       seguro              69.6 %         0.6 %         0.0 %      3323
2       seguro              69.4 %         1.0 %         0.0 %      3602
3       seguro              68.9 %         0.6 %         0.0 %      3641
4       seguro              69.3 %         0.6 %         0.0 %      3386
5       seguro              71.3 %         0.6 %         0.0 %      3342
```
