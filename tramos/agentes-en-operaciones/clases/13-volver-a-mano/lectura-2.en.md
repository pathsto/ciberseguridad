---
original: f006b4221d03
---
# Three thresholds, written beforehand

To compare with what you said at the end of reading 1: drawn at random, because otherwise whatever fails while looking normal is left out; and without seeing the answer, because otherwise the person stops being a separate comparison.

## Three levels

An agent isn’t just on or off. In this class, each task has a **level**:

| Level | What the agent does | Who decides |
| --- | --- | --- |
| **alone** (`solo`) | It answers, and its answer is applied | The agent |
| **proposes** (`propone`) | It answers, and nothing is applied until someone accepts it | A person, on each alert |
| **by hand** (`a mano`) | It answers on the side, and nobody uses that answer | A person, without it |

Changing level means changing what the program lets it do, not asking it to be more careful.

At “by hand” the agent keeps answering on the side. If it were switched off completely, there’d be no way to know whether it can be used again. The sample carries on at all three levels.

## Three thresholds

- **Take away** (`quitar`): from how many different ones it goes from “alone” to “proposes”.
- **Leave** (`dejar`): from how many it goes to “by hand”.
- **Return** (`volver`): what it has to show to **go up one step**. For example, two weeks in a row with up to 3 different ones.

Returning asks for more than not being bad: one good week can come out by luck. And it goes up one step at a time: from “by hand” to “proposes”, not straight to “alone”.

## Where to put the number

You choose between two mistakes. With a low threshold, it trips in weeks when nothing happened. With a high one, it lets a bad week through. A rough calculation, for a sample of 40:

| Warns from | If nothing changed and 1 in 20 come out different: some warning in eight weeks | If something broke and 1 in 4 come out different: it warns that same week |
| --- | --- | --- |
| 3 | 96% | almost always |
| 4 | 70% | almost always |
| 6 | 11% | 96% |
| 10 | less than 1% | 56% |

There’s no exact number. It depends on what each mistake costs. If what gets through can’t be undone, it’s better to warn too much and check. If each false warning takes a day from a team of two, they’ll end up ignoring it.

## Why beforehand

With the bad week in front of you, there’s always an explanation for waiting one more. Written beforehand, the threshold answers by itself: it tripped or it didn’t. If you later see that it was badly placed, you change it **for the weeks to come**, and note why.

## One to complete

Fictional case. At a steam railway station, an agent proposes the type of each warning. In the sample of 40, 2 usually come out different. Its thresholds: take away from 6, leave from 10, return with two weeks in a row of up to 2. It’s at “alone”. The weeks give 2, 7, 1, 3, 2, 1.

Complete in your notes: “At the close of the second week it goes to…, because…. After the third it stays at…, because…. It only goes back to… at the close of week…”.

> **Source:** giving more autonomy little by little, evaluating continuously and going back when it fails, adapted from “Progressive deployment”, in [Careful adoption of agentic AI services](https://web.archive.org/web/20261126112406/https://www.cyber.gov.au/business-government/secure-design/artificial-intelligence/careful-adoption-of-agentic-ai-services), by the Australian Signals Directorate and other agencies, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The three levels, the thresholds, the table and the case are our own. The calculation assumes that each alert in the sample comes out different separately, always with the same probability.
