---
original: 4ffb24496691
---
**Help allowed:** in parts 1 and 5, **documentation**: a dictionary for the page, and the lab’s README. In the rest, **no help**: paper, a calculator or a spreadsheet, and this class’s readings. Write each prediction before checking it.

# Eight services and a way out (154 min)

**Fictional case.** A music school uses eight services. The one that handles enrolments has announced a price rise. Before deciding, you want to know who the school depends on and whether it could really leave.

The practice has two halves. You can stop at the end of part 4 and carry on another day: save the map and the calculation.

## 1. What the guide says (18 min)

Open [Managing technical lock-in in the cloud](https://www.gov.uk/guidance/managing-technical-lock-in-in-the-cloud), on GOV.UK. Read two parts: “The different types of lock-in” and “Balancing risk and opportunity in the cloud”.

1. Write in your own words the three causes of technical lock-in the guide names.
2. What example does it give of something hard to move that may be worth it, and why? And of something to avoid?
3. What do some organisations do, from time to time, to know whether they can switch supplier?
4. Which two things does it say have to be estimated about leaving?

**If the page doesn’t open,** note it down and use this summary. The causes: other suppliers not offering anything equivalent, what’s been built relying on doing things a certain way, and a lack of people who know how to do it differently. Serverless technology, where the supplier takes care of the servers, is worth exploring: it’s hard to move, but it handles tasks such as installing patches by itself. So is a machine learning model that’s already trained: you don’t have to build and train it. An obscure file store, chosen for a handy feature, is to be avoided if it doesn’t use common standards. Some organisations re-estimate the cost of switching from time to time, and to do that they rebuild or test important parts with another supplier. The cost of leaving and the time are estimated.

## 2. The map (26 min)

This is **everything** that’s known. The suppliers have a letter.

1. **Domain.** It’s the school’s name on the internet: the email and the website are found with it. P provides it. To take it away, P gives a transfer code, and the process takes up to 10 days.
2. **Email.** Q provides it. Messages are downloaded in MBOX, a format several programs open. You have to give 30 days’ notice. Messages arrive at addresses with the school’s domain.
3. **Single account.** With one user you sign in to several programs. Q provides this too. It hands over the list of users in CSV, without the passwords, with 30 days’ notice. Each time someone signs in, it sends a code to the school’s email.
4. **Files.** Sheet music and recordings, at T. They’re downloaded just as they were uploaded, with 30 days’ notice. You sign in with a user of T’s own.
5. **Website.** S provides it. When you leave, it only hands over a PDF of each page, the same day. People arrive through the domain. On its status page, S says that its servers are T’s.
6. **Enrolments.** Who studies what and how much they pay. R provides it, and hands over the data in JSON with 60 days’ notice. You sign in with the single account. The contract says everything runs on T’s servers.
7. **Billing.** U does it, and hands over the payments in CSV with 90 days’ notice. Every morning it takes from Enrolments the list of who pays and how much. Without that list, it doesn’t bill.
8. **Backups of the files.** V makes them, with 30 days’ notice. It hands them over in a format only V’s program opens. According to its help pages, it keeps them on T’s servers.

Build a table with one row per service and these columns: **service, supplier, what it’s used for, format, time needed to leave, relies on**. In the last one, write only what it needs **directly** to work: a service on the list or a supplier. If it doesn’t need anything, write “nobody else”.

Then draw the arrows on paper: from each service to what it needs.

**Check:** there are 8 rows and 7 suppliers, because Q provides two services. Not counting the one from each service to its own supplier, there are 8 arrows, or 9 if the backups point to Files and also to T. If you get another number, reread the notes looking for “with it”, “sign in with”, “servers” and “takes from”.

## 3. Cross out one at a time (16 min)

Imagine that a supplier stops working for a whole week. During that week nobody has an open session: everyone has to sign in again. Whatever relies on something that stopped also stops.

**Before following the arrows,** write down which supplier you think stops the most services.

1. Cross out the seven suppliers, one at a time, rubbing out the previous mark. Note which services stop and how many there are, counting its own.
2. Which one stops the most? Compare with your prediction.
3. Which services stop if P fails even though their note doesn’t mention the domain?
4. Suppose T loses for ever what it had stored. Where’s the backup of the sheet music?
5. V is telling the truth: it makes a backup every day. Which sentence about that backup would be false?

Choose three dependencies from the map, with at least one you’d accept and one you’d change. Complete:

| Dependency | What it gives me | What happens if it fails for a week | How hard it is to leave, and why | Decision | What would make me review it |
| --- | --- | --- | --- | --- | --- |

## 4. The price rise (22 min)

R charges 500 per month today. From month 1 it’s going to charge **700**. W, another supplier, does the same for **550** per month. Moving to W costs **3600**, once, before month 1:

- 2500 in hours to move the data and check it;
- 550 in hours to learn how to use it;
- 550 for one month of W in parallel, to test. That month R is paid anyway, whether the school leaves or not: that’s why it isn’t in the calculation.

Both prices stay fixed for three years and there are no other costs.

**Predict** from which month it’s worth leaving. Then build the table in a spreadsheet or on paper, with months 1, 12, 23, 24, 25 and 36. If the month is in cell A2, the formulas are:

```text
Staying:    =700*A2
Leaving:    =3600+550*A2
```

1. In which month do they tie and from which one is it worth leaving? Get there with a division too, and compare.
2. Someone says: “Today we pay 500 and W charges 550. And on top of that we have to put in 3600. We’ll never get it back”. Answer them.
3. Two years ago, the school paid 1200 for R to adapt the program. Does it change your calculation?
4. What’s best if the school is going to use the service for 12 months? And for 36? By how much?
5. The school plans to carry on for 36 months and asks R for a better price. At what monthly price would staying come to the same?
6. The period is 36 months and moving the data ends up costing double: 5000 instead of 2500. What’s best?

Write the decision in one sentence: “It’s worth… if…”. Next to it, which number in the calculation you know least about.

**To pick it up later:** save the map, the crossing-out table, the calculation and your sentence. In the second half you’re going to rehearse leaving R.

## 5. Rehearse the exit (24 min)

R handed over an export with the 200 enrolments, in **JSON**: a text where each piece of data goes with its name next to it. You’re going to turn it into **CSV**: one line per record and the data separated by commas, which any spreadsheet opens.

**What you need.** Linux or macOS, with Bash and Python 3.9 or later. Nothing else gets installed, and once the lab is downloaded nothing uses the network. On Windows, WSL will do: it’s the Linux that’s installed inside Windows. **If you can’t run Python,** read the programs, make the predictions and use the outputs in the solution. Write down “read”, not “run”.

Open a terminal. `git clone` downloads a copy of the path, `cd` goes into a folder and `preparar.sh` copies the files to `trabajo/`, where you’re going to work:

```sh
git clone --depth 1 https://github.com/pathsto/ciberseguridad
cd ciberseguridad/tramos/economia/labs/11-ensayar-una-salida
bash preparar.sh
cd trabajo
```

If you don’t have `git`, go to that address with your browser, click **Code** and **Download ZIP**, and unzip it. The first folder will be called `ciberseguridad-main`. If something else fails, don’t carry on: look at “If something fails” in the lab’s README.

The lab’s files are in Spanish. These are the words you need:

| In the lab | In English |
| --- | --- |
| `numero`, `persona`, `taller`, `alta` | number, person, workshop, start date |
| `cuota`, `correo`, `estado` | fee, email, status |
| `registros`, `cuotas por`, `Coinciden`, `NO coinciden` | records, fees adding up to, they match, they do NOT match |
| `bien`, `FALLA`, `no está`, `era … y quedó …` | fine, FAILURE, it’s missing, it was … and ended up as … |

1. `head -n 5` shows the first five lines of a file. Look at the export and write down the names of the seven pieces of data in each enrolment:

   ```sh
   head -n 5 exportacion.json
   ```

2. Read the program that converts it, `pasar.py`:

   ```python
   import csv
   import json

   with open("exportacion.json", encoding="utf-8") as archivo:
       inscripciones = json.load(archivo)["inscripciones"]

   columnas = list(inscripciones[0])

   with open("salida.csv", "w", encoding="utf-8", newline="") as archivo:
       escritor = csv.DictWriter(archivo, fieldnames=columnas)
       escritor.writeheader()
       escritor.writerows(inscripciones)

   print("Listo: salida.csv")
   ```

   It reads the list of enrolments, takes the names of the data from the first one, writes them as a header and then writes one line per enrolment.

3. **Predict:** how many lines is `salida.csv` going to have? Run the program. `wc -l` counts lines:

   ```sh
   python3 pasar.py
   wc -l salida.csv
   head -n 4 salida.csv
   ```

4. Find the first singing enrolment with `grep -m 1 Canto salida.csv`. What’s different about the workshop, and what would happen without it?

5. `volver.py` reads both files again. For each one it counts the records and adds up the fees. Predict what it’s going to say and run it:

   ```sh
   python3 volver.py
   ```

   **Check** both numbers against the second line of `pantalla.txt`, which copies what R shows: `head -n 2 pantalla.txt`.

Don’t open `salida.csv` with a spreadsheet and save it: it can change numbers that start with zero, such as `0001`. Excel [removes them by itself](https://support.microsoft.com/en-us/office/keeping-leading-zeros-and-large-numbers-1bf7b935-36e1-4985-842f-5dfa51f85fe7).

## 6. What each check sees (16 min)

There’s a stricter check: `check.sh` compares the CSV with the export, record by record and field by field.

```sh
bash ../check.sh
```

Now you’re going to break some copies on purpose. `cp salida.csv prueba.csv` makes the copy. Open it with a text editor: `nano prueba.csv`, for example. In `nano`, Ctrl+O and Enter save, and Ctrl+X exits.

- **Copy 1:** delete the line for enrolment `0001`.
- **Copy 2:** copy `salida.csv` again and swap the fees of `0001` and `0002`: `0001` ends up with 130 and `0002`, with 110.

**Before running anything,** complete the first two columns with “sees it” or “doesn’t see it”:

| | Prediction: `volver.py` | Prediction: `check.sh` | Result: `volver.py` | Result: `check.sh` |
| --- | --- | --- | --- | --- |
| A record is missing | | | | |
| Two fees swapped | | | | |

With each copy, run both:

```sh
python3 volver.py prueba.csv
bash ../check.sh prueba.csv
```

1. Explain with a calculation why `volver.py` doesn’t see one of the two mistakes.
2. Which mistake could neither of them see, even if the programs are well made?

## 7. What didn’t come (14 min)

This is what R shows on the screen for one of the enrolments:

```text
ESCUELA DE MÚSICA · Inscripciones                         30/11/2026
200 inscripciones · cuotas por 19945 · 17 con aviso

Inscripción 0041
  Persona ............ P-306
  Taller ............. Canto, nivel inicial
  Empezó ............. 24 de noviembre de 2023
  Cuota por mes ...... 90
  Cuota trimestral ... 270
  Contacto ........... p306@example.org
  Situación .......... pausada
  Aviso .............. No escribirle: lo pidió el 12 de mayo
```

In English, from top to bottom: 200 enrolments, fees adding up to 19945, 17 with a notice. Enrolment 0041: person; workshop (singing, beginners’ level); started on 24 November 2023; monthly fee; quarterly fee; contact; situation (paused); notice (“Don’t write to them: they asked on 12 May”).

The quarterly fee is always three times the monthly one. `cat pantalla.txt` shows two more enrolments. And this is the same enrolment in the export:

```sh
grep 0041 exportacion.json
```

1. Make a list of the nine pieces of data on the screen, counting the number. Next to each one note: which name it has in the export, whether it isn’t there but can be worked out, or whether it isn’t there and there’s no way to recover it.
2. Which is the important piece of data that didn’t come? Say what would happen to someone if the school leaves without it.
3. How many enrolments have it, and where does that number come from?
4. Write what you’d do before leaving so as not to lose it and how you’d check that you have all of it.
5. Copying each notice by hand takes 3 minutes, and an hour is worth 25. Add it to the cost of leaving. Does the month in part 4 change?

**Check your list:** the seven pieces of data in the export have to appear once each. The ones left over on the screen are the ones that didn’t come.

## 8. The film club, without a guide (18 min)

**Fictional case.** A film club uses a program to sell tickets. Today it pays 200 per month, with no contract. The supplier offers it **150 per month if it signs for 36 months**. If it leaves before that, it still pays for the remaining months.

The room it runs in is on loan for 18 months. In month 18, the owners decide whether to lend it for 18 more. If they don’t, the film club closes and doesn’t need the program. Nobody knows today what they’ll decide. The prices aren’t going to change.

The film club has already rehearsed leaving: it downloaded all the data in CSV, opened it in another program and nothing was missing.

Someone wrote:

> “Let’s sign. It’s 50 less per month, and we can get the data out whenever we like: we’ve tested it. Nothing ties us”.

Decide and answer them. Your answer has to include how much is paid in each case, from how many months of use the contract is worth it, which part of the sentence is true and one condition you’d ask the supplier for before signing.

Before opening the solution, write down which fact would make you change your decision.
