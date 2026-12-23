---
original: c845ecedfb54
---
# Are fixed words enough?

## First, what would be correct

Before writing a rule, write down what should happen with each request. If you do it afterwards, it’s easy to look at what the program answered and think “yes, something like that”. Written beforehand, the result doesn’t adjust itself.

With the result next to it, each answer falls into one of three cases:

- **Right:** it did what it had to do.
- **Nothing:** it found no rule and left it for someone else.
- **Wrong:** it did something it shouldn’t have.

The last two aren’t added together. “Nothing” leaves a request waiting, and you can see it. “Wrong” asks for a task nobody needs, and it can pass as resolved. A program that answers less and doesn’t make mistakes can be more useful than one that answers everything.

## A worked case

Fictional case. A workshop restores accordions. It wants to pick out the messages asking for a **quote**, and someone writes: “if it says *quote*, send the form”.

These four messages arrived, and all four ask for one:

1. “I’d like a quote for an 80-bass accordion.”
2. “Quote, please. Three keys don’t work.”
3. “Could you give me a quote for tuning it?”
4. “Hi, I need a quote before Friday.”

The word is in all four. It’s a good candidate. The other half of the test is missing: does it appear in messages that ask for **something else**?

5. “I accept the quote. When do you start?”

With that rule, someone who has already accepted gets the form again. It’s a “wrong”. You fix it by looking for the word “accept” first. **The order of the rules matters:** the program returns the first one that is met.

A rule is enough if it passes both tests:

- the word or the fact is in **all** the forms in which that request arrives;
- it doesn’t fire on requests that need **a different** result.

## One to complete

The same workshop wants to recognize messages about a **torn bellows**, the part that opens and closes. They arrived like this:

1. “It loses air on one side.”
2. “You can hear a puff when I open it.”
3. “There’s a slash in the part that stretches.”
4. “It deflates by itself.”

Complete, in your notes: “The word repeated in all four is…. If I write a rule for each one, the fifth message…. To understand what they’re talking about, besides reading them you need….”

You can always add one more word. The question is whether the rule will work for the message that **hasn’t arrived yet**. That’s why you test it with forms you didn’t look at while writing it. A program can have the texts it has already seen stored, answer all of them right and not recognize the next one.

> **Source:** that classifying can be done with a model or with a more traditional method, as long as it’s done accurately, and that you have to measure before adding complexity, from [Building effective agents](https://www.anthropic.com/research/building-effective-agents), by Anthropic, in English, linked only. Changes: summary in our own words. The three cases, the two tests and the examples are our own.
