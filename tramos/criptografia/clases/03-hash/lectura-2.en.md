---
original: c1fc0059f180
---
# Two tasks that look like the same one (8 min)

If hashes have a fixed length and there’s no end to the possible files, there must be different files with the same hash. Two like that are called a **collision**. A hash isn’t useful because collisions don’t exist, but because nobody can find them in a reasonable time.

To see how much it costs to find them we’re going to truncate the hash: out of the 64 digits we keep the first 6. This is an **insecure demonstration**, made so you can count on your own machine. It’s not used to protect anything.

Each hexadecimal digit has 16 possible values, that is, 4 bits. Six digits are 24 bits:

```text
16 x 16 x 16 x 16 x 16 x 16 = 2^24 = 16,777,216 possible hashes
```

## Task 1: match a given one

A template already exists and you want **another one** that gives the same truncated hash. You try texts one by one. Each attempt has 1 chance in 16,777,216 of succeeding, so on average it takes about **16.8 million** attempts. Sometimes it’s far fewer and sometimes far more: it’s like waiting for one number on a die with 16,777,216 faces.

Finding a second file that matches a given one is called finding a **second preimage**.

## Task 2: any pair

Now there’s no template to start from. **Any two texts** that match each other will do. It looks just as hard, and it isn’t.

Think of it with birthdays. In a class of 30 people, the probability that someone was born on 16 September is about 7.9%. The probability that two of them share a birthday, whichever it is, is around 70%. In the first case you compare each person with one date. In the second, each person with all the others.

The same happens with hashes. Attempt number 5,000 is compared with the 4,999 before it. Adding them all up, by that point you’ve compared about 12.5 million pairs, with only 5,000 computations.

The formula that sums this up is: on average, **1.25 times the square root of the number of possible hashes**. Here, the root of 16,777,216 is 4,096, and 1.25 x 4,096 gives about **5,100** attempts. The other task takes more than 3,000 times that.

> **Source:** formula adapted from [Birthday attack](https://en.wikipedia.org/wiki/Birthday_attack), Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). The example of the class of 30 people and the value 1.25 come from the same article. Changes: shortening, comparison with pairs and application to 24 bits.

## Complete the 4-digit case yourself

Someone truncates the hash to 4 hexadecimal digits, 16 bits. There are 65,536 possible hashes, and the square root of that number is 256.

- Matching a given hash takes, on average, about ______ attempts.
- Finding any pair takes about ______ attempts.
- If one digit is added, the first task is multiplied by 16 and the second by ______, because ______.

Write it down before going on. You’ll use it in the check.

## What changes with the full hash

With all 256 bits, the easy task takes on the order of 2^128 attempts. At a billion per second, that’s about 10^22 years. Nobody gets there by trying.

What can happen is that someone finds a shorter way than trying, and with **MD5**, an algorithm from 1992, it did happen. A technical document from 2011, RFC 6151, gathers the results: collisions were already being found in seconds with an ordinary computer, and it says MD5 isn’t acceptable where collision resistance is required, as in digital signatures. By contrast, for finding a file from a hash, the best attack it cites still took around 2^123 attempts.

The difference matters when **the same person prepares both files**. They can manufacture a pair, show you the good file so you approve it and deliver the other one later, with the same hash. Your list, well kept, would say `OK`.

The fact that the other task was still expensive in 2011 isn’t permission to choose MD5 today. For a new list, use full SHA-256.

> **Reference only:** [RFC 6151](https://www.rfc-editor.org/rfc/rfc6151.html), §§2, 2.1 and 2.2, S. Turner and L. Chen. Paraphrase; the example of the two files is ours.
