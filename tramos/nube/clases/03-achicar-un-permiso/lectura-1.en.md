---
original: fd7ebc52e38a
---
# The task decides, not the count (8 min)

Almost every program starts out with too much permission. Someone put “everything” so that it would work, and it did. Cutting it down is scary, because nobody wants to break something at three in the morning. This class is about how to do it without guessing.

## What you need to recall

A **policy** is a file with rules about what an **identity** can do: a person, a program or an agent. Each request to the cloud names an action, such as reading, and a resource, such as a file. It is decided like this:

1. Every request starts out rejected.
2. It is accepted if an `Allow` rule reaches that action, on that resource, with its conditions met.
3. If a `Deny` rule reaches it too, it is always rejected, whatever the order.

## A worked case

**Fictional case.** A veterinary clinic keeps its files in a **bucket**, the named place where the cloud stores files. The program «recordatorios» (reminders) has permission for the whole bucket. Its task is written down, and this is everything it does:

> Every morning it reads the day's appointments, in `turnos/`, and sends the reminders. On the 1st it saves in `resumenes/` how many reminders it sent the month before.

The log from 3 to 16 December shows just one thing: 14 reads in `turnos/`.

If the permission came from the count, it would be “read `turnos/`”. On 1 January, the summary would fail. **When something isn't in the log, it means it wasn't used on those days. It doesn't mean it isn't needed.**

The permission comes from the task. Before touching the policy, you write a table with **both sides**:

| Request | I expect | Why |
| --- | --- | --- |
| Read `turnos/2026-12-17.csv` | allowed | It does this every morning |
| Save `resumenes/2026-12.csv` | allowed | It does this on the 1st |
| Read `fichas/luna.pdf` | rejected | The task doesn't mention the records in `fichas/` |
| Delete `turnos/2026-12-17.csv` | rejected | The task doesn't delete |
| Read `resumenes/2026-11.csv` | rejected | It saves them. It doesn't read them |

The last row is harder: `resumenes/` is in the task, but for saving, not for reading. Each request is an action **and** a place.

## So what is the log for?

For asking questions. Each difference between the log and the task is one:

- **It's in the task and not in the log.** Does it happen only now and then, or is the task out of date?
- **It's in the log and not in the task.** Is the task incomplete, or is the program doing something it shouldn't?

The answer is written down **in the task**, and from there it moves to the permission. If the task isn't written down, that is the first step.

AWS has a tool that builds a policy from what an identity used in up to 90 days. It saves work, and the same page says you can add and remove permissions afterwards. It also warns that, in those policies, it doesn't identify actions on the data, such as those on files in S3, its storage service. It is a draft to compare with the task.

Before the check, cover the table and say from memory one row from each side, with its reason.

> **Sources**, linked only: giving only what the task needs, from [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html); how a request is decided, from [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html); the tool and its limits, from [IAM Access Analyzer policy generation](https://docs.aws.amazon.com/IAM/latest/UserGuide/access-analyzer-policy-generation.html). They are by Amazon Web Services. The veterinary clinic and the explanation are our own.
