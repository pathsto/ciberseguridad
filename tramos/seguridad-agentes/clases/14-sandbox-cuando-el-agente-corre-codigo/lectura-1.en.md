---
original: b73c309578b2
---
# The request was to add up a spreadsheet

## Two different texts

An **agent** is a model that asks to use **tools** and a program that runs them. One of those tools can be very broad: “run this code”. The model writes a program, the agent runs it and reads the result.

So there are two texts. The **request**, for example “add up the amounts in the spreadsheet”. And the **code** that came out of it. A defense that reviews the request looks at the first. What runs is the second.

## A solved case

Fictional case. A beekeepers' cooperative uses an agent that does sums with its honey spreadsheets. Rufina, who runs the office, asks it: “Add up October's kilos”. The agent writes a thirty-line program and runs it on Rufina's computer, under her user account.

The program adds up correctly. It also reads the folder where she keeps the bank keys and copies one into the result. There may be many reasons: an email with a hidden order, an example copied from elsewhere, a mistake. Let's look at what could have stopped it:

| Defense | Does it stop it? |
| --- | --- |
| Reviewing the request | No: “add up the kilos” was a good request |
| Writing to the model “don't read other folders” | It may help. If the model gets it wrong or follows another text, nothing is left |
| Rufina reading the code | Sometimes. It's thirty different lines each time, and the odd part may be well hidden |
| The operating system not letting it open that folder | Yes, whatever the code says |

Only the last one doesn't depend on guessing what the program does.

## How far a program reaches

When you run a program, the operating system gives it the same as your account. It can read your files and change them. It receives your **environment variables**, named pieces of data that each program inherits from the one that started it: keys are often put there. It can use the network, also to talk to other programs on your own machine. And it may never finish.

None of that was needed to add up kilos. The sum needs Python, the spreadsheet and a place to leave the total.

A **sandbox** is a closed place where the program finds only what you put in it. Systems security encloses a service this way when it's already known: what it needs is known and it's tested once. Here the program is a different one each time, and nobody has read it. That's why the enclosure is built around the **task**, not around the program.

## Starting from empty

There are two ways to build it:

- **Cover what's dangerous.** The program sees everything, except the folders you named.
- **Put in what's needed.** The program sees nothing, except what you named.

Rufina covers the `claves` folder, the one with the keys. In March she saves a copy in `respaldo`, the backup folder, and nobody remembers the enclosure. With the first way, the copy is in plain view. With the second it isn't: nobody put it inside.

The mistake each one brings is different too. If you forget to cover something, you don't find out. If you forget to put something in, the task fails and you see it right away.

Before the check, write from memory the three things the sum needed.

> **Sources:** that a tool that runs any command reaches everything the agent's process reaches, that a limit written only in the prompt isn't enforced and that each tool should run in a least-privilege sandbox are adapted from “Scoping Tools”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, in English, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary in our own words. The case and the comparison of the two ways are our own.
