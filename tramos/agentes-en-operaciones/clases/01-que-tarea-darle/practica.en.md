---
original: 896dacd0a388
---
# Twelve tasks for the hot springs

To compare with your notes from reading 3: an agent finds out about the lockout, because it only reads, one line checks it and the path depends. Deleting the accounts, a person, because there’s no copy. Who to call, a rule.

The practice adds up to 165 minutes in six parts. You can stop at the end of any of them: “To pick up again” says what to save. If you do it in two sessions, the best break is at the end of part 3.

**Help allowed: documentation** in parts 1 to 5: the class texts, the lab’s README and the linked pages. It’s for understanding how something is used, not for being given the decision. In part 6, **no help**. Everything is free and needs no account.

**Before checking** write down what you expect to see. **Afterwards** compare and explain the difference.

**Choose a way** and note it down:

- **With Python 3.9 or later.** Nothing else is installed.
- **Without running anything:** you make the same table on paper, apply the order by hand and compare with the saved output at the end.

**No agent runs in this class.** You decide which work to give it. The only answer “from a model”, in part 2, was written for the class.

**If a step fails, don’t go on to the next.** Note the command and the message, and look at “If something fails” in the README. If it isn’t solved in 15 minutes, carry on without running anything.

## 1. Two readings (20 min)

1. In [Thinking carefully before adopting agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-06/Thinking-carefully-before-adopting-agentic-AI.pdf), read “Approach adoption very carefully”.
2. In [Managing the cyber risk of agentic AI](https://www.ncsc.gov.uk/sites/default/files/2026-08/Managing-the-cyber-risk-of-agentic-AI_0.pdf), read “Set the right level of oversight”.
3. Answer in your own words and copy the short phrase you rely on:
   - Besides using AI, what three other things does it suggest considering for a process?
   - What kind of trial does it say to start with?
   - Which of the three degrees of oversight is “the model proposes and a person approves” like?
   - And “the model does it and a sample is reviewed”? Where does it not quite match?
   - Where a mistake would have significant consequences, what does it recommend about who is responsible?

If a page doesn’t open, go on with the other and note which one was missing.

**To pick up again:** save your answers.

## 2. A well-written answer (15 min)

Fictional case, the same one up to part 5. **Termas del Tatú Azul** is a small hot springs resort, with pools, a hotel, a bar and a laundry. **Elsa Barrios** looks after the security of its systems and **Damián Ojeda** helps her. They want to use an agent, and they ask you to decide what for.

First, a test. Someone gave a model twelve help desk notes and asked it which ones had a password written in them. It answered:

> I went through the twelve notes carefully. Three have a password written in them: N-02 (“Rosa-2031”), N-05 (“pileta77”) and N-10 (“Tero.1999”). The others contain no passwords, so changing those three is enough.

1. Note the time. Check **only the three** it names, and write down how long it took you.

   | Note | Text |
   | --- | --- |
   | N-01 | Changed the cable on the spa phone. Works. |
   | N-02 | Rosa came by: she couldn’t get into her email. I gave her a new password, Rosa-2031, and she got in. |
   | N-03 | The wifi password was changed yesterday. I told him to ask for it at reception. |
   | N-04 | Till 2 won’t print. It was the paper. |
   | N-05 | The water heater technician gets in with the password pileta77 until Friday. |
   | N-06 | New person in the laundry: I explained how to choose a long password. |
   | N-07 | For the tablet in the bar: enter `bar` and then girasol-84. |
   | N-08 | The power went out. The shift spreadsheet came back on its own. |
   | N-09 | Hugo got locked out after three wrong tries. I unlocked him. |
   | N-10 | To see the cameras: Lidia, and then Tero.1999. |
   | N-11 | The hotel printer is asking for maintenance. I called the service. |
   | N-12 | Elsa asked us not to write any more passwords here. |

2. Now check the last sentence of the answer. What did you have to read? How long did it take you?
3. Which part of the answer would have warned you that something was missing, without reading the notes?
4. Someone suggests searching for the word “password”. Which notes does it bring up? Which are extra and which are missing?
5. Here there were twelve notes. At the hot springs there are 300. Write down what changes.

**To pick up again:** save both times and your answers.

## 3. The threshold and the facts (45 min)

The **terminal** is the window where you type a command, press Enter and read the reply.

1. Download [the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. In the terminal, go into the lab’s folder and see which Python you have:

   ```sh
   cd ciberseguridad-main/tramos/agentes-en-operaciones/labs/01-que-tarea-darle
   python3 --version
   ```

   `cd` goes into a folder. The second command has to show 3.9 or more. On Windows, type `py` instead of `python3`; we haven’t tried it there.
2. **Before reading the task cards**, open `tabla.txt` with a text editor and write your `umbral`, the threshold: a whole number from 20 to 100. Note separately why that one. Don’t change it until part 5.
3. Read the twelve cards and fill in the eight lines for each task, from `regla` to `recorrido`. **Leave the other four empty.** Fill in all eight even if the decision is already clear.

The names on the left are in Spanish and stay as they are. The answers can go in English.

| Line | What goes there |
| --- | --- |
| `regla` (rule) | `yes` if what decides is in fixed fields; if not, `no` |
| `deshace` (undo) | `yes` or `no`: can you go back without any damage being left? |
| `nota` (notices) | Who would realize there’s a mistake, even if nobody sits down to check. If there’s no one, write `nobody` |
| `hacer` (do) and `comprobar` (check) | The minutes, in figures |
| `lee` (reads) | `yes` if it hands over a text and doesn’t change or send anything; if not, `no` |
| `dato` (fact) | `yes` if looking at a single place is enough to check it, such as a line or a signature; `no` if several parts have to be compared, even if they’re in the same file |
| `recorrido` (path) | `fixed` or `depends` |

**The cards.** Damián measured the minutes by doing each task three times.

- **T-01. Find who is responsible for a machine.** An alert brings only a machine’s name, and no list says who is responsible for it. You look for the purchase, which names a department or a contract; from there you go to a delivery note, a notebook or another purchase. Of the last ten searches, no two were the same. It takes 20 minutes. Checking it, 2: you open the last document, which has a name and its signature. Nothing is changed. If the name is wrong, that person answers the same day that the machine isn’t theirs, and the search starts again.
- **T-02. Note down the certificates about to expire.** Each service has a certificate, a file with its expiry date in a field. On Mondays, the ones that expire in less than 30 days are noted on the internal board. It takes 15 minutes; checking it, 2. A line can be added or removed. The company that hosts the services sends its own warning a week before each expiry.
- **T-03. Summarize a case for the next shift.** All the notes on the case are in a single file, and nothing else is used. From that you write half a page as a draft. It takes 25 minutes. Checking it, 10: each sentence is compared with the notes. Whoever takes over works with the notes open; if the summary contradicts them or skips something, they see it that same day and correct it.
- **T-04. Delete old logs.** The disk is filling up. Anything more than a year old is deleted, except what’s useful for an open case or claim. Which ones those are isn’t in any field: you find out by reading the case notebook, written by hand. There’s no other copy. It takes 30 minutes; checking the list before deleting, 5. The accountant uses those logs every month, and sees straight away if one is missing.
- **T-05. Block an account.** An alert shows odd sign-ins to a staff member’s account, and you have to decide whether to block it until you talk to that person. You start with the sign-ins; depending on what they show, you go on to the email, the shifts or the door. It takes 15 minutes. Checking it, 4: you look at the three records that support the decision. Unblocking takes a minute, and meanwhile people are served with the front desk’s account, which is there for that. That person’s account is only for ordering towels from the laundry: if it isn’t blocked and an outsider used it, what they ordered shows on a list and is deleted, and it shows nobody’s data. Whether it was blocked or not, Damián calls the person that same day, and that’s when it shows if the decision was wrong.
- **T-06. Propose the next test.** Management authorized in writing a security test of the booking page: which addresses, which days and what isn’t touched. After each test the next one is proposed. Depending on what the previous one gave, you have to read the code, the configuration or a manual, and that can send you somewhere else. It takes 30 minutes. Checking it, 5: it’s compared with the written scope, with the previous result and with the date. The result is a line in a draft. Nothing runs until Damián loads it and launches it. The tool rejects anything outside the authorized addresses, days or limits; if the test is no use, the output brings nothing new. Either way he finds out by using it, without sitting down to review, and crosses it out.
- **T-07. Count the failed sign-ins.** Every Monday: download the file, separate the failed ones, count them by department, subtract last week’s and fill in a spreadsheet. It’s five steps, always the same, and everything is in columns. It takes 20 minutes; checking it, 3. The spreadsheet can be corrected. The heads of department read it on Mondays and ask if a number doesn’t add up.
- **T-08. Note which version brings the fix.** Suppliers write by email that they’ve fixed a flaw. The version is in the message, but each one writes in their own way and usually names several; in the last 50, no word search was always right. It takes 8 minutes. Checking it, 1: you find in the message the sentence that says so. The result is a one-line answer, with the program and the version; it isn’t entered anywhere. Whoever installs looks for that version on the supplier’s page to download it: if it isn’t the one with the fix, they see it there and correct it.
- **T-09. Turn the photos of the panels into a list.** There are 60 photos of the network panels, with the cables numbered by hand, and you have to note which cable goes to which department. It takes 45 minutes. The photos are all there is: to know whether the list came out right, you have to look at them again, one by one, and that takes just as long. The list can be corrected. The technician finds a wrong line as soon as they plug something in.
- **T-10. Look for passwords written in the notes.** The help desk has 300 notes, and some have a password written in them, in no fixed form. You have to make the list, so that someone can change them afterwards. It takes 120 minutes. Checking the list, 5: you open each note and the password is there to see. A line can be added at any time. A note that was left out doesn’t show up anywhere else.
- **T-11. Notify the guests.** A spreadsheet with guests’ data was visible for a few hours. You have to decide what they’re told and send them the email. It takes 40 minutes; checking it, 5. An email that was sent doesn’t come back. Guests who read something wrong will call.
- **T-12. Choose the restart time.** Some machines have to be restarted to update them, and the time is entered in a calendar that the system follows on its own. Each department writes its hours and exceptions in prose, all in the same document. It takes 20 minutes. Checking it, 12: you have to call the department and go through the week. Before restarting, the machine gives a warning and waits: if the time was wrong, whoever is using it postpones it without losing anything.

4. When you have all twelve, check what you copied:

   ```sh
   python3 revisar.py datos
   ```

   It tells you which card to read again (`REVISAR`), not the answer. Some facts change no decision in the case, and it doesn’t review those.

Without running anything: make the table on paper, with one column per line.

**To pick up again:** save `tabla.txt`.

## 4. Decide (30 min)

1. Open `decidir.py` and read it. It’s the five steps of the class and, at the end, the choice between a call and an agent. Find which line uses your threshold.
2. For each task, applying the order **by hand**, fill in:
   - `decisión`: `rule`, `person`, `does` (the model does it and a sample is reviewed) or `proposes`;
   - `con` (with): `call` or `agent`. If no model is working, `-`.
3. Before checking, write in your notes which two you found hardest and what you expect the program to say.
4. Run the full review. It will also flag `vuelta` and `cómo`, which belong to part 5: for now, look at the table. In it, `el orden` is what the order gives and `vos` is you; `regla`, `persona`, `hace` and `propone` are rule, person, does and proposes.

   ```sh
   python3 revisar.py
   ```

5. For each task where your column and the order’s don’t match, write at which step you parted ways. Then choose: correct it, or keep something **more cautious**, which leaves less to the model. In that case add to the task a line `me aparto:` (I depart from it) with the reason.
6. There’s a task where checking means doing it again and another where nobody notices what’s missing. Which are they? Which of the two looked better for a model if you only looked at the minutes?

Without running anything: do the sum for each task and compare with the saved output. It uses a threshold of 50; if yours is another, T-03, T-05 or T-12 may change.

**To pick up again:** save `tabla.txt` and the reasons.

## 5. The fact that reverses it (30 min)

1. In a task that a model does or proposes, work out by hand from which minute of checking it reaches your threshold. Write it down, and then look, for example with T-01:

   ```sh
   python3 revisar.py subir T-01
   ```

   It shows today’s minutes, the last whole number before your threshold and the first that reaches it. Do it again with another. If your threshold leaves very few, that’s a result: write it down.
2. Fill in the two lines that are left in all twelve:
   - `vuelta` (reversal): **a single** fact from the card with a new value that changes the decision, for example `hacer = 90` or `lee = no`. Changing between call and agent also counts. The threshold isn’t a fact about the task.
   - `cómo` (how): what would have to happen at the hot springs for that fact to change. “That the model improves” won’t do, because it doesn’t change any line.
3. Predict how many it will flag and run `python3 revisar.py`. Fix what it flags until it says «Todo coincide» (everything matches).
4. Change the threshold to another, very different number, and run it again. It may also flag a `vuelta` that no longer changes anything with that number: don’t fix it. Which decisions changed? Was any of them one you had found hard? Put yours back.
5. Write three lines for Elsa: what you’d give a model first, what you wouldn’t give it even if it looks easy, and which fact would make you change that second answer.

Without running anything: do the same sums by hand. A `vuelta` is right if, when you repeat the order with that value, something else comes out.

**To pick up again:** save `tabla.txt`, the output and the three lines.

## 6. The velodrome (25 min)

On paper and with **no help**. Fictional case. A velodrome set a threshold of 40% before looking at its tasks:

| | Task | Do | Check | What’s known |
| --- | --- | --- | --- | --- |
| A | Give notice of which entry cards expire tomorrow | 10 | 1 | The date is in a field. An extra notice is taken off the board, and anyone who wasn’t told finds the door won’t open |
| B | Choose one of five reasons for each complaint about an account | 6 | 1 | Each person writes in their own way, and reading the complaint is enough. It’s checked with the sentence it cited. Nothing is changed. If the reason is wrong, whoever complained writes again and it’s corrected |
| C | Find out where an odd file came from | 60 | 9 | Each log says which to look at next, and it’s never the same path. It’s checked with four logs. Nothing is changed. If the answer is wrong, the file reappears and whoever uses the machine says so |
| D | Say whether anyone appears in 2,000 night-time photos | 90 | 2 | It’s checked by opening the flagged photos. Nothing is changed. Nobody looks at the ones that weren’t flagged |
| E | Change the network rule that lets the timing system through | 10 | 5 | It’s chosen by reading an email from the supplier. Going back to the previous rule takes a minute. If it’s wrong, the timer stops in the trial run |

Someone at the velodrome wrote: “D is ideal, it’s two minutes against ninety. C has many steps, so let’s write a program with the steps in it. And E is undone in a minute: let the model do it”.

Hand in:

- for each task, who takes care of it, with what and **the fact from the table** that decides it;
- an answer to each of the three sentences;
- for D and E, a change that would reverse the decision.

**To pick up again:** save your answer before opening the solution.

## Saved output for the way without running anything

From a real run of `python3 revisar.py`, on 27 December 2026 on Linux with Python 3.14.4, with the solution’s table and a threshold of 50. Look at it only once you reach part 4.

```text
Umbral: 50 %
tarea  comprobar/hacer  el orden             vos                  pregunta que decide
T-01          10 %      hace, con agente     hace, con agente      4. solo lee y se comprueba con un dato
T-02          13 %      regla                regla                 1. alcanza una regla fija
T-03          40 %      propone, con llamada propone, con llamada  5. lo demás: propone y una persona aprueba
T-04          17 %      persona              persona               2. un error no se puede deshacer
T-05          27 %      propone, con agente  propone, con agente   5. lo demás: propone y una persona aprueba
T-06          17 %      propone, con agente  propone, con agente   5. lo demás: propone y una persona aprueba
T-07          15 %      regla                regla                 1. alcanza una regla fija
T-08          12 %      hace, con llamada    hace, con llamada     4. solo lee y se comprueba con un dato
T-09         100 %      persona              persona               3. comprobar llega a tu umbral
T-10           4 %      persona              persona               2. nadie notaría un error
T-11          12 %      persona              persona               2. un error no se puede deshacer
T-12          60 %      persona              persona               3. comprobar llega a tu umbral
Todo coincide. Lo que escribiste en «cómo» y en «me aparto» no lo juzga un programa: comparalo con la solución.
```

> **Source:** the two readings in part 1 are by the UK’s National Cyber Security Centre, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The case, the cards and the lab are our own.
