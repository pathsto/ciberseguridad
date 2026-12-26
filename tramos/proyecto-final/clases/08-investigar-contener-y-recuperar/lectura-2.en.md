---
original: 32f21ac593dc
---
# Several explanations, and what contradicts each one

## Look for what doesn’t fit

The first explanation that comes up has an advantage: everything you find afterwards seems to prove it right. If you think “they got in with Marta’s password”, every line with that account adds to it. But that line would be there just the same if it had been Marta herself.

What helps is to ask, for each explanation, **what would have to be there if it were true** and **which line couldn’t be there**. With three explanations written before you search, it’s harder to fall in love with one.

Each one ends in one of these ways:

- **Stands:** what you expected is there and nothing contradicts it. That doesn’t mean it’s proven.
- **Contradicted:** there is something that can’t be true together with it.
- **Cannot be decided:** what would separate it from another one isn’t in the evidence.

The third isn’t a failure. Investigation guides accept it as a result, and it says what is missing: asking someone, requesting a log from another company, waiting.

## Proven, contradicted, unsupported

Something similar happens with other people’s sentences, and it’s worth separating two things that sound the same:

- “The logs don’t show them downloading the list”: the sentence “they downloaded the list” is **unsupported**.
- “The logs show that the list didn’t exist yet at that time”: it’s **contradicted**.

In the first, evidence is missing. In the second, there is evidence against it. If you call the first one false, you’re stating something you didn’t see either.

## A worked example

Fictional case. At a community radio station, Friday’s programme was deleted. There is a log for the disk, one for people going into the studio and one for the program that tidies the files. The studio’s didn’t log between 20:00 and 23:00.

| Explanation | Expected to see | Against it | State |
| --- | --- | --- | --- |
| Someone deleted it by hand from the studio | A deletion made with a person’s account | The 21:10 deletion was made by the account `orden` (`disco.txt:52`) | contradicted |
| The tidying program deleted it, because the name looked like a test | A deletion by `orden` and a “test” notice in its log | Nothing. The notice is there (`orden.txt:17`) | stands |
| Someone changed the name on purpose so that the program would delete it | A change of name before 21:10 | Nothing. The change is there (`disco.txt:49`), and the log doesn’t say what for | cannot be decided |

Later, an assistant sums up: “The tidying program deleted the file. It was carelessness: nobody meant to lose it.” The first sentence is **proven**. The second is **unsupported**: no log shows the intention. It sounds just as sure as the other one, and it comes attached to it.

Look also at what wasn’t written: “someone went into the studio at 21:00”. That log wasn’t recording. Nobody being on the list doesn’t say the studio was empty.

> **Source:** for considering each possible explanation and accepting that sometimes no conclusion can be reached, read sections 3.3 and 3.4 of [SP 800-86](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-86.pdf), from NIST. Link only: the summary and the example are our own.
