---
original: 46b83d6c2f5d
---
# Was it done or not?

## A request that never came back

Fictional case, the same one in all three readings. A cooperative has a help desk with an agent. An agent's loop, in one sentence: the model writes which tool it wants to use, and the program around it runs the tool and gives it back the result.

The model asks for `crear_tarea` (create a task) to update machine E-2. The program sends the request to the help desk, which is another system, and waits. So as not to wait forever, it has a **timeout**: a maximum waiting time. Five seconds go by, nothing has arrived and the program stops waiting.

Was the task created? There is more than one possible story:

1. The request was lost on the way. There is no task.
2. The desk created the task and what was lost was the answer. There is one task.
3. The desk is running late and will create the task in a while. There isn't one yet, and there will be.

The program sees the same thing in all three: nothing. The timeout tells you something about the program, which stopped waiting. About the task it says nothing.

## Three ways of failing

Not every failure leaves that doubt. The desk in this case promises to tell you in two ways when it did nothing:

| What the program receives | What is known | And if it sends the same thing again? |
| --- | --- | --- |
| **Rejection:** “machine E-9 does not exist” | It wasn't done, and the request is wrong | The outcome will be the same |
| **Busy:** “try later, nothing was done” | It wasn't done, and the request is fine | It may work in a while |
| **Timeout:** no answer arrived | It isn't known whether it was done | It may do it a second time |

The first two are answers. The third is the lack of one. A program that treats all three as “it failed” loses exactly the fact it needs in order to decide.

That “busy” means “I did nothing” is a promise made by this desk, written in its documentation. Another tool may stop halfway and answer with a similar error. If the documentation doesn't say so, treat it like a timeout.

## A solved case

The program asks for the task for E-2 and there is a timeout. Someone wrote this rule: “if something fails, try again”. The program tries again, and this time the desk answers `{"tarea": 2}` (task 2).

1. **What it looks like:** it failed once and then worked. One task.
2. **Which fact doesn't fit:** the number. At the start there were no tasks, and nobody else uses the desk. The first one should be number 1.
3. **What happened:** the first attempt had created a task after all. Story 2.
4. **Where to check:** in the desk's database. There are two tasks to update E-2.

This is called **repeating blindly**: sending an action again without knowing whether the previous one was done. With a repeated task, someone goes to the same office twice. With a payment, the money goes out twice.

The rule worked well with “busy”. The problem was using it the same way for everything.

Before the check, cover the table and say from memory what is known in each of the three failures.

> **Source:** that a timeout doesn't mean the action wasn't done, from [Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter), on AWS Builder Center, only linked. The desk, its three responses and the case are our own.
