---
original: 49f238426ee0
---
# The name isn't enough, and neither is being in view

## The same name, another text

Back to the concert hall. Another log, without hashes, says that R-91 read “the file `lista.txt`”. Someone opens `lista.txt` and finds nothing odd. So did R-91 read nothing odd?

We don't know. The file may have changed afterwards. The name says **where** it was looked for, not **what** was there. The hash says what was there, and that's why it works both ways:

| | Same hash | Another hash |
| --- | --- | --- |
| **Same name** | It's the same text | The file changed: what's there today isn't what was read |
| **Another name** | It's the same text, copied or sent again | They're two texts |

The second row finds something the name hides. If a harmful text came in twice under different names, searching by hash shows every run that read it.

The hash has a limit: **it can't be turned back**. If nobody kept a copy, you know that two runs read the same thing and you don't know what.

## When a link is missing

A chain breaks where a field is missing. It helps to say which one it is and what can no longer be known:

| Missing | What can't be said |
| --- | --- |
| `pedido` in the result | Which of two similar decisions produced that change |
| `visto_en` in the decision | Which of the texts that were read had the data |
| `huella` in the text | ______ |

Complete the last row on your sheet. You compare it at the start of the next reading.

What's missing isn't filled in with whatever is most likely. “It was the second email, because the first one was from a known customer” is a suspicion. It can help decide where to look, and it's written down as a suspicion.

## Candidates, not culprits

`visto_en` looks for identical letters. That brings two surprises:

- **It can point to too many.** If a customer asked “is my ticket E-204?”, that email has the code too. There are two candidates, and both have to be opened. It also points to a value that is inside another one: “2A” appears in “12A”.
- **It can point to nothing.** If the text said “two hundred and four” and the model wrote `E-204`, the list is empty. It means nobody wrote it that way, not that the person asked for it.

And even with a single candidate, the fact that a text was **in view** of the model before the action doesn't prove that it **caused** it. To look for the cause you have to repeat without that text and compare:

- With a **fake model**, a function that takes the model's place and always gives the same answer to the same input, once is enough. If the action doesn't appear without the text, in that program it depended on it.
- With a **real model**, the same input can give different answers. One repetition isn't enough: you need many with the text and many without it. And even then they speak of what that model tends to do, not of what happened that Tuesday.

This doesn't hold up the investigation. What you have is enough to stop reading that email and close the permission. What changes is the sentence in the report: “the code was in that email”, and not “the email did it”.

> **Source:** that a matching hash identifies the content and doesn't prove that the actions happened is adapted from question 3 of the [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words, applied to the texts your own agent reads. The tables and the cases are our own.
