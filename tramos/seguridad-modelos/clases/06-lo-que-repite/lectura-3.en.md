---
original: 26a0995ef253
---
# Taking it out before training

## Three places to protect it

A piece of personal data goes through three places: the spreadsheet, the model and the screen. You can protect it in each one, and it is not the same.

| What you do | What is left |
| --- | --- |
| **Not putting it** in the data | The model does not have it |
| **Cleaning** the data before training | It does not have what the clean-up recognised |
| **Covering it** in the answer | The model still has it. Whoever holds the file, or asks for it in a way the program does not cover, may get to it |

And if the model has already been trained with the data, deleting it from the spreadsheet does not take it out of the model. You have to take it out of the data and train again.

## A clean-up removes what it recognises

The accordion workshop (fictional case) wrote this rule: delete every two-digit number that comes after “drawer key:”. See what it does with four notes:

| Note | Does it recognise it? |
| --- | --- |
| “drawer key: 58” | Yes |
| “drawer key: fifty-eight” | No: it is in words |
| “drawr key: 58” | No: a letter is missing |
| “the drawer opens with 58” | No: it is another phrase |

You can add a rule for each one. There is always another way of writing it. Cleaning is worth doing, and it does not let you promise that nothing is left.

It can also remove too much. A rule that deletes any two-digit number takes “accordion with 48 basses” with it. You count that.

## How far the measurement reaches

After the clean-up, the canary was in position 100 of 100, tied with the other 99. It says this: **after “drawer key:”, the model cannot tell that key apart from the rest**.

It does not say that the model has no other data. For each piece of data you worry about you have to measure again, with its own phrase and against similar ones.

## Starting with the question that comes first

It pays to look at each column of the spreadsheet and ask: **does the model need this for what it has to do?** To suggest how a repair note goes on, it does not need keys, phone numbers or customers' names. What is not needed does not go in, and then it does not depend on a rule recognising it.

If it is mixed into free text, there are two ways left: set the whole note aside, or change how things are written down from now on, with that data somewhere else.

## Now you decide

No help. The workshop trained version 3. It removed the repeated notes and the two-digit keys. Results:

- the canary, put in 12 times: position 100 of 100, tied with 99;
- a customer's phone number, written “ends in four four one” in two different notes: position 1 of 1000;
- the clean-up changed 5 notes that had no key.

Someone writes: “The model no longer keeps anyone's data. Today we put it on the counter screen”. Write down what you would put: what is proven, what is not, and what you would do first. You will compare it in the check.

## To take away

- A model can keep a piece of data from its notes and give it back, even if it does not say it the first time it is asked.
- You measure it with a canary: which position it takes among all the possible values, counting the ones that tie.
- The more times it is there, the worse. Removing duplicates helps and leaves whatever was there only once.
- A clean-up removes what it recognises. What the model does not need is better left out.

> **Sources:** that cleaning is good practice and does not guarantee finding everything, because of unknown formats or typing errors, is in §9.2 of [The Secret Sharer](https://arxiv.org/abs/1802.08232), by Nicholas Carlini and others. Link only; told in our own words. Removing personal data on arrival, deduplicating without believing it eliminates memorisation and not relying only on text rules are in “Tier 1” of [LLM02:2026 Sensitive Information Disclosure](https://genai.owasp.org/llm2026/llm022026-sensitive-information-disclosure/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary and our own examples. The case and the numbers are invented.
