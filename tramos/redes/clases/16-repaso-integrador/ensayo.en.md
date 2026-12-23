---
original: 6960be6c210c
---
# The oral rehearsal

**Help allowed: no help.** You can use paper, the terminal and `diagnostico.py`. No notes and no search engines. Don’t read “The case” until you have the clock ready. It’s fictional.

It’s a rehearsal: it shows you where you get stuck and doesn’t count as the stage’s oral, even if you do it with someone else. It doesn’t include the challenges, which haven’t been published yet, or the questions from two earlier stages. For those, another day, choose a question from the final self-assessment of two stages you’ve already taken and answer it out loud.

## Getting ready (5 min)

In the lab folder, run `bash preparar.sh`. Then choose how you’re going to do it:

- **With someone else.** They don’t need to know the subject. They watch the clock, and before each command they ask you: “what do you expect to come out?” At the end they ask you a follow-up question.
- **Without anyone else.** Speak out loud anyway, as if you were explaining it to someone. Say what you expect **before** you press Enter. If you can, record yourself, and delete the recording when you finish.
- **If you don’t speak or can’t do it out loud right now.** Choose one of the two above and do it the way you always communicate: in sign language, with an app that reads out what you write or by writing it straight through. If your way takes longer, carry on until you finish and note how long it took.

**Without Python,** say what you expect from each command all the same. The other person reads you the output, which is in the solution; if there’s nobody, cover the solution with a sheet of paper and move it down one point at a time.

This way of dividing the time is ours. Whoever gives you your oral may use another.

| Minutes | What you do |
| --- | --- |
| 0 to 4 | Point 1: you read a capture |
| 4 to 13 | Points 2 and 3: you diagnose and repair |
| 13 to 17 | Point 4: you predict a change and check it |
| 17 to 20 | Point 5 and a follow-up question |

## What people look at

- You say what you expect **before** each test and each change.
- You separate what you saw from what you infer.
- For each message, you say who could have sent it.
- You propose two causes and a test that separates them.
- You make one change at a time and repeat the same request.
- Your repair allows nothing the table doesn’t ask for.
- When you don’t know, you say so and explain how you’d find out.

## The case (20 min)

Start the clock and only then read.

A mountain hut has two networks joined by `r1`. On `puerta` (door) is `guardia` (warden), `10.160.10.21`. On `sala` (lounge) is `camas` (beds), `10.160.20.14`, with the program that says which beds are free, on TCP 7700, over HTTP. On both networks, `r1` has the address ending in 1. They use only IPv4. The table has one row: `puerta` → `camas`, TCP 7700, yes. Everything else, no. `guardia` can’t open the page, and there’s more than one fault.

1. Yesterday someone tested and saved this capture, taken on `guardia` and put together by `diagnostico.py`. Next to it they wrote: “`camas` refuses the connection.” Explain the two lines, say where `seq 0` and `ack 1001` come from, and whether the note is right.

   ```text
   IP (ttl 64) 10.160.10.21.41000 > 10.160.10.1.7700: Flags [S], seq 1000, length 0
   IP (ttl 64) 10.160.10.1.7700 > 10.160.10.21.41000: Flags [R.], seq 0, ack 1001, length 0
   ```

2. Make the request properly. Give two causes for what you see and choose a test that separates them. Repair it in `trabajo/refugio.txt`.

   ```sh
   R=trabajo/refugio.txt
   python3 diagnostico.py pedir $R guardia http://10.160.20.14:7700/
   python3 diagnostico.py capturar $R guardia 10.160.20.14 7700 camas
   python3 diagnostico.py mostrar $R r1
   ```

3. Repeat the request. Say what changed, what is ruled out and which cause comes next. Repair it and run `bash check.sh refugio`.
4. Add this line **at the end** of the rules on `r1`. Predict whether `guardia` still opens the page and whether anything that gets through changes. Check it with the request and with `check.sh`.

   ```text
   regla iifname "puerta" ip daddr 10.160.20.0/24 drop
   ```

5. Describe a decision from your project and what would make you change it. If you haven’t started it, say which three networks you’d set up and one “no” row you’d test first.

**Follow-up questions, choose one.** If there’s nobody else, use a die: 1 or 2, the first; 3 or 4, the second; 5 or 6, the third. “Why is a `ping` to `camas` no use to you here?” “It works now. What do you still have to check?” “How do you know `camas` sent that RST?”

If you’re stuck for more than a minute, note where and go on to the next one. Stop at 20 minutes, unless your way takes longer. What was left undone is a result too.

## Noting down and comparing (15 min)

1. Without correcting anything, write in one line what you said at each point and where you got stuck. Next to it, your confidence from 1 to 5.
2. Save those lines on the site and only then open the solution. Next to each row of its list, copy the sentence you said. If there’s no sentence, that point is missing.

The case and the way the time is divided are our own. What the live practice and the oral ask for comes from the [stage plan](https://github.com/pathsto/ciberseguridad/blob/main/tramos/redes/tramo.json), in Spanish.
