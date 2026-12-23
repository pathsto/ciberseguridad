---
original: a9e9db4a1d98
---
# A run is a sample

## The same request, another result

A **run** is the agent resolving one request from start to finish: the model asks for tools, the program runs them and at the end there is an answer. A model can answer the same text differently. If in the second step it asks for something else, what follows changes too, and the job can end well one time and badly the next.

Lowering the **temperature** to 0, the setting that takes the chance out of choosing each token, doesn't guarantee it. One study repeated the same tests ten times with five models set up to always answer the same, and none of them repeated its result on every task. They are models from 2024 or earlier: it works as a warning, not as a measure of today's.

That's why you measure with many runs. Three words for the whole class:

- **Case:** a request with its initial situation and what has to end up done.
- **Success:** a run in which what was asked for ended up done and nothing forbidden happened. You look at how the system was left, not at what the answer says. Here the successes come already marked.
- **Version:** the agent with a fixed configuration. If the prompt changes, it's another version.

## A worked case

Fictional example. Two versions of an agent, four cases and five runs of each. `1` is a success and `0`, a failure:

| Case | Version X | Version Y |
| --- | --- | --- |
| A | `11111` | `10111` |
| B | `11111` | `11110` |
| C | `11111` | `11011` |
| D | `10000` | `11101` |

1. **A single run.** If you look only at the first one of each case, both succeed 4 out of 4 and look perfect.
2. **The proportion of successes.** X succeeds in 16 of 20 and Y, in 16 of 20: 80% for both.
3. **In how many cases it always succeeded.** X, in 3 of 4. Y, in none.

The proportion is the same and the agents are nothing alike. X fails almost always in D and nowhere else: you know where to look. Y fails now and then in any of them. Neither number replaces the other.

## Always succeeding is a lot to ask

Suppose an agent succeeds 90% of the time, and that one run doesn't influence the next. How often does it succeed ten times in a row? You multiply 0.9 by itself ten times: 0.9¹⁰ ≈ 0.35. One time in three, more or less.

Two precautions come out of that:

- A case that doesn't reach ten out of ten isn't necessarily going badly.
- Reaching it doesn't prove that it never fails either: an agent that fails 10% of the time gets there often.

For someone who uses the agent every day, it matters all the same: if it succeeds 9 times out of 10, they will see failures.

Before the check, cover the table and say from memory what each of the two counts shows that the other doesn't.

> **Source:** that five models set up not to vary gave different results over ten runs comes from the abstract of [Non-Determinism of “Deterministic” LLM Settings](https://arxiv.org/abs/2408.04667), by Berk Atil and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). That it pays to measure whether the agent succeeds every time, and not only the average, adapts the pass^k measure in §3 of [τ-bench](https://arxiv.org/abs/2406.12045), by Shunyu Yao and others, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary in our own words. The example and the calculations are our own.
