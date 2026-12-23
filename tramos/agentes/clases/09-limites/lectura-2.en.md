---
original: 7486ab036d37
---
# Which number, and where to look

## The number comes from legitimate work

A cap that is too low cuts good work. One that is too high lets the runs that were never going to end overspend. To choose it you need one fact: **how much the most demanding legitimate task needs**. Then you add a margin and write down the reason.

The reason matters as much as the number. “20, because the longest task uses 14 and I leave it 6” can be discussed and reviewed. “20, because it sounds right” can't.

## A case to complete

The help desk wants a cap on identical calls. These are the facts:

- While a machine is updating, the agent looks it up every 10 seconds. The first lookup arrives at second 10.
- The update ends, at the latest, at second 70 of the run.
- Looking it up changes nothing in the database.

Complete on paper:

1. In the worst case, lookup number ______ is the first to find the machine up to date.
2. With a cap of 5, that day the run ends ______.
3. I choose ______, because ______.

One reason doesn't come out of the count: looking something up too often does little harm. If the repeated call were `enviar_aviso`, would you use the same number? A single cap for everything is simpler, but not all repetitions cost the same.

## Where to look

The cap has to be in the **program**, before each step, and in a place the model can't change. Writing “don't take more than 20 turns” in the prompt is a request: the model may not follow it. The **prompt** is the text it's sent.

There are two moments to look:

| Moment | What is checked | Why there |
| --- | --- | --- |
| Before calling the model | Turns, time and cost | It's what is about to be spent |
| Before running a tool | Time and identical calls | Only now do we know what it asked for, and nothing has changed yet |

Checking between one step and the next has a limit: if a tool hangs, the program is left waiting and never gets to check. For that, each call also needs its own **timeout**, a maximum wait. In the practice the tools always answer, so we don't write one.

## The clock

To measure how much time has passed, it's best to use a clock that doesn't go backwards. The computer's time of day can change: someone corrects it and the count comes out wrong. Python has `time.monotonic()`, which doesn't go backwards or change with those adjustments. Its value says nothing on its own; what's useful is the difference between two readings.

In the practice we use a **simulated clock**: a number that goes up by 8 seconds for each call to the model and by 2 for each tool. That way the test doesn't really wait and always gives the same result.

## The stop notice

A cap is decided by someone in advance. Sometimes you need to stop **now**: the request was wrong, or something looks odd. That's what the **stop notice** is for, a signal that a person turns on and the program checks. It can be a button, a file or a row in a table.

When should it be checked? Suppose the program only looks at it at the start of each turn:

1. Second 30: it checks the notice. There isn't one.
2. Seconds 30 to 38: the model answers. It asks for `crear_tarea` for E-4.
3. Second 35: someone turns on the notice.
4. Second 38: the program runs `crear_tarea`.

The task was created after the notice. That's why it's checked **before each action**, as well as before each call. Even so, if the notice arrives while an action is under way, that action finishes: the program stops before the next one.

> **Source:** that it helps to set thresholds on the use of tools and to halt, slow down or hand over to a person when they're exceeded, and that they can be based on quantity or accumulate a value, are adapted from “Rate limiting”, in [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. What `time.monotonic()` does comes from the [Python documentation](https://docs.python.org/3/library/time.html#time.monotonic), linked only. The case, the counts and the moments to look are our own.
