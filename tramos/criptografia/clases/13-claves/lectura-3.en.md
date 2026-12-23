---
original: 7bcaec8283db
---
# When a key is exposed, and when an agent uses it

## The two questions

A key is **exposed** if someone who shouldn't have it could have copied it. You don't need to know that they used it. From there, two questions put the work in order:

1. **Which keys could be obtained from what was copied?** Not just the one you can see. If it opens others, those count too.
2. **What does that person already have?** What they open with their own copies doesn't depend on what you do in your folder.

The first says what has to be changed. The second, what can no longer be fixed by changing keys.

## What to do and what can't be recovered

- **Stop encrypting with it**, right away.
- **Change every key that could be obtained**, and encrypt again what they protected.
- **Use the old one only to open what's left to move**, with care: what it opens may have been written by someone else. With AES-GCM, the key that opens also encrypts.
- **Delete it** when it's no longer needed.
- **Assume that what was copied has been read.** Encrypting your file again doesn't touch the one on another computer. If it was a password, you change it. If it was the location of a truffle ground, there isn't another one to put in its place: you have to tell people and decide with that in mind.

That's why the plan is written beforehand: where each key is, what it opens, who changes it and who gets told. And that's why it matters how much each one opens. A key that opens one file leaves a problem the size of one file.

## An agent that works with the files

Fictional case. The cooperative wants an agent to add up the month's harvests. An **agent** is a program that uses an AI model to decide on steps and use tools. There are two ways to give it access:

- **Hand it the key.** The agent opens the files on its own.
- **Have it ask for the operation.** Another program has the key. The agent asks it “open `ladera`” and gets the text or a rejection. In the cloud, a service that stores keys and performs operations with them is called a **KMS** (key management service). Here we'll call it the **service window**.

| | With the key | With the service window |
| --- | --- | --- |
| Where does the key end up? | In the agent, and wherever what it reads and writes gets stored | Only in the service window |
| Who decides what gets opened? | The agent | The service window, if it has rules |
| Is it written down? | Only if the agent writes it down | The service window can write it down |
| How is access taken away? | By changing every key it could obtain, not just the one it was given | By no longer serving it |

The difference weighs more with an agent because it reads texts that other people wrote, and one of them may carry a hidden instruction. If it follows it, it will use everything it has at hand.

The service window doesn't do magic. **What it hands over is already out:** the agent read that text and can repeat it. And a service window that opens whatever it's asked, with no rules, protects the key and not the files. It also has to be a separate program, with the key in a place the agent can't read.

## Decide without help

Fictional case. A hotel keeps one encrypted file per guest, with their name, their room and what they spent. Every night an agent has to send the total spent to the office. Today the service window opens that night's complete files for it and writes down each request.

Before the check, write down which two things about the design are right, what the agent sees that it doesn't need and which operation you'd ask for instead of “open.” The reading doesn't solve it.

## To take with you

- Encrypting moves the problem to the key: where it lives, who uses it and how it's changed are decided beforehand.
- Changing the master key redoes the cards. The data keys are still the same ones.
- If something was exposed, change every key that could be obtained from it. What was already copied doesn't come back.
- It's better for an agent to ask for the operation, with limits and a log, than to give it the key. You still have to watch what it's handed.

> **Source:** what an exposed key is, that you stop encrypting with it, that using it to open earlier information may be allowed within limits, and what goes into a recovery plan, from §5.5 of [SP 800-57 Part 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-57pt1r5.pdf), by Elaine Barker (NIST), [public domain in the US](https://www.nist.gov/open/license#techpubs). That an application's code shouldn't handle keys and that operations should be done where the keys are stored, from the “Storage” part of [Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: translation and paraphrase. Applying it to an agent, the comparison in the table and the cases are our own.
