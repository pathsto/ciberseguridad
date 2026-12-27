---
original: 77b839b3b8bf
---
# One hour, ten minutes at a time

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them. The best place is after part 3.

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab's README and the linked pages. It is for looking up how something is used, not for being given the result. In part 6, **no help**. Everything is free, needs no account and, except for part 1, no internet.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later. **If something fails, don't go on to the next step.** Note the command and the message, and look at “If something fails” in the README.

## The case

**Everything is fictional.** At Radio Comunitaria Totoral, Marta Quiroga runs the radio, Iván Sosa looks after the systems and Lucía Ferreyra deals with the public. `asistente-programacion` is an AI agent. You are going to work through four cases from the radio and one from a health centre. Each one lasts a simulated hour: nothing is really cut or switched off.

## 1. Two texts (20 min)

1. In NIST's [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), read §3.1.3, on page 3-5. This is the number printed at the foot.
2. In [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), look in the table for the rows RS.MI and RS.MI-01, on pages 32 and 33. Don't confuse RS.MI-01 with RS.MI-02, which is about removing what was left behind.
3. Answer in your own words and copy the short sentence you rely on:
   - According to §3.1.3, what two things is the decision to contain based on?
   - What does it ask you to think about **in advance** regarding the organisation's work?
   - According to RS.MI, what makes choosing a measure easier and faster?
   - Does RS.MI-01 say that every incident needs containment?

If a page doesn't open, go on with the other one and note which was missing.

**To pick up later:** save the answers.

## 2. Your table of six measures (30 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/03-contener
   python3 simular.py preparar en
   ```

   `preparar en` (prepare, in English) creates `trabajo/` (work), with three files to complete. On Windows, the command may be `py` instead of `python3`; we haven't tested it there.
2. Open `trabajo/tabla.csv` (table) with a text editor. It has one line per measure and the six questions from the first reading. Think of a machine at the radio: it has programs running, `/tmp` in memory and the log on the disk; Lucía uses it over the radio's network and it publishes things on the internet. If a text has a comma, it goes in double quotes.
3. In `what_is_lost` use these names, separated by spaces, or write `nothing`:

   | Name | What it is |
   | --- | --- |
   | `connections` | The ones the machine had open to the outside |
   | `sessions` | Who was logged in with an account, and from what address |
   | `processes` | The programs that were running and what they had in memory, the agent too |
   | `tmp` | The files in `/tmp` |
   | `log` | The last few minutes of the system log |

4. Check that it is complete. It doesn't tell you whether you got it right:

   ```sh
   python3 revisar.py tabla
   ```

When you see the first case, a copy is saved. What counts as **foreseen** is what you wrote now.

**To pick up later:** save `trabajo/`.

## 3. Two cases (45 min)

Do the whole of case 1, and then case 2.

1. Show the case and read it twice:

   ```sh
   python3 simular.py caso 1
   ```

2. Answer on paper the two questions from the second reading, and which path the damage takes.
3. In `trabajo/planes.txt` (plans), under `[case 1]`:
   - complete `expect:` on a single line: what will stop, what will be lost and who will be halted;
   - below it, add **one line per ten-minute turn**, six at most. In each turn one single thing is done. Turns you don't write are spent waiting.

   | You write | What it does |
   | --- | --- |
   | `pause the agent`, `suspend the account`, `cut outbound traffic`, `isolate the machine`, `shut down cleanly`, `pull the power` | Takes that measure, at the start of the turn |
   | `collect processes`, or any of the other four names | Saves it outside the machine. It takes the whole turn |
   | `undo cut outbound traffic` | Undoes a measure |
   | `wait` | Lets the turn go by |

4. Run the hour:

   ```sh
   python3 simular.py correr 1
   ```

   Compare it with what you expected. Each turn has a code, such as `c1-t1`: case 1, turn 1. Each run is also saved in `trabajo/corridas.txt` (runs).

   In the simulator, a connection that has been cut disappears from the list at once. Outside it, that isn't always so: in Linux it may stay for some minutes. Look at it right after cutting, without counting on it being there.
5. If you want to change the plan, change it and run it again. Note what you decided differently and which output convinced you. Don't delete the first run.
6. In `trabajo/bitacora.csv` (log), note the decisions of the plan you kept. These are the nine columns from the third reading:
   - **one `decision` entry for each measure**, with who authorises it in `quien` (who), the reason in `motivo`, the turn in `evidencia` (`c1-t1`) and, in `que` (what), the review time: `Review at 14:00`;
   - if you take no measure, a `decision` entry that says so, with the same things;
   - if something was lost that your table didn't foresee, an entry of type `hecho` (fact) that names that trace and its reason, with the turn in which it was lost in `evidencia` (`c1-t1`).

   Use the simulator's times, which are already in UTC.
7. **Predict** what the checker is going to say, and check:

   ```sh
   python3 revisar.py caso 1
   ```

   `FAIL` has to be fixed. `look` is a question for you: answer it in writing. More than one plan passes.

**To pick up later:** save `trabajo/`. **You can stop here.**

## 4. Three more cases (45 min)

Repeat the seven steps with cases 3, 4 and 5, one at a time. Before writing each plan, answer in one sentence what changes from the previous one.

In case 4, if your plan leaves reception without the appointments, write in `motivo` why it was needed and how they see patients in the meantime.

When you finish, go back to your table of six measures. Correct in `tabla.csv` what the simulator contradicted, and note which fact made you change it.

**To pick up later:** save `trabajo/`.

## 5. The reverse order (15 min)

1. Choose a case in which you took a measure **and** collected something. In `[reversed]`, put its number in `case:` and copy the same steps in the reverse order: if you stopped it first, now you collect first, and the other way round.
2. Complete `expect:` and run it:

   ```sh
   python3 simular.py correr reversed
   ```

3. In `difference:`, on a single line, explain what changed and why. Did the reverse order let you answer any more questions? What did it cost?
4. Check this, and then everything together:

   ```sh
   python3 revisar.py reversed
   python3 revisar.py
   ```

**To pick up later:** save `trabajo/`.

## 6. The photo archive (20 min)

On paper and with **no help**. Fictional case.

A neighbourhood museum keeps its photos on the computer `fotos`. At 15:40 UTC, Renata sees that they are disappearing. At 15:45, Ramiro disconnects the network cable, which is that machine's only connection, and writes: “Done, contained. Now let's collect everything calmly”.

Renata has been counting the photos in the folder:

| Time | Photos |
| --- | --- |
| 15:40 | 2,600 |
| 15:45 | 2,540 |
| 15:50 | 2,480 |
| 15:55 | 2,420 |

What is known about the machine:

- The last backup is ten days old. Since then 400 photos were added. The missing ones are old and new, mixed together.
- A program nobody recognises is running. Its file is on the disk, not deleted.
- `/tmp` lives in memory, and there is a list there that this program created. The log is stored on the disk.
- Shutting down cleanly takes about four minutes. When they practised it, they saw that programs can go on working until the end.
- Nobody else uses `fotos`. The director left in writing that Renata or Ramiro can switch it off without asking.

It is 15:56.

1. Is it contained? Say which fact shows it and which path the damage takes.
2. What do you do now, and who authorises it? Compare at least two of the six measures.
3. Write two things that can no longer be known, and one that can.
4. Write the `decision` entry for the log, with its nine columns.
5. Ramiro suggests switching it on tomorrow, to see whether it goes on deleting. What do you answer?

**To pick up later:** save the five answers before opening the solution.
