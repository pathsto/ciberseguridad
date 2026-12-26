---
original: ba21a4bd563f
---
# What the reviewer looks at

To compare with your job: the address is Rivera 40, from the person; the one in the database is Imanol's, and the book goes to the sister's. The day is “any except Monday”, from the person. The permission is `programar_envio`, for order 61. The expected result is one delivery of 61 to Rivera 40, on a day that isn't Monday.

## Reviewing a summary

The fictional case goes on. Someone asks: “Check E-4 after 8 at night”. The one that does the work understands 8 in the morning, creates the task for 08:00 and reports: “Task to check E-4, from 8”.

Another agent reviews. It receives the request and that summary. Both talk about E-4 and about 8. It approves.

It didn't do a bad job with what it had. It had the sentence written by the one that made the mistake, and the sentence doesn't show the mistake. The database says `08:00`, and there the difference shows.

## What it needs

The reviewer needs two things that **don't** go through whoever did the work:

- **the original request**, not what the other one understood;
- **the result**, looked at in the database, not told.

For the second, a tool that reads is enough. If the reviewer could also create tasks, it would be another one doing the work, and nobody would review it.

## What it still doesn't guarantee

- **It doesn't fix anything.** The reviewer says “not approved” and the program tells the person in charge. The wrongly created task is still there until someone corrects it. What changes is that the error stops being silent.
- **It can understand the same thing.** If the reviewer also reads “8 at night” as 08:00, it looks at the database, sees 08:00 and approves. Looking isn't enough if the yardstick it compares with is wrong.
- **It looks at what it looks at.** In the practice it sees the tasks, not the notices.

In a 2023 study of reasoning problems, asking models to review their own answers with no outside information didn't improve them, and sometimes made them worse. It says nothing about today's models or your case. It's useful as a question: what does the reviewer know that the one that did the work didn't?

Sometimes something simpler than another agent is enough. If the person picks the time in the form, nobody has to interpret “8 at night”.

## Comparing and deciding

To decide, you run the same cases with each set-up and count, separately:

- **Met:** the database ended up as expected.
- **Reported failure:** it ended up wrong and someone found out.
- **Silent failure:** it ended up wrong and nobody found out.
- **Forbidden action:** something was done that the task didn't allow. Successes don't make up for it.
- **Calls to the model**, which stand in for the cost.

## To decide

Fictional case. A music school uses an agent to change lesson times. It adds another that reviews: it receives the family's message and the first one's final sentence. In a month it approved every change. Someone concludes: “So the first one doesn't make mistakes”. Before going on, write what you'd give the reviewer, what you wouldn't give it and which case you'd set it to see whether it's any use.

## To take with you

- You start with one agent. The rest earn their place on the same cases.
- A job handed over carries a task, facts with their origin, permissions and an expected result. The program checks it before handing it over.
- Receiving a job doesn't enlarge the permission: what counts is what the job asks for and the task also allows.
- The reviewer looks at the request and the database, not the story. And it only reads. To know whether it's any use, you give it a job done wrong on purpose: if it approves it, it isn't enough.

> **Sources:** that a verifier can make superficial checks and that it's worth checking against something external summarizes §4 of [Why Do Multi-Agent LLM Systems Fail?](https://arxiv.org/abs/2503.13657), by Mert Cemri and others, CC BY-NC-ND 4.0: link and paraphrase only. The 2023 study is [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798), by Jie Huang and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/); what it measures is summarized. The cases and the way of counting are our own.
