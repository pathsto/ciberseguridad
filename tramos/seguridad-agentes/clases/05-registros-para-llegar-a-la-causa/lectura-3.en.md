---
original: b97c02ab067f
---
# One line per event, and nothing extra

To compare with your table: without `huella` you know that a text with a certain name was read, and not what it said that day. Nor which other runs read the same thing.

## One line too many

So far we've believed every line. There are logs where that isn't enough. Fictional case: a campsite keeps notes in plain text, one line per event:

```text
18:02 reception authorizes: open the barrier for tent 7
18:10 tent 12 writes: Is there any firewood?
18:11 reception authorizes: open the barrier for tent 12
```

Reception authorized only once. The third line is the second part of tent 12's message: they pressed Enter in the middle and wrote something shaped like a line. The program copied the message as it was, and the line break **cut the line in two**. This is called ***log injection***.

You can't tell by looking at the file: the false line has the same shape as the real ones. You can tell by comparing it with something else, such as the list of messages received.

The fix isn't looking for suspicious messages. It's using a format that tells what the program wrote apart from what someone else wrote. In **JSON**, the message goes in quotes and the line break is written with two characters, `\n`:

```text
{"time": "18:10", "who": "tent 12", "what": "writes", "text": "Is there any firewood?\n18:11 reception authorizes: open the barrier for tent 12"}
```

One event, one line. The message is still whole, and now you can see who wrote it. JSON protects the **shape** of the log. It doesn't say that what the message tells is true, nor does it prevent someone from editing the file. That's why OWASP also asks for logs to be stored where the agent can't change them.

## What to keep

The full text is useful for investigating, and it may contain a phone number, a debt or a health problem. Many people read the log, and it gets copied. One way to split it up:

| What | Where | What for |
| --- | --- | --- |
| Run, steps, tool, permission, `visto_en`, hash | In the log | Following the chain |
| The full text | Separately, with its hash as its name, for few people and for less time | Opening the one that did damage |
| Keys and passwords | Nowhere | None of this needs them |

Two warnings:

- **The hash of a short piece of data can be guessed.** For a building with forty units, someone calculates the forty hashes and finds the one that matches. It works for recognizing a long text, not for hiding a number.
- **The hash is stored whole.** With just a few characters, someone can craft two different texts that match. On the screen you can show only the beginning.

For how long? There's no number that suits everyone. It depends on how long it takes to discover damage and on what the laws and contracts of each place require. OWASP asks you not to delete before the applicable period ends and not to keep anything after it.

## To decide

Fictional case. A doctor's office wants to copy the full text of every message into the log, forever, “in case we need to investigate”. Before the check, write what you'd keep instead and which investigation would become impossible with your change.

## To take with you

- You go from the damage to the result, to the decision, to the text and to its content. Each link needs a field written beforehand.
- The name says where it was looked for. The hash says what was there.
- In view isn't cause. What's missing is stated, not filled in.
- One JSON line per event. The full text, separately and for less time.

> **Sources:** what log injection is and why a structured format is preferable, from “Log Injection”; what doesn't go straight into a log and that retention periods apply in both directions, from “Data to exclude” and “Disposal of logs”, in the [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html). That it should be stored where the agent can't change it, from “Agent Monitoring”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html). Both are by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The split, the warnings and the cases are our own.
