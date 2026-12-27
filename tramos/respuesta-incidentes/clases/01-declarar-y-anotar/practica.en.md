---
original: 7a2575076124
---
# Four cases and thirty messages

The practice adds up to 210 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. **If you do it in two sessions, stop at the end of part 3.**

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab's README and the linked pages. It is there to look up how something is used, not to be given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later. Nothing else is installed. The programs read text files: they don't use the network or look at your computer. If you can't run them, open the texts with an editor in the lab's `textos/` folder, the ones ending in `.en.txt`, without jumping ahead, and check yourself against the solution.

**If something fails, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## The radio

**Fictional case.** Radio Comunitaria Totoral is a community radio station run by three people and an AI agent, which is a program that uses a model to decide and take steps on its own.

| Who | What they do |
| --- | --- |
| Marta Quiroga (`marta`) | Runs the radio and hosts a programme |
| Iván Sosa (`ivan`) | Looks after the systems and the accounts |
| Lucía Ferreyra (`lucia`) | Deals with the public |
| `asistente-programacion` | The agent that puts the schedule together and sorts the broadcast files |

The radio keeps a list of listeners, with names and phone numbers. It has a notebook where jobs are written down before they are done. Your part is to write the declarations and keep the log.

## 1. Three readings (25 min)

1. **NIST.** In [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), read the rows **RS.MA-01**, **RS.MA-02** and **RS.MA-03**, on pages 27 and 28, and **RS.AN-06**, on page 29. These are the numbers printed at the foot of the page. R is a recommendation, C something to consider and N a note.
2. **UK NCSC.** In [Plan: Your cyber incident response processes](https://www.ncsc.gov.uk/collection/incident-management/cyber-incident-response-processes), open “Triage” and read “Severity matrix”. Then open “Escalation” and read “Authorities”.
3. **PagerDuty.** In [Different Roles](https://github.com/PagerDuty/incident-response-docs/blob/master/docs/before/different_roles.md), read “Flexible Structure”, “Incident Commander” and “Scribe”.
4. Answer in your own words and copy the short phrase you rely on:
   - According to RS.MA-02, what is checked first and what is estimated afterwards?
   - In the NCSC matrix, how do *High* and *Critical* differ when there is personal data?
   - What has to be planned in case the person who authorises a cut isn't there?
   - According to PagerDuty, who does the repairs? What does the *Scribe* note down?
   - According to RS.AN-06, why can't just anyone read the log?

If a page doesn't open, go on with the others and note which one was missing.

**To pick up again:** save the answers.

## 2. Your table, without seeing the cases (25 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal, the window where you type commands, and go into its folder with `cd`:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/01-declarar-y-anotar
   python3 --version
   python3 radio.py preparar en
   ```

   `python3 --version` has to show 3.9 or a higher number. `preparar en` (prepare, in English) creates `trabajo/` (work), with the files to complete. On Windows, the command may be `py` instead of `python3`; we haven't tested it there.
2. Read the radio's table of people again. Think about what would stop it, what data it has and which accounts matter.
3. Open `trabajo/tabla.txt` with a text editor and complete the three levels: `alto` (high), `medio` (medium) and `bajo` (low). Each one has:
   - one row or more, with something **you can go and look at**. To add rows, write `alto-2`, `medio-2`;
   - `se suma`: who is brought in;
   - `corte`: who can authorise a cut, and who if that person doesn't answer or the case involves them;
   - `revisar`: the most minutes between two checks, in figures.
4. Read each row and ask yourself whether two people with the same information would give the same answer. Change “serious”, “important” or “odd” for something that can be seen.
5. Check the form and look at the radio's table:

   ```sh
   python3 revisar.py tabla
   python3 radio.py tabla
   ```

   A line that starts with `FAIL` has to be fixed. One that starts with `look` is a question for you, and it can stay.
6. Compare and write down something that table looks at and yours doesn't, and the other way round. You can take a row if it convinces you. In part 3 you use **yours**.

**To pick up again:** save `trabajo/`.

## 3. Four cases at three moments (60 min)

The times in the cases are already in UTC.

1. Show the first moment of the four cases:

   ```sh
   python3 radio.py momento 1
   ```

   The first time, it saves a copy of your table, so that later you can see what you thought before.
2. In `trabajo/declaraciones.txt` there is one block for each case and moment. The field names are in Spanish and the file explains them at the top. In each one:
   - ask yourself first whether something explains it, **written down before it happened**;
   - `estado` (status): `abierto` (open), `cerrado` (closed) or `no es incidente` (not an incident). If it isn't an incident, `se sabe` and `estado` are enough;
   - `se sabe` (what is known): only what the case says;
   - `desde` (since when): a time, such as `11:32`, or `not known`;
   - `nivel` and `fila` (level and row): the ones in your table;
   - `dirige` (who leads): one name only;
   - `proximo control` (next check): a time, within the minutes in your table;
   - `para cerrar` (to close): something that can be checked.
3. **Predict** which one will go up, which one will go down and in which one the person leading will have to change. Then go on with the other two moments, one at a time:

   ```sh
   python3 radio.py momento 2
   python3 radio.py momento 3
   ```

   Don't change the earlier declarations: they hold for what was known at that time.
4. Check:

   ```sh
   python3 revisar.py declaraciones
   python3 revisar.py filas
   ```

   The second one puts together the moments that cite the same row. Read them in one go: **is the same thing affected?** If two similar things ended up at different levels, find what separates them or correct one.
5. If you were missing a row, add it, write down the date and the reason, and take the four cases through the new table again. You don't change it for a single case.

**To pick up again:** save `trabajo/` and your prediction. **You can stop here.** What follows is another case.

## 4. From the chat to the log (60 min)

It is Thursday 10 June 2027. The chat shows the radio's time, which is **UTC−3**: to convert to UTC you add three hours. The radio uses **its** table, the one from `python3 radio.py tabla`.

1. Before you start, decide where you would keep this log and why. The suspicious account is going to be `oyentes` (listeners), the email account used on the front desk computer. The options are: a file on that computer, an email to the account `oyentes`, a paper notebook, or Iván's computer with a copy to Marta. More than one works.
2. Show the first ten messages:

   ```sh
   python3 radio.py chat 1
   ```

3. Turn them into entries in `trabajo/bitacora.csv` (log) **before asking for the next ones**. It is a text file with one entry per line and the columns separated by commas. If a text has a comma, it goes in double quotes. For example, for another case:

   ```text
   1,2027-06-09T20:10:00Z,2027-06-09T20:12:00Z,lucia,decision,"Close the back door, and lock it",It was left open last night,m02,
   ```

   - `hora_anotado` is the time of the message that told you. If you cite several, that of the last one.
   - `evidencia` is the messages: `m04`, or `m06 m07` separated by a space.
   - One thing per entry. What has nothing to do with the case stays out: not every message has its entry.
   - For the level, a `decision` that states it with its row, using these words: `Nivel bajo, por bajo-1`.
   - For who leads, a `decision` with this word and the name together: `Dirige lucia`. It can go in the same entry as the level.
   - Write the times inside `que` in UTC too.
4. Go on with the other two, one at a time:

   ```sh
   python3 radio.py chat 2
   python3 radio.py chat 3
   ```

   There are four traps: an announced action nobody carried out, a fact told half an hour later, a decision without a reason and two messages that contradict each other. If one of your entries turned out wrong, **don't touch it**: add another at the end, with its number in `corrige`. The new one replaces the whole of the other: repeat in it whatever was still right, such as the level and who leads. Do the same with a question that a message answers.
5. **Predict** which of the four you got right. Then check:

   ```sh
   python3 revisar.py bitacora
   ```

   It checks that at every moment exactly one person leads, that each level cites its row, that the messages exist and that every correction points to an earlier entry. It doesn't read whether your sentences tell what happened correctly.

   Here you can fix a mistake of form, such as a time not converted to UTC: you're still learning to write it. In a real incident, that too is corrected with another entry.

**To pick up again:** save `trabajo/bitacora.csv`.

## 5. With the chat closed (20 min)

1. Close the chat, clear what is left in the terminal and run:

   ```sh
   python3 radio.py cerrar
   ```

   `cerrar` means close.

2. Answer the eight questions in `trabajo/respuestas.txt` (answers), **with the log alone**. In `entradas` (entries) go the numbers each answer comes from. If the log says something isn't known or isn't stated, that is the answer. If it says nothing, write `falta` (missing), even if you remember.
3. **Predict** how many you'll be able to answer and check:

   ```sh
   python3 revisar.py respuestas
   ```

4. Whatever you couldn't answer was missing from the log: that is the result of this part. Go back to the chat, add the entry **at the end**, with the time you add it, and answer again. Use any time on 10 June later than the last entry.

**To pick up again:** save the numbers of the ones that were missing.

## 6. The trips to the hospital (20 min)

On paper and **with no help**. Fictional case.

In a car service cooperative, trips are dispatched from a computer. Olga, who chairs the cooperative; Raúl, who looks after the systems; and Nina, who works the switchboard, work there. Their table:

| Row | What is affected | Checked |
| --- | --- | --- |
| high-1 | Trips can't be dispatched, and it isn't known when that will end | Every 20 minutes |
| medium-1 | The wrong amount is charged, or someone changed a price nobody asked to change | Every hour |
| low-1 | Something is wrong, without stopping trips or touching money | Every 4 hours |

Olga authorises cuts. If she can't, whoever leads.

**At 14:00 UTC** this case arrives: at 13:40 Nina saw that trips to the hospital are going out at half price. The log says the price was changed by the account `olga`. Olga is in the office and says it wasn't her. No work is written down. Trips are being dispatched without problems. Raúl is travelling, arrives at 17:00 and answers his phone.

**A.** Write the 14:00 declaration, with its six items.

**B.** The log already has two entries: number 1, a fact from 13:40, says “The hospital price has been wrong since 13:40”; number 2 is your declaration. Turn these six messages into entries, starting at 3. The cooperative is in UTC−3.

```text
r1 11:02 nina: I closed the session of `olga`.
r2 11:04 raul: I'm putting the usual price back.
r3 11:20 nina: A driver brought the receipt from 10:30, our time: they had already charged half.
r4 11:25 nina: The hospital is still at half price.
r5 11:31 raul: My connection dropped and I didn't get to change it. Now yes: I've just changed it.
r6 11:33 nina: It looks right on the screen.
```

**C.** Write two things this log doesn't let you claim.

**To pick up again:** save the three answers before opening the solution.
