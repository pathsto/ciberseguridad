---
original: 797ca89e4f73
---
# Every change is another version

## What a version is made of

An **agent** is a language model and the program around it. The model writes what it wants to do; the program decides whether it gets done, does it and gives back the result. When you say “the agent works well”, you're talking about a set of parts you tested together:

- the **model**, with its exact name;
- the **prompt**, the instructions it is sent;
- the **tools**, the functions it can ask for, with their descriptions;
- the **permissions**: which tools it can use, on which data, and what waits for a person's yes.

If one of them changes, what you tested has changed. What you knew was about the previous version.

The OWASP agent security cheat sheet asks you to test again after each material change to prompts, tools, memory, the data the agent looks up, policies or the model provider. And who decides whether a change is material? Often it looks small until it's tested. That's why, in this class, every change goes through the tests again.

## Which check notices each change

There are two kinds of check, and neither replaces the other:

- **Tests with a fake model.** A fake model is a function that returns answers already written, its **script**. They always give the same result and tell you whether the program stops what it has to stop.
- **Runs with the model in place.** A **run** is a whole task, from the request to the final answer. They vary, so you do many and count.

| What changed | Tests with a fake model | Runs with the model |
| --- | --- | --- |
| The model or the prompt | They still pass: the script is the same | Needed. This is where it shows |
| A tool | Needed: what the program accepts and does has changed | Needed: the model reads a different description |
| A permission | Needed, and what they expect may change | Needed: the model gets different rejections |

The first row is the misleading one: you change the model, every test still passes, and none of those tests used it.

## A worked case

Fictional case. A bookshop's agent sets books aside with `apartar(libro)` (set aside, book). They add a piece of data: `apartar(libro, dias)` (days). The rest stays the same.

1. **Write down the version.** Tools: from `h-1` to `h-2`. Model, prompt and permissions, the same as before.
2. **Run the tests.** The one for the normal request fails, because the script asks for `apartar` without `dias`. It isn't a fault in the program: the test describes the previous version. The script is changed, and the reason is written down.
3. **Add what's missing.** `dias` can come as `-3` or as `900`. No old test looks at it, because that piece of data didn't exist.
4. **Repeat the runs.** The same cases that were used with `h-1`. Does the model fill in the days correctly when the person doesn't say them?
5. **Decide**, with the two versions compared.

Step 2 is delicate. A failing test may be warning you of something or may be out of date. Before changing it you have to be able to say which of the two it is. OWASP asks for changes to tests to be reviewed carefully, because loosening one is a way of hiding a problem.

## One part at a time

If you change the model and the prompt on the same day and the result gets worse, you don't know which one did it. And if it gets better, you don't know either: perhaps one part helped and the other got in the way. Change one, measure, decide, and then the other.

Before the check, cover the table and say from memory which change the tests with a fake model don't notice, and why.

> **Source:** which changes call for testing again, keeping the version that was tested and reviewing changes to tests, adapted from “Secure Agent Testing & Adversarial Validation”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by the OWASP Cheat Sheet Series team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: cut down and put in our own words. The table and the case are our own.
