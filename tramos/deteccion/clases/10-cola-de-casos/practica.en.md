---
original: 0a629e196565
---
# Sixty alerts and five places

The practice adds up to 175 minutes in seven parts. You can stop at the end of any of them: “To pick up again” says what to keep. If you do it in two sessions, the best break is at the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab’s README and the linked pages. It’s for looking up how something is written, not for being given the answer. In part 7, **no help**. Everything is free and needs no account.

**Before checking,** write down what you expect to see. **Afterwards,** compare and explain the difference.

You need Linux or macOS, with Bash and Python 3.9 or later. On Windows, WSL will do, the Linux that is installed inside Windows. Nothing else gets installed. If you can’t use a computer like that, open `datos/alertas.csv` in the repo, do parts 2, 3 and 7 on paper and follow the output in the solution; write “read”, not “ran”.

**If something fails, don’t go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

**Fictional case.** It’s Thursday 19 November 2026, 17:00 UTC. The Biblioteca Rodante Amancay, a travelling library that lends books from a branch and a bus, received 60 alerts during the day. Irene Paz, Tomás Luna and Rocío Vera work there, with the accounts `irene`, `tomas` and `rocio`. They share the account `mostrador` (front desk). There’s also a service that copies the data, `copias` (backups), and an AI agent that tidies the catalogue, `asistente-catalogo`. Today there’s time to look at **five cases**.

Each alert already has its context added: who acted, the machine’s importance according to the inventory and whether a planned job explains it. What isn’t known was left empty.

The lab’s files are in Spanish. These are the words you’ll see most:

| In the lab | Meaning |
| --- | --- |
| `gravedad` | severity, as set by the tool |
| `importancia`: `alta`, `media`, `baja` | importance: high, medium, low |
| `evidencia`: `dos fuentes`, `una fuente`, `indicio` | evidence: two sources, one source, hint |
| `espera`: `ahora`, `hoy`, `igual` | waiting: now, today, same |
| `previsto` | planned |
| `origen` | the address someone acted from |
| `compartida` | shared |
| `sin dato`, `falta` | no data, missing |

## 1. Get the files and read the guide (25 min)

1. If you don’t have the lab: `git clone --depth 1 https://github.com/pathsto/ciberseguridad`. Without `git`, on that same page, **Code** and **Download ZIP**; in that case the folder is called `ciberseguridad-main`. Then:

   ```sh
   cd ciberseguridad/tramos/deteccion/labs/10-cola-de-casos
   python3 --version
   bash preparar.sh
   ls trabajo
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar.sh` creates `trabajo/` (work), where you’ll write. **Don’t open `revisar.py` until you finish part 4:** it has the grouping rule solved.
2. Read RS.MA, RS.MA-02 and RS.MA-03 in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf). They’re three rows of a table, on pages 26 to 28 by the printed number. It talks about incidents, that is, problems already confirmed. Here the same idea is used one step earlier, with cases that may or may not turn out to be incidents. Answer in your own words and copy the short sentence you rely on:
   - Why aren’t incidents handled in order of arrival?
   - Which examples of factors does RS.MA give for evaluating the risk?
   - In RS.MA-02, what do you do first with a new report, and what do you estimate afterwards?
   - Which four things does RS.MA-03 propose for deciding how quickly to respond?
3. Look at what you have to work with, and read in the README what each column means:

   ```sh
   cat datos/equipos.csv datos/calendario.csv
   ```

**To pick up again:** keep your answers and the `trabajo/` folder.

## 2. Fifteen alerts, by hand (30 min)

1. Look at the first fifteen:

   ```sh
   python3 ver.py alertas 15
   ```

   They’re in order of arrival. Watch the time: an alert can arrive after another that is more recent.
2. Group them into cases, on paper. Two go together if they have **the same known identity, the same machine and up to 30 minutes since the previous one in that case**. Exactly 30 counts. It helps to order them by time first.
3. Copy them into `trabajo/mano.csv`. After each comma goes whatever name you want to give the case:

   ```sh
   nano trabajo/mano.csv
   ```

   In `nano`, Ctrl-O and Enter save, and Ctrl-X exits.
4. Write down how many cases you got and which two alerts you hesitated over. Then:

   ```sh
   bash check.sh mano
   ```

   If something doesn’t match the rule, it says which alert to look at again, not where it goes.
5. The rule separates two cases of `irene` that happened within the same hour. Would it help whoever reads one to know about the other? Why isn’t that enough to make a single case?

**To pick up again:** keep `mano.csv` and your answers.

## 3. What goes wrong with the address alone (15 min)

1. With the same fifteen, write down which groups would come out if you used only the `origen` column and the same time limit.
2. Compare with the program, which does it with all sixty:

   ```sh
   python3 ver.py ip
   ```

3. Look in the output, between 08:00 and 09:00, for:
   - a group that puts separate matters together. How many of your cases are in there? What could someone wrongly believe about `irene`?
   - one of your cases that ended up split into two groups. What changed between one alert and the other?
4. Write in one sentence what an address points to and what it doesn’t.

**To pick up again:** keep your answers.

## 4. Let the program do it (25 min)

1. Open `trabajo/cola.py` and read the `agrupar` (group) function. It goes through the alerts by time. In `ultimo` (last) it keeps, for each identity and machine, the most recent case. Before filling anything in, follow alerts A01, A02 and A06 on paper.
2. Fill in gaps (`hueco`) 1 and 2:
   - **Gap 1:** the alert has an identity. An empty value is `""`. For Python, `"" == ""` is true: without this condition, two alerts with no identity would go together.
   - **Gap 2:** between `caso[-1]`, which is the last alert in the case, and `a`, no more than `PLAZO` (the time limit) went by. The function `minutos(una, otra)` is already written.
3. **Predict** whether the 60 alerts will give more or fewer than 20 cases. Then:

   ```sh
   bash check.sh casos
   ```

   It tries your function with eight situations and with the sixty alerts in twenty different orders. If one fails, it says what came out and what should.
4. Compare with your work by hand. This command shows the case that holds that alert, with the detail of each one:

   ```sh
   python3 ver.py caso A01
   python3 ver.py caso A34
   ```

5. There are four alerts in A34’s case. Which ones does the calendar explain? Can the case be taken as planned?

**To pick up again:** keep `trabajo/`. This is a good place to stop.

## 5. Your criterion, written and programmed (40 min)

1. Look at the cases in the order given by the severity the tool assigned:

   ```sh
   python3 ver.py gravedad
   ```

   Write down the first five. Read those five with `python3 ver.py caso`, and three others that catch your eye.
2. **Before programming**, fill in `trabajo/criterio.md`. Choose three weights between 1 and 5 and write why. There are no right weights: they have to suit this library and you have to be able to defend them. Also decide how much a missing value is worth and what you do with a tie. The headings ask, in order: what joins two alerts in a case; what is at stake (importance), its weight and why; how firm the evidence is, its weight and why; whether waiting makes things worse, its weight and why; what a missing value is worth and why; what happens to a case the calendar explains in full; which goes first in a tie; and what this criterion doesn’t look at.
3. With your criterion and the table from step 1, write down which five cases you expect to see first.
4. Fill in the rest of `cola.py`:
   - **The weights**, in `PESOS`.
   - **Gap 3:** the points for a missing value. They have to be more than those of the lowest value.
   - **Gap 4:** true if `caso` is missing that `factor`. It’s written much like the `if` in `puntos` (points).
   - **Gap 5:** the sum of weight times points. `sum(… for f in PESOS)` adds something up for each factor.
   - **Gap 6:** what decides a tie. A case has `caso["desde"]`, the time it started, and `caso["id"]`. You can put more than one, separated by commas.
5. Check:

   ```sh
   bash check.sh cola
   ```

   It doesn’t say whether your order is good. It checks that a higher value never moves a case down, that what’s missing is visible and doesn’t count as the lowest, that what’s planned goes after something equal and unexplained, and that the same data give the same order.
6. Look at your queue:

   ```sh
   python3 ver.py cola
   ```

   The `?` marks a score with a missing value. Compare the first five with your prediction and with the severity ones.
7. Answer:
   - Choose a case that severity put among the five and your queue didn’t. Which value moved it down?
   - Choose one that went the other way. Which value moved it up?
   - The case with the most alerts, what place did it end up in? Does that seem right to you?
8. If a case ended up where you wouldn’t put it, don’t change its own score: find which part of the criterion puts it there. If you correct a weight, write the reason in `criterio.md` and run everything again.

**To pick up again:** keep `trabajo/` and your answers.

## 6. Moving a weight (20 min)

1. Choose the weight you can defend least. **Predict** which cases will enter or leave the five if you add one to it. This example sets the evidence to 3; change the factor and the number to yours:

   ```sh
   python3 ver.py mover evidencia 3
   ```

   The change only lasts for that command: `cola.py` stays the same.
2. Now all the weights, one more and one less each time:

   ```sh
   python3 ver.py barrido
   ```

   Which cases are always there? Which ones come and go?
3. See which place depends on a missing value:

   ```sh
   python3 ver.py huecos
   ```

   For each case with a gap, it shows what place it would have with each possible value.
4. Write three sentences for whoever will deal with them: which cases are safely in with the weights you tried, which place is the most debatable and which value you’d look for first.

**To pick up again:** keep `trabajo/` and your sentences.

## 7. A new case, with no help (20 min)

**Fictional case.** A puppet theatre groups its alerts with the same rule, but with a time limit of **20 minutes**. `taquilla` (box office) is a shared account. The machine `luces` (lights) is new and isn’t in the inventory.

```text
id  hora   identidad               equipo     importancia  evidencia    espera
T1  10:00  leo                     boleteria  alta         una fuente   igual
T2  10:08  taquilla (compartida)   boleteria  alta         indicio      igual
T3  10:20  leo                     boleteria  alta         dos fuentes  igual
T4  10:41  leo                     boleteria  alta         una fuente   ahora
T5  10:45  sin dato                luces      sin dato     una fuente   hoy
T6  10:50  sin dato                luces      sin dato     una fuente   hoy
T7  11:00  mia                     impresora  baja         dos fuentes  ahora
T8  11:04  mia                     impresora  baja         dos fuentes  ahora
T9  11:09  mia                     impresora  baja         dos fuentes  ahora
```

Its criterion: importance 2, evidence 1 and waiting 2; a missing value counts as 3; in a case, each factor takes the highest value among its alerts; if they tie, the one that started earlier goes first. There’s time for **three** cases.

On paper, without running anything:

1. Which cases are there?
2. What score does each one have, and in what order do they go?
3. If the weight of the evidence goes from 1 to 2, which case enters the first three and which one leaves?
4. With the original weights, which value would you find out first, and what happens to the queue if it turns out to be “low”?
5. Which two cases are worth reading together even though the rule separates them? What suggests it, and what doesn’t it prove?
