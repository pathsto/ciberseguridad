---
original: a522f39bb429
---
# What the inputs cannot show

## The week when nothing went off

In week 15, the removals company (fictional case) measured 0.06 for the words and 0.03 for the lorries. All quiet. That week, several families stood on the pavement with a piano, waiting for a lorry it did not fit in.

The company had changed a rule: pianos go in the large one. The requests were the usual ones. The model gave the usual answers. What changed is which answer was right.

Changing the threshold does not help. If the requests are the same and only the right answer changes, **no calculation on the requests can see it**: the missing fact is not there.

## Cases with a known answer

What is missing is a **labelled sample**: some of the week's requests with the right answer written down by a person. It is the expensive fact. NIST reports that difficulty: once the model is in use, those labels tend to arrive late, cost a lot or not exist.

For it to be useful:

- **It is drawn at random.** If only the requests with complaints are reviewed, you do not know what happened with the rest, and the rate comes out inflated.
- **It is labelled without seeing the model's answer**, so as not to copy it.
- **It is labelled with today's rule.** Anyone using the old rule will say everything is fine.

The company draws 50 a week and wrote down its threshold beforehand: 7 failures. In week 15 there were 12: 24%, with an interval from 14.3% to 37.4%. Of those 12, 10 were pianos.

## What you do

| Step | When it helps |
| --- | --- |
| **Review** | First, unless the harm cannot wait: read the failures and look for what they have in common |
| **Roll back** to the previous version | If the previous one gets **those same** cases right |
| **Switch off**, all of it or a part | If no version works: a person decides, at least in the cases that fail |

The company tried the previous version with the same 50 requests: it failed on 13. It had learned the old rule too. Rolling back fixed nothing.

What it did was set aside every request that mentions a piano, so that a person chooses the lorry, and gather examples with the new rule to train again. The old requests are not enough: they teach the previous answer.

And it added a line to its procedure: **whoever changes a rule tells whoever maintains the model**. It is cheaper than finding out from the failures.

## What does not need to be kept

Monitoring calls for data, and it is easy to keep everything “just in case”. Look at what each measure uses:

- **The distance** uses how many times each word appears in the week. It does not use the whole request, or the name, or the phone number. With the rare words together in “others”, the surname someone wrote in the message is not kept either.
- **The sample** uses the text of 50 requests, until they are labelled and the failures understood. After that, the right answer and the one the model gave are enough.

The company needs the phone number to do the move. That does not make it necessary for monitoring the model.

## Now you decide

No help. The company put a new version to use, version 3. In its first week:

- the words give 0.08, with the threshold at 0.15;
- version 3 fails on 11 of 50 requests drawn at random, with the threshold at 7;
- version 2, with those same 50, fails on 3.

Someone writes: “The words raised no alert: the model is fine. Those 11 were bad luck”. Write down what you answer, what you do today and what you would look at next. You will compare it in the check.

## To take away

- A model nobody touched can get worse: what it receives changed, or which answer is right changed.
- Comparing words and categories with a baseline is cheap. It tells you something changed, not that the model is failing.
- The threshold is chosen with the first weeks and written down before looking at the last ones.
- Inputs that look the same do not prove that all is well. For that you need a random sample with known answers.
- Before rolling back, you try the previous version with the same cases.

> **Sources:** that no method looking only at the inputs can see a change that is only in the answers is in §3.6.1 of [Dive into Deep Learning](https://d2l.ai/chapter_linear-classification/environment-and-distribution-shift.html), by Aston Zhang and others, and that new labelled examples are needed, because the old ones teach the old rule, in §3.6.4. [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary without formulas and our own examples. The lack of known answers is in §3.2.1 of [NIST AI 800-4](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.800-4.pdf). Link only; told in our own words. The case, the numbers and the steps are our own.
