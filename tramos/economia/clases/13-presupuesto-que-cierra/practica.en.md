---
original: ef6e0d9e0e4b
---
**Help allowed:** no help for choosing or for the calculations. Use paper or a spreadsheet and this class’s readings. In part 1 you open two pages and you can use a translator. In part 4 you can use the documentation for your spreadsheet or for Python. Write each prediction before doing the calculation.

# Eight requests and a cap (144 min)

**Fictional case.** A chain of toy shops has money for its systems and eight requests on the list. They don’t all fit. You have to choose, show that every month balances and decide again when the cap is lowered halfway through the year.

You can stop at the end of part 5 and carry on another day. Save the fact sheet, your month-by-month sheet and the spreadsheet or the program.

## The fact sheet

| Request | Initial payment | Monthly payment | Starts in | Hours per month, minimum to maximum |
| --- | --- | --- | --- | --- |
| **A.** Backups kept away from the shops | 900 | 200 | January | 7 to 19 |
| **B.** A manager for shared passwords | 1,200 | 100 | February | 9 to 21 |
| **C.** A central log of what happens on the machines | 600 | 300 | March | 13 to 21 |
| **D.** A person who checks the alerts from C every day | 400 | 350 | May | 33 to 37 |
| **E.** A filter for phishing emails | 400 | 100 | April | 13 to 23 |
| **F.** Replacing machines that no longer get updates | 2,700 | 0 | May | 20 to 34 |
| **G.** An agent that sorts the help requests | 2,400 | 500 | August | 30 to 44 |
| **H.** An external review of the online shop | 2,400 | 0 | September | 27 to 37 |

1. There’s **24,000** pesos for the year. 6,000 comes in on 1 January, 6,000 on 1 April, 6,000 on 1 July and 6,000 on 1 October. There are no savings and no credit.
2. The initial payment goes out once, in the month the request starts. The monthly one goes out from that month, included, until December.
3. The hours are those the request saves or avoids losing per month, from the month it starts. They add up.
4. Each request is taken whole. The starting month is set by the seller and doesn’t move. What doesn’t start in its month doesn’t start this year.
5. **A is mandatory:** a signed contract asks for it. **D is useless without C.**
6. The **criterion** is the largest total of minimum hours over the year. Money left over scores nothing.
7. All the numbers are invented. Don’t use them for a real organization.

## 1. What the sources say (16 min)

Open [The Green Book 2026, “Critical success factors”](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#critical-success-factors), a British guide for public spending. Read the first paragraph, table 4 and the paragraph after the table. Words that help: *affordability*, that it can be paid for; *achievability*, that it can be done; *constraints*, outside conditions that limit which options are possible; *timing*, when things have to happen.

1. What is a *critical success factor*? Which of the five is like your cap?
2. What examples of *constraints* does it give? Which ones are like two conditions on the fact sheet?

Then read the opening section of [Cash flow](https://en.wikipedia.org/wiki/Cash_flow), on Wikipedia.

3. What does cash flow count: what comes in, what goes out or both?
4. A company can be profitable and have cash problems. In which column of a monthly sheet would you see it?

**If a page doesn’t open,** make a note of it and use this summary. The Green Book gives this name to what an option must have to achieve its objectives. It names five: that it meets the objectives and fits with everything else, that it uses resources well, that there are capable suppliers, that it can be paid for and that it can be carried out. Among the outside conditions it counts what the law requires, ethics, what society accepts and timing. On Wikipedia, cash flow is the payments that go into or out of a business or a project.

> **Source:** summary of “Critical success factors”, in [The Green Book 2026](https://www.gov.uk/government/publications/the-green-book--2/the-green-book-2026#critical-success-factors), by HM Treasury, [Open Government Licence 3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/), and of [Cash flow](https://en.wikipedia.org/wiki/Cash_flow), by Wikipedia contributors, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary.

## 2. The reserve and the sum for the year (14 min)

Before looking at the requests, set aside **2,000** from the first part. That leaves 4,000 for January and 22,000 for the year.

1. Write in one sentence what that reserve is for and what it isn’t for.
2. Say whether you’d use it in each case: a) the machine that keeps the backups breaks, out of warranty; b) in August the site’s domain name has to be renewed, as it is every year; c) a request on the list is 50 short of fitting.
3. Complete one row per request: how much it pays this year, how many hours it gives at least and at most over the year, and how much it would pay next year. Count the months carefully: one that starts in March runs for 10.

| Request | Pays this year | Minimum hours | Maximum hours | Would pay next year |
| --- | --- | --- | --- | --- |
| A | 3,300 | 84 | 228 | 2,400 |
| B | | | | |
| … | | | | |

**Control:** the first column adds up to 23,700 and the minimum hours to 1,112. If yours don’t, check the months.

## 3. Choosing by hand (24 min)

1. Someone says: “The eight add up to 23,700 and there’s 24,000. They all fit”. Predict whether they’re right and why.
2. Choose a combination with the criterion on the fact sheet. It has to meet the conditions in line 5.
3. Build the sheet for that combination: one row per month, from January to December, with what comes in, what goes out and the balance. January starts with 4,000, because the reserve is no longer there.
4. If any month comes out negative, change the combination and calculate again. Note down which month failed and what you changed.
5. Write whether you think there’s a better one.

**Control:** December’s balance is 22,000 minus the total of “Pays this year” for what you chose.

## 4. The 256 combinations (22 min)

Each request is either in or out: that makes 256 combinations. Choose **one** of the two ways to go through them.

### Way A: Python

Save this program as `presupuesto.py` and run `python3 presupuesto.py`. The names in it are in Spanish:

```python
from itertools import combinations

# pago inicial, pago mensual, mes de inicio, horas mínimas, horas máximas
pedidos = {
    "A": (900, 200, 1, 7, 19),
    "B": (1200, 100, 2, 9, 21),
    "C": (600, 300, 3, 13, 21),
    "D": (400, 350, 5, 33, 37),
    "E": (400, 100, 4, 13, 23),
    "F": (2700, 0, 5, 20, 34),
    "G": (2400, 500, 8, 30, 44),
    "H": (2400, 0, 9, 27, 37),
}

# Lo que cambia en junio
desde = 1
caja = -2000
partes = {1: 6000, 4: 6000, 7: 6000, 10: 6000}
disponibles = "ABCDEFGH"

def saldos(grupo):
    saldo, lista = caja, []
    for mes in range(desde, 13):
        saldo += partes.get(mes, 0)
        for p in grupo:
            inicial, mensual, inicio = pedidos[p][:3]
            if mes == inicio:
                saldo -= inicial
            if mes >= inicio:
                saldo -= mensual
        lista.append(saldo)
    return lista

def horas(grupo, columna):
    return sum(pedidos[p][columna] * (13 - max(pedidos[p][2], desde)) for p in grupo)

probadas, entran = 0, []
for cantidad in range(len(disponibles) + 1):
    for grupo in combinations(disponibles, cantidad):
        probadas += 1
        cumple = "A" in grupo and ("D" not in grupo or "C" in grupo)
        if cumple and min(saldos(grupo)) >= 0:
            entran.append((horas(grupo, 3), horas(grupo, 4), "".join(grupo)))

entran.sort(reverse=True)
print(probadas, "combinaciones;", len(entran), "sirven")
for minimo, maximo, grupo in entran[:4]:
    print(grupo, minimo, "a", maximo, "horas; saldos:", saldos(grupo))
```

The comment above `pedidos` (requests) says what each number is: initial payment, monthly payment, starting month, minimum hours and maximum hours. `combinations` builds the groups without repeating any. `caja` (cash) starts at −2,000 because the reserve comes out of the first part. `desde` (from) is the month where the count starts, `partes` (parts) says how much comes in and in which month, and `disponibles` (available) lists the requests you can choose. `saldos` (balances) does your sheet month by month. `cumple` (meets) checks the conditions in line 5. The ones that work are sorted by minimum hours, and the first four are shown. On the screen, `sirven` means “work” and `horas`, “hours”.

### Way B: spreadsheet

In a new sheet, put the eight requests in columns A to H. Row 1 holds their letters. Rows 2 to 5 hold what each one has paid **by the end** of March, June, September and December. Row 6 holds its minimum hours for the year. Column A looks like this: 1500, 2100, 2700, 3300 and 84.

**Control:** rows 2 to 5, added from A to H, come to 3,800, 10,100, 19,050 and 23,700.

Those four months are enough because they’re the last ones before each payment in. From row 11 on, each row is a combination: 1 if the request is in and 0 if it isn’t.

```text
A11   =MOD(INT((ROW()-11)/2^(COLUMN()-1)),2)
I11   =4000-SUMPRODUCT($A$2:$H$2,$A11:$H11)
J11   =10000-SUMPRODUCT($A$3:$H$3,$A11:$H11)
K11   =16000-SUMPRODUCT($A$4:$H$4,$A11:$H11)
L11   =22000-SUMPRODUCT($A$5:$H$5,$A11:$H11)
M11   =IF(AND(MIN(I11:L11)>=0,A11=1,D11<=C11),SUMPRODUCT($A$6:$H$6,$A11:$H11),"no")
```

Copy A11 across to H11, and then the whole of row 11 down to row 266. The first formula hands out ones and zeros so that no row is repeated. `SUMPRODUCT` adds only the requests that have a 1. I to L are the balances for the four months. M gives the hours if everything is met, and “no” if something fails: `D11<=C11` stops you choosing D without C.

In O1 put `=COUNT(M11:M266)`, how many work. In O2, `=LARGE(M11:M266,1)`, and in O3 the same with 2: the best and the second best. Look for those numbers in column M and read the ones in their row.

If your program uses another language, look up the name of each function in its help. If it gives an error at the commas, separate with `;`.

### What you have to note down

1. How many of the 256 work? Which is the best and which comes next?
2. Is your choice from part 3 among the ones that work? How many hours was it from the best?
3. A, C, D, E, F, G and H together pay 21,400 over the year, less than 22,000, and add up to 1,013 hours. Why don’t they appear?
4. Compare the maximums of the first two. Which would you choose if the criterion were the largest total of maximum hours? Write a sentence that says so without changing the criterion.

**If you can’t use either way,** make a note of it, open the solution only at part 4 and carry on from there.

## 5. What is already committed (8 min)

From here on use the best combination from part 4, even if it isn’t yours.

1. Add up its monthly payments. How much is committed for the following year, if everything carries on?
2. The following year they have 24,000 again and set aside 2,000 again. How much is left for new requests?
3. And if the cap were 19,200, with the same reserve?

**To pick up later:** save the sheet for that combination. June’s balance is the starting point for what follows.

## 6. June: 4,800 less (26 min)

It’s 30 June and everything for the month has been paid. You’re told that the cap for the year drops by 20%: from 24,000 to **19,200**. The difference of 4,800 comes out of the two parts still to be received, half from each. In July and in October **3,600** comes in instead of 6,000.

- From July any request can be cut, except A. There’s no penalty, and nothing already bought can be resold.
- A request that’s cut stops being paid and stops giving hours. It doesn’t come back this year.
- B can no longer get in: it didn’t start in its month. G and H still can.
- The reserve stays aside, for the same purpose.

1. Predict: is it enough to take out a single request? Which one?
2. Build the new list: for each request, what’s left to pay from July to September, what’s left from July to December and the minimum hours from July to December.
3. Choose by hand, with the same criterion, and do the sheet from July to December. Start from June’s balance.
4. Answer each proposal with a number:
   - a) “Let’s take out F, the most expensive thing we pay for: 2,700”.
   - b) “Let’s take out only G, and leave the rest as it is”.
   - c) “Let’s keep A, C, D, E and F, and add H: in December there’s 700 left over”.
   - d) “In c we’re only just short. Let’s take it from the reserve”.

**Check it.** In the program, change the four lines under “Lo que cambia en junio” (what changes in June). `caja` takes June’s balance:

```python
desde = 7
caja = ...
partes = {7: 3600, 10: 3600}
disponibles = "ACDEFGH"
```

Now it goes through 128 combinations, because B is out.

In the spreadsheet, replace rows 4, 5 and 6 with your new list. In K11 change 16000 to June’s balance plus 3600. In L11 change 22000 to June’s balance plus 7200. Write 0 in I11 and in J11, and add `B11=0` inside the `AND` in M11. Then copy row 11 down to row 266.

If your choice doesn’t match, first look for an initial payment counted again.

## 7. Five lines, and a question (12 min)

1. Write **five lines** for the person who approved the budget: what will no longer be done and since when, what risk remains and what the sum of hours doesn’t say.
2. The people who do review H tell you it could also start in October. Predict whether anything changes. Then change H’s month and go through the combinations again, or do the sheet for proposal c with H in October. In the spreadsheet, H becomes 0 in row 4, stays at 2400 in row 5 and drops to 81 hours in row 6. How many hours are gained or lost?
3. What would you have asked each supplier before cutting?

## 8. The skating rink, with no guide (22 min)

**Fictional case.** A skating rink receives money in January and in July. It’s 1 July. The second part was going to be 4,500 and came in at **3,000**. June’s balance was 300, and there’s another 500 in a reserve for what breaks and can’t wait. Nothing else comes in until the end of the year. The criterion is the largest total of minimum hours, and everything can be cut with no penalty and no resale, except what is mandatory.

| Request | Already paid | Left to pay | Hours per month |
| --- | --- | --- | --- |
| S. Access control with a card | 1,600 to start, plus 250 per month | 250 per month | 12 to 18 |
| T. Backups; a signed contract requires them | 400 to start, plus 100 per month | 100 per month | 3 to 6 |
| U. New machines | 1,200 in May | Nothing | 8 to 10 |
| V. Alerts on the phone when something fails; useless without W | Nothing | In August, 200; and 120 per month from August | 16 to 24 |
| W. A dashboard with the state of the machines | Nothing | In July, 300; and 90 per month from July | 5 to 9 |
| X. An external review | Nothing | In November, 1,400 | 14 to 22, from November |

Someone wrote:

> “We’ve already put 1,600 into S: it’s the last thing to cut. Let’s take out U, which cost 1,200, and the backups, which are what saves the least. With that we can add V, which gives the most hours per month”.

Decide what stays, what is cut and what starts. Answer each sentence with a number or a condition. Write how much is left over in December, how much is committed for the following year, two lines on what will no longer be done and what risk remains, and a fact that would make you change your decision.

Before opening the solution, note down how firm your choice seems to you.
