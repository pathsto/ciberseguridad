---
original: 13a2dbcd2c26
---
# Every turn pays for what came before

## What is charged

A language model splits text into **tokens**, pieces that can be a word or part of one. Many services charge for them, and separate two prices:

- **Input:** everything the program sends the model in one call.
- **Output:** what the model writes.

In this class prices are in **credits**, a currency we made up, and they are per 1,000 tokens. Real prices change often and aren't needed to learn the calculation.

## Why it grows

In an agent, the model asks for a **tool**, a function the program runs; the program gives it the result and calls it again, until it answers. We call each of those calls a **turn**. The model starts from scratch on every call, so the program sends it everything before it again: that's why the history grows.

## A worked case

Fictional case. An estate agency's agent answers an enquiry in three turns. Per 1,000 tokens, input costs 5 credits and output costs 20. The first call carries 400 tokens: the instructions, the list of tools and the enquiry. On each turn the model writes 40 and the tool returns 160.

| Turn | Input | Output | Cost |
| --- | --- | --- | --- |
| 1 | 400 | 40 | 2 + 0.80 = 2.80 |
| 2 | 400 + 40 + 160 = 600 | 40 | 3 + 0.80 = 3.80 |
| 3 | 600 + 40 + 160 = 800 | 40 | 4 + 0.80 = 4.80 |
| **Total** | **1,800** | **120** | **11.40** |

Step by step, turn 2:

1. **What is sent.** What turn 1 carried, plus what the model wrote, plus what the tool answered: 600 tokens.
2. **What the input costs.** 600 × 5 ÷ 1,000 = 3 credits.
3. **What the output costs.** 40 × 20 ÷ 1,000 = 0.80.

Notice two things. What the model wrote in turn 1 was paid for once as output, and then again as input in turns 2 and 3. And the model writes the same amount in all three turns, but each one costs more than the one before.

Input isn't always what weighs the most. It depends on the two prices and the two sizes: you have to do the calculation.

## What this calculation assumes

That every input token is charged the same, including repeated ones. A real price list may have other prices for what is repeated, or charge separately for other things. Before using this calculation outside the class, you have to read the price list.

It also assumes that every turn adds the same amount. In a real agent, a tool can return ten tokens or ten thousand. That's why you add up what was left in the log, instead of multiplying by an average.

Before the check, cover the table and say from memory which three things travel in turn 2.

> **Source:** that agents depend on calls billed per token, and that using tools a lot raises the cost, are adapted from “Key Metrics to Track”, in [lesson 10 of AI Agents for Beginners](https://github.com/microsoft/ai-agents-for-beginners/blob/main/10-ai-agents-production/README.md), by Microsoft, [MIT](https://github.com/microsoft/ai-agents-for-beginners/blob/main/LICENSE). We compared it with the [automatic Spanish translation](https://github.com/microsoft/ai-agents-for-beginners/blob/main/translations/es/10-ai-agents-production/README.md). Changes: summary in our own words. The case, the prices and the calculation are our own.
