---
original: 61d40d72b577
---
# Nine updates (175 min)

The practice adds up to 175 minutes in six parts. You can stop at the end of any of them: everything stays in `trabajo/` (work). **If you do it in two sessions, stop at the end of part 3.**

**Help allowed: documentation** in parts 1 to 5: the texts of the class, the lab's README and the linked pages. It is there to look up how something is used, not to be given the result. In part 6, **no help**. Everything is free and needs no account.

**Before checking**, write down what you expect to see. **Afterwards**, compare and explain the difference.

You need Python 3.9 or later. The programs read text files: **they send nothing to anyone** and don't look at your computer. **If something fails, don't go on to the next step.** Write down the command and the message, and look at “If something fails” in the README.

## The case

**Everything is fictional.** Radio Comunitaria Totoral, a community radio station, lends its studio to groups from the neighbourhood, free of charge. Bookings are made on a website, `reservas` (bookings). It is Thursday 14 October 2027, and at 12:10 UTC an incident was declared. **The log is already written. Your part is to write the updates.**

| Who reads | Who they are |
| --- | --- |
| **team** | Iván, who fixes things; Lucía, who leads the incident; Omar and the people who run the programmes |
| **management** | The radio's board: Marta and two other people. It decides on cuts and spending |
| **users** | The person who registered each group to ask for the studio |

The log is in UTC. **The updates use the radio's time, which is UTC−3:** you subtract three hours. 12:30 UTC is 9:30.

## 1. Two readings (20 min)

1. **UK NCSC.** In [Guidance on effective communications in a cyber incident](https://www.ncsc.gov.uk/guidance/effective-communications-in-a-cyber-incident), read principle 2, “Communicate clearly with different parties”. From principle 1, read only “Set up alternative communications”.
2. **NIST.** In [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), read RS.CO-02, on pages 30 and 31, and RC.CO-04, on page 35. These are the numbers printed at the foot of the page.
3. Answer in your own words and copy the short phrase you rely on:
   - What example does the NCSC give of something that can cause problems later?
   - What changes from one group to another, and what has to stay the same?
   - Which three things does it ask you not to speculate about?
   - According to RS.CO-02, what has to be established about updates?
   - According to RC.CO-04, what is explained when the service is recovered?

If a page doesn't open, go on with the other and note which one was missing.

**To pick up again:** save the answers.

## 2. After 20 minutes (45 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/respuesta-incidentes/labs/11-contar-lo-que-pasa
   python3 radio.py preparar en
   python3 radio.py momento 1
   ```

   `preparar en` (prepare, in English) creates `trabajo/`. `momento 1` (moment 1) shows the log up to 12:30 UTC. Each entry has its number and the time it was written down; if it had happened earlier, it says so. “medio-2” is a row in the radio's table of levels, and you don't need it to write the updates. The type of each entry is `hecho` (fact), `decision`, `accion` (action) or `pregunta` (question).
2. Read `trabajo/canales.txt` (channels): the ways to send an update. **Decide on paper** which ones you rule out at this time, and why.
3. Open `trabajo/avisos-1.txt` (updates 1) with a text editor and complete the three updates. Besides `channel`, each one has five lines:
   - `what`: what has been checked;
   - `affects`: who it affects;
   - `do`: what the reader has to do;
   - `unknown`: something that isn't known yet;
   - `next`: at what time the next one arrives, in figures. It has already been decided: it is in the log.
4. Follow these rules:
   - **Each sentence has its citation before the full stop,** or says “we do not know yet”. Instructions too: you cite the decision they come from. For example, for another case:

     ```text
     what: We closed the order website [5]. Today's collections go ahead [7].
     ```

   - Two sentences are two citations, even if they come from the same entry. If one comes from two entries, they go together: `[5 7]`.
   - Up to 40 words per line, not counting the citations.
   - In `channel` go only the names of the ones you would use, separated by a comma.
5. **Predict** which of your sentences it will flag, and check:

   ```sh
   python3 revisar.py 1
   ```

   `FAIL` has to be fixed. `look` is a question for you: answer it in writing, and it can stay.
6. The script checks that the citation exists, not that it says the same as your sentence. That is up to you:

   ```sh
   python3 radio.py frases 1
   ```

   It shows each sentence with the entries it cites below (`frases` means sentences). Cover the sentence, read the entry and ask yourself whether it is enough to say it.

**To pick up again:** save `trabajo/`.

## 3. After 3 hours (45 min)

1. Ask for the next moment:

   ```sh
   python3 radio.py momento 2
   ```

   With this, your three updates have gone out: a copy stays in `trabajo/enviados/` (sent) and **they don't change any more**.
2. Read what is new, up to 15:10 UTC. Look for what was said in the morning that is now known to be false, who added it and what contradicts it.
3. Complete `trabajo/avisos-2.txt`. There is one more line, `corrects`, which goes first in all three: **what had been said and what is known now,** with its citations. That makes six.
4. **Predict** and check, as before:

   ```sh
   python3 revisar.py 2
   python3 radio.py frases 2
   ```

5. Answer on paper:
   - Which detail did you leave out of the update for `users` and put, or could put, in the team's? Until when?
   - Why couldn't entry 20 be in your 12:30 UTC updates, if it happened at 11:41?
   - At 15:10 the board asks what time `reservas` will be back. What do you answer?

**To pick up again:** save `trabajo/`. **You can stop here.**

## 4. The service is back (30 min)

1. Ask for the last moment, up to 18:40 UTC:

   ```sh
   python3 radio.py momento 3
   ```

2. Before writing, note three things on paper: what is back, what was lost and what can't be undone.
3. Complete `trabajo/avisos-3.txt`. It is five lines again. The next update is on another day: say which. Look at the channels again: has anything changed?
4. **Predict** and check:

   ```sh
   python3 revisar.py 3
   python3 radio.py frases 3
   ```

5. Read the three updates for `users` one after the other. Would someone who read them all understand what happened to their data?

**To pick up again:** save `trabajo/`.

## 5. An update that sounds good (20 min)

This is another fictional case, at a skating rink.

1. Show the update they published and its log:

   ```sh
   python3 radio.py pista
   ```

   (`pista` means rink.)
2. Before touching it, find its four problems on paper: an assumed cause, a promised return time, a reassuring sentence without evidence and one of the five lines that is **missing**, although the log already had it decided. Next to the first three, write what the log says about it.
3. Write it again in `trabajo/reparado.txt` (repaired), with the same five lines. It goes in local time, which is also UTC−3.
4. **Predict** and check:

   ```sh
   python3 revisar.py reparado
   python3 radio.py frases reparado
   ```

**To pick up again:** save `trabajo/` and your four problems.

## 6. The boat storage (15 min)

On paper and with **no help**. Fictional case.

A boat storage looks after 40 motorboats. The gate is opened from an app, and that app is also used to send messages to the owners. Their phone numbers are also on a paper sheet. Zulma runs it and Beto looks after the systems. The place is in UTC−3. At 14:00 UTC, Zulma sent this through the app:

> “There was a minor fault. The gate was not affected. Everything is back to normal today.”

The log up to 17:00, in UTC:

| No. | Happened | Written down | Type | What |
| --- | --- | --- | --- | --- |
| 1 | 13:10 | 13:10 | fact | An outsider is using the account `muelle`, which administers the app |
| 2 | 13:20 | 13:20 | action | Beto disconnected the gate from the app. It is opened with a key, and there is always someone there |
| 3 | 14:00 | 14:00 | action | Zulma sent the message above |
| 4 | 12:50 | 14:40 | fact | The gate opened at 12:50 from the account `muelle`, without anyone at the storage asking for it |
| 5 | 15:10 | 15:10 | fact | They counted the boats: all 40 are there |
| 6 | 15:20 | 15:20 | question | Did anyone come in through the gate at 12:50? |
| 7 | 15:30 | 15:30 | fact | `muelle` is still open: the app company hasn't answered yet |
| 8 | 16:00 | 16:00 | decision | Each owner comes or phones to check what they left on board |
| 9 | 16:30 | 16:30 | decision | The next update goes out at 19:00 |

1. Write the 17:00 UTC update for the owners, with its six lines and its citations. Times in local time.
2. Which way do you send it? Which way don't you, and why?
3. Which detail don't you publish yet?
4. Zulma wants to add: “Nothing is missing”. What do you answer, and what sentence do you offer her?
5. The 14:00 message had three sentences. At 14:00, did the log support any of them?

**To pick up again:** save the five answers before opening the solution.
