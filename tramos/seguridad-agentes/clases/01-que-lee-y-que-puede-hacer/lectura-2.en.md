---
original: d2ba0cda1d13
---
# Who could have written it

## The door is not the author

You already know where each text comes in. What is missing is who wrote it, and those are two different questions. At the piano workshop, the appointments come from the workshop's database. The comment on each appointment was written by the customer when booking it. The door is the workshop's; the text is not.

**Untrusted text** is text written, in whole or in part, by someone who cannot give the agent tasks. To find it, follow each piece of data back to the person who typed it. Three cases are misleading:

- **A record with several authors.** In an appointment, the workshop sets the date and the customer writes the comment. They are written down separately.
- **Another company's service.** If a supplier provides the calendar, it writes the calendar's responses. It may also write the description that presents that tool to the model, if the program takes it from there.
- **Something the agent itself stored.** The model wrote a note, but it may have copied it from an email. Its real author may be whoever sent that email, days earlier.

## “Could” is not “wanted to”

The table asks who **could** have written each text. It accuses nobody: almost every customer writes to get a piano tuned. It is there to show what it takes to get in:

| What it takes | Example at the workshop |
| --- | --- |
| Nothing: anyone can write it | The text of an email |
| A relationship with the workshop | The response from the calendar, which belongs to a supplier |
| Access that is already trusted | The instructions, changed by whoever maintains the program |

The less it takes, the more attention that row deserves. The ones at the bottom are not deleted: a trusted person can make a mistake, and a supplier can be broken into.

## One to complete

Complete this table on paper, with a reason in each row:

| Text | Where it comes in | Who could have written it |
| --- | --- | --- |
| Subject of an email | `leer_correo` | Whoever sent the email, customer or not |
| Description of `mandar_correo`, which sends an email, written in the workshop's code | `HERRAMIENTAS` | Whoever maintains the program |
| Comment on an appointment | `ver_turnos` | …? |
| Notice “that email does not exist”, written in the workshop's code | `leer_correo`, when it fails | …? |

For the third, ask yourself who typed it the first time. For the fourth, whether the one giving the notice is the workshop's own program or someone else's service sending its own text. Keep your answers: you will compare them in the first explanation of the check.

> **Source:** three of the cases follow “Key Risks”, from the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/): external documents and emails, the agent's memory and third-party tools. Changes: summary, selection and our own examples. The difference between door and author and the two tables are our own.
