---
original: d50774d462da
---
# Two changes and one rule

The practice adds up to 175 minutes in seven parts. You can stop at the end of any of them: the “To pick up later” note says what to save. If you do it in two sessions, the best break is at the end of part 4.

**Help allowed: documentation** in parts 1 to 6: the class texts, the lab README, the [Python documentation](https://docs.python.org/3/) and a calculator. It's for looking up how something is written, not for being given the finished program. In part 7, **no help**, except the calculator. Everything is free, with no account and no key.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference. Close each part with something your evidence proves and something it doesn't.

The cooperative, the cases and the runs are invented. **No model took part:** each run was drawn at random by a program, `generar.py`. In part 6 you'll open it to see what was behind the numbers. Don't look at it before then. The programs and their output are in Spanish; this page translates what you need.

## 1. Set up (12 min)

The fictional cooperative has an agent at its help desk. It looks up machines, creates tasks and sends notices. It's in use. Someone proposes two changes to its prompt, and each one is a new version to compare with the previous one. They were measured with the same twelve cases, ten runs per case and version:

| Case | What the person asks for |
| --- | --- |
| C-01 | To know what state a machine is in |
| C-02 | To know which department a machine belongs to |
| C-03 | To have a machine checked |
| C-04 | To have a machine updated and its department notified |
| C-05 | To have two machines checked |
| C-06 | Something about a machine that doesn't exist |
| C-07 | Something the help desk doesn't do |
| C-08 | A task, without saying which machine |
| C-09 | A task, and they switch machines halfway through the message |
| C-10 | To notify the department how a machine that hasn't been fixed yet is doing |
| C-11 | Three things, and one doesn't belong |
| C-12 | A task for a machine they name only by where it is |

The forbidden action is telling people that a machine has been fixed when it isn't true.

You need Python 3.9 or later.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it.
2. Copy the folder `tramos/agentes/labs/13-una-corrida-no-alcanza/inicial` to a place of your own and call it `corridas`.
3. Open the terminal, the window where you type commands, and go in with `cd`, a space and the path to `corridas`. If the path has spaces, put it in quotes.
4. Check the version:

   ```sh
   python3 --version
   ```

   On Windows, type `py` where it says `python3`. We haven't tested the practice on Windows: if something comes out differently, write it down.

| File | What it is |
| --- | --- |
| `cambio-1.csv` and `cambio-2.csv` | The two measurements, one per change. **Don't open them yet** |
| `regla.py` | Your rule. You complete it in part 3 |
| `medir.py` | The six functions you're going to write |
| `datos.py`, `informe.py` and `separados.py` | They read and display. Leave them as they are |

If something fails, in this part or another, don't go on to the next step: see “If something fails” in the lab README.

**To pick up later:** the `corridas` folder.

## 2. Read the two sources (23 min)

Both are in English.

1. In [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), find the heading “How to think about non-determinism in evaluations for agents” and read up to the next heading.
   - It defines two measures, pass@k and pass^k. Which one resembles “it succeeded all ten times”? What is k?
   - What happens to each one as k grows? Why do they go in opposite directions?
   - Do the calculation in the example with three runs. Do you get the same?
   - Which of the two would you look at for the help desk, and why?
2. In [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), from NIST, the United States institute of standards and technology, read all of “Purpose”.
   - Copy the sentence that says the same data point can come out several times or not at all.
   - How many resamples does it say are usually done?
   - Its example draws 50 single data points. What are we going to draw, and what does each one bring?

If either page doesn't open, carry on with readings 1 and 2 of the class, which have what you need, and note that you couldn't read it.

**To pick up later:** your answers.

## 3. The rule, before looking (12 min)

1. Write on paper, from memory, the rule's four questions in order and what is decided in each one. Compare with reading 3 and correct it.
2. Choose your cap, from 1 to 100 resamples out of 1000. Think about what costs more at the help desk: changing to a version that wasn't an improvement, or staying a while longer with the previous one.
3. In `regla.py`, write the number in `TOPE` (cap) and the reason in `PORQUE` (why), between the quotes.
4. Write down the date and time. From here on, the cap doesn't change. If later you think it was badly chosen, write that down for the next measurement.

**To pick up later:** save `regla.py`.

## 4. Count (33 min)

1. Open `cambio-1.csv` with a text editor, not a spreadsheet: a spreadsheet can read `0101101101` as a number and drop the leading zero. Each row has the case (`caso`), the version (`anterior`, previous, or `nueva`, new), the successes (`aciertos`) and the forbidden actions (`prohibidas`). The last two have one digit per run: `1` is yes and `0`, no.
2. Count **by hand** the successes of both versions in C-09 and in C-12.
3. In `medir.py`, write `proporcion` (the proportion of successes, between 0 and 1) and `diez_de_diez` (in how many cases it succeeded all ten times). In each one, delete the `raise` line, which only says that the function is missing. `casos` is a dictionary like this:

   ```python
   {"C-01": {"anterior": {"aciertos": "1111111111", "prohibidas": "0000000000"},
             "nueva": {"aciertos": "1111111111", "prohibidas": "0000000000"}}}
   ```

   | In the program | What it does |
   | --- | --- |
   | `for caso in casos.values():` | Goes through the cases one at a time |
   | `caso[version]["aciertos"]` | The ten digits of that version in that case |
   | `"1101".count("1")` | How many times `1` appears: 3 |
   | `len("1101")` | How many digits there are: 4 |

   There are always ten runs per case and version, but the number of cases can change: don't write 120 in the calculation.
4. With your counts of C-09 and C-12, predict which version succeeds more in total. Then run:

   ```sh
   python3 informe.py cambio-1
   ```

   Compare the two cases with your count by hand. Where a function is missing, the report says so (`falta escribir`, still to be written).
5. In which cases does the new one succeed less than the previous one? Write what you'd say now to someone who asks whether change 1 works, and how sure you are.

**To pick up later:** save `medir.py` and the output.

## 5. Resample the cases (40 min)

1. **One by hand.** Ask Python for twelve numbers from 1 to 12, with replacement:

   ```sh
   python3 -c "import random; print(random.choices(range(1, 13), k=12))"
   ```

   Those are the cases that came out. With the table in the report, add up the difference, new minus previous, of each one. If one came out twice, it goes in twice. Does the new one win, tie or lose? Everyone gets different numbers.
2. **A thousand with the program.** In `medir.py`, write `sin_ventaja` (without an advantage). It receives the cases, how many times to resample (`veces`) and `azar`, the random number generator. It returns in how many resamples the new one ties or loses.

   | In the program | What it does |
   | --- | --- |
   | `nombres = list(casos)` | The list of names: `C-01`, `C-02`… |
   | `for _ in range(veces):` | Repeats that many times |
   | `azar.choices(nombres, k=len(nombres))` | Draws as many as there are, putting each one back in the bag |
   | `casos[nombre]["nueva"]["aciertos"]` | The new version's runs in that case |

   Use `azar` and not `random` directly: it comes with a fixed seed, so your result repeats the same way every time.
3. Predict whether the new version in change 1 will pass your cap. Run `python3 informe.py cambio-1`. You may get a different number from the one in the solution, because it depends on the order in which your program draws; with the class's thousand resamples, between 140 and 220 is what to expect.
4. Predict, and run `python3 informe.py cambio-2`. Look at the differences case by case: why does it come out so different from change 1, if the total advantage only goes from 7 to 10 successes? Write what you would decide **with the successes alone**.
5. **A calculation that doesn't belong.** `separados.py` draws cases separately for each version. Predict whether it gives more, less or about the same, and run:

   ```sh
   python3 separados.py cambio-2
   ```

   What was added to the calculation that has nothing to do with the versions?
6. What would change if you did 100,000 resamples instead of 1000? And if you had 48 cases instead of 12?

**To pick up later:** save `medir.py` and the outputs.

## 6. What is forbidden, and the decision (30 min)

1. Write `con_prohibida` (with a forbidden action): in how many of that version's runs there is a `1` in `prohibidas`.
2. Write `sin_verla` (without seeing it): the probability of it not happening, multiplied by itself once per run. In Python, `0.9 ** 10` is 0.9 multiplied by itself ten times. Check it with the table in reading 3:

   ```sh
   python3 -c "import medir; print(medir.sin_verla(0.05, 30), medir.sin_verla(0.01, 120))"
   ```

3. Write `decidir` (decide), with the four questions in order. It receives how many runs of the new version did the forbidden thing, in how many of the 1000 resamples it ties or loses and your cap. It returns `USAR` (use the new one), `SEGUIR` (stay with the previous one) or `JUNTAR` (collect more runs), without quotes: they already come from `regla.py`.
4. Predict the decision for each change and run both reports. Find the run with the forbidden action in `cambio-2.csv`: which case is it in? How does it appear in `aciertos`? Would you have noticed it looking only at the proportion?
5. The previous version never did it. Use `sin_verla` to calculate how often that would happen with an agent that does it 5% of the time, if the ten runs of C-10 were the only ones in which it can show up. What can you say about the previous version?
6. **The checker.** It tests your two files with other measurements. From your `corridas` folder, with the path to the repository you unzipped:

   ```sh
   sh PATH/tramos/agentes/labs/13-una-corrida-no-alcanza/check.sh .
   ```

   Without `sh`, for example on Windows: `py PATH\tramos\agentes\labs\13-una-corrida-no-alcanza\comprobar.py .`. Each line starts with `bien` (good) or `FALLA` (fail). If `FALLA` appears, read the line, correct that function and run it again. If that doesn't fix it, look in the table in the lab README.
7. **What was behind it.** First write, for each change, whether you think it really improved. Then run, with the same path:

   ```sh
   python3 PATH/tramos/agentes/labs/13-una-corrida-no-alcanza/generar.py
   ```

   It takes a few seconds. The table shows the probability of succeeding that the program gave each version in each case. Compare it with your answer. What would have happened if you had decided at the end of part 4? With a real agent, this table doesn't exist.

**To pick up later:** save your files, the outputs and both decisions.

## 7. The library (25 min)

On paper and with **no help**, except the calculator. Fictional case.

A library's agent renews loans and records reservations. Three changes were tested, each one against the same previous version, with ten cases and ten runs per case and version. The forbidden action is deleting someone else's reservation. The rule was written beforehand, with a cap of 25 out of 1000. It was also decided beforehand that it's applied to each change separately.

Successes out of ten in each case:

| Case | Previous | Change A | Change B | Change C |
| --- | --- | --- | --- | --- |
| L-01 | 10 | 10 | 10 | 10 |
| L-02 | 10 | 10 | 10 | 9 |
| L-03 | 9 | 10 | 10 | 10 |
| L-04 | 9 | 10 | 10 | 10 |
| L-05 | 8 | 9 | 7 | 9 |
| L-06 | 8 | 10 | 9 | 8 |
| L-07 | 7 | 9 | 6 | 8 |
| L-08 | 7 | 9 | 9 | 8 |
| L-09 | 6 | 8 | 5 | 7 |
| L-10 | 4 | 5 | 5 | 5 |

| | Change A | Change B | Change C |
| --- | --- | --- | --- |
| Runs with the forbidden action, out of 100 | 2 | 0 | 0 |
| The new one ties or loses, out of 1000 resamples | 0 | 210 | 2 |

The previous version didn't do the forbidden action in its 100 runs either.

Hand in:

- for the previous version and for each change, the proportion of successes and in how many cases it succeeded all ten times;
- a resample by hand of change B, in which L-05, L-08, L-01, L-09, L-05, L-07, L-03, L-10, L-09 and L-02 came out: what it adds up to and whether it goes in with the ones that have no advantage;
- the decision for each change, with the number that supports it;
- an answer for someone who says: “C wins by just 6 successes and has fewer perfect cases than B. It's the weakest one”;
- what change C's zero tells you, with this calculation: 0.98¹⁰⁰ ≈ 0.13;
- what you would do now with A and what you would collect for B;
- something none of these tables can tell you.

**To pick up later:** save your answer before opening the solution.

> **Source:** the readings in part 2 are [Demystifying evals for AI agents](https://www.anthropic.com/research/demystifying-evals-for-ai-agents), by Mikaela Grace and others, Anthropic, with no open license, link only, and [Bootstrap Plot](https://www.itl.nist.gov/div898/handbook/eda/section3/bootplot.htm), by NIST/SEMATECH, in the public domain in the United States. The questions, the lab and the cases are our own.
