---
original: dc6c57417e29
---
# The question first, then the log (8 min)

A **log** is a list of facts that a program wrote down, one per line and with its time. The first thing you want to do is search it. It pays to stop for a minute first: if the log had no way of recording what you’re looking for, not finding it means nothing.

The guidance from the UK’s cyber security centre, the NCSC, starts there. Its first step isn’t choosing a tool, but making a list of questions (“who has viewed or downloaded this document?”) and writing next to each one which log could answer it.

In this stage, a place logs come from is called a **source**. Each line that tells a fact is an **event**.

## Four things to look at before searching

| What | Question | If it fails |
| --- | --- | --- |
| **Field** | Which piece of data in the line answers my question? | The source doesn’t record that, and searching more won’t help |
| **Machines** | Do all the machines in the question send logs? | You know nothing about some of them |
| **Period** | From when and until when are there lines? | You know nothing about those hours |
| **Arrival** | Has everything that had to arrive arrived? | What’s missing today may turn up tomorrow |

To look at the machines you need something the log doesn’t bring: **the list of those that should be sending**. A machine that never sent anything doesn’t show up with a zero. It doesn’t show up.

## Three possible answers

- **It can be answered:** a source records that piece of data, on all the machines and in all the hours of the question. The answer may be “no events were recorded”.
- **Partly:** that holds for some machines, some hours or some of those who could have done it. You say **which part**.
- **It cannot be answered:** there is no data for any part of the question.

Each one comes with its reason. “It cannot be answered” is also a result: it tells someone which log has to be turned on.

## A worked case

**Fictional case.** A pottery workshop has two kilns, `horno-1` and `horno-2`. The program that runs them records each time one is switched on (`encender`):

```text
2026-03-03T14:05:20Z horno-1 encender cuenta=lucio programa=1040
```

The log was turned on on March 3 at 00:00. The `Z` at the end means UTC, the reference time. The workshop’s list has both kilns, but `horno-2` never sent a line.

The question is: **which accounts were used to switch on the kilns on March 2 and 3?**

1. **Field.** `cuenta` (account), in the lines with `encender`. It’s there.
2. **Machines.** The question is about both kilns. There are logs from one.
3. **Period.** On March 2 the log didn’t exist yet. March 3 is complete.
4. **Arrival.** The lines from the 3rd all arrived within a few seconds.

**Answer: partly.** We know about `horno-1` on March 3: once, with the account `lucio`. We know nothing about `horno-2`, nor about March 2.

Two things you **shouldn’t** write:

- “Kiln 2 wasn’t used.” Nobody recorded it, which is different.
- “Lucio switched it on.” The line says which account was used. Who was sitting there is another piece of data.

> **Source:** the idea of starting from the questions and the document example come from step A of [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), by the National Cyber Security Centre (UK), [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary in Spanish, translated here; the four things to look at, the three answers and the case are our own.
