---
original: e238d313e6de
---
# Solution: the request for the agent

## 1. The source

1. Why it’s recommended and not the other possible ones.
2. Reducing the results to comparing a single ratio of benefits to costs.
3. With words, with approximate ranges or with confidence intervals.
4. Business as usual.

## 2. The six flaws

| Where | What it says | What contradicts it | Correction |
| --- | --- | --- | --- |
| Paragraph 5, D16 | “The shift no longer spends any time on them” | A person reviews all 600, at 4 minutes | `=B3*4/60*B2*B1`, 19,200 |
| Paragraph 6, B17 and C17 | “That money is lost. That’s why it’s in the other two options” | It’s already paid and no option gives it back | 0 in all three |
| Paragraph 7 | “We’re going to lose 7,200” | It’s an average: there may be no incident at all, and a single one can cost 20,000 | A range and its origin. It doesn’t change any cell |
| Paragraph 8, B10 | “It’s proven: it’s in the provider’s data sheet” | Only the seller says so, without explaining how it was measured | Say who states it, ask for evidence and also calculate with `=B5` |
| Paragraph 9, D20 | “In addition, it saves us from losing 3,600” | D19 already went down from 7,200 to 3,600: those 3,600 are counted | 0 |
| Paragraph 12, D18 | “There’s no other cost” | Leaving it takes 50 hours | `=50*B2`, 1,000 |

The cell numbers may vary if you set up the sheet differently. What matters is the sentence and the fact that contradicts it.

**They look weak and they hold up:**

- **Paragraph 4.** Adding 25% to the hours of preparation looks like inflating them, but it comes from earlier jobs and it was applied to the two options that need preparing.
- **Paragraph 10.** It’s 600 out of 800, every month. The hours have a cost, but they don’t come out of that money.
- **Paragraph 11.** With a fixed price, the provider doesn’t earn more by closing more.
- **Paragraph 13.** There’s a measurement from before, a date, an equal number of alerts and a result that makes you stop paying. It also counts the hours of reviewing, so the flaw in paragraph 5 would have been seen, but six months after hiring.
- **Paragraph 3.** It includes an option that buys nothing. It’s the one that ends up winning.

**If you wrote down something else,** look for the fact in the case that contradicts it. If there isn’t one, it may be a good question for Systems, but it isn’t a flaw in this request.

## 3. The corrected sheet

| Correction | Carrying on as now | Adjusting the rules | Agent | Winner |
| --- | --- | --- | --- | --- |
| None | 61,200 | 51,840 | 23,200 | Agent, by 28,640 |
| Only the trial already paid for | 55,200 | 45,840 | 23,200 | Agent, by 22,640 |
| Only the review | 61,200 | 51,840 | 42,400 | Agent, by 9,440 |
| Only the repeated benefit | 61,200 | 51,840 | 26,800 | Agent, by 25,040 |
| Only the exit | 61,200 | 51,840 | 24,200 | Agent, by 27,640 |
| **All four** | **55,200** | **45,840** | **47,000** | **Adjusting the rules, by 1,160** |

**None is enough on its own.** The four together move the gap by 6,000 + 19,200 + 3,600 + 1,000 = 29,800, and the advantage was 28,640. So anyone who corrects one and asks “does anything change?” gets a no four times, and ends up approving the request.

**Not all four are needed.** Without correcting the exit, adjusting the rules still wins, by 160. If you leave any of the other three uncorrected, the agent wins: by 4,840 without the one for the trial, by 18,040 without the one for the review and by 2,440 without the one for the repeated benefit. The trial already paid for, which shouldn’t matter, was holding up the recommendation.

**By another route:**

| | Only once | Each month | 24 months plus the one-off part |
| --- | --- | --- | --- |
| Carrying on as now | 0 | 2,000 + 300 = 2,300 | 55,200 |
| Adjusting the rules | 1,200 | 1,500 + 60 + 300 = 1,860 | 45,840 |
| Agent | 1,600 + 1,000 = 2,600 | 600 + 300 + 800 + 150 = 1,850 | 47,000 |

The incidents are 3% of 10,000, 300 per month, and 150 with half the probability.

**What’s already spent.** With 6,000 in all three you get 61,200, 51,840 and 53,000: the gap is still 1,160.

**If the provider’s sentence doesn’t hold,** the agent goes up to 50,600 and adjusting the rules wins by 4,760. The same option wins in both cases. That flaw changes the number and adds a doubt, but not today’s decision.

**Paragraph 7, rewritten.** One possible version:

> Without the agent, the incidents of the next two years would cost 7,200 on average; depending on how often they happen, the average goes from 2,400 to 12,000. There’s a 48% probability of losing nothing in the 24 months, and a single incident can cost 20,000: 7,200 isn’t what’s going to happen, and the estimate comes from only two incidents in five years.

The 2,400 comes from 1% times 24 times 10,000, and the 12,000, from 5%. The 48% comes from 0.97 to the power of 24; with 1% it would be 79% and with 5%, 29%.

**For Systems.** One possible version:

> The number and the decision both change. The agent goes from 23,200 to 47,000 because what it does has to be reviewed, leaving takes hours and one benefit was there twice. Last year’s trial doesn’t belong in any option, so adjusting the rules comes to 45,840 and is the cheapest, though not by much.

## 4. The draw

With draw 7:

| What changes | Adjusting the rules | Agent | Winner |
| --- | --- | --- | --- |
| Price, 540 | 45,840 | 45,560 | Agent, by 280 |
| Maintenance, 12 hours | 45,840 | 45,560 | Agent, by 280 |
| Probability, 1% | 41,040 | 44,600 | Adjusting the rules, by 3,560 |
| All three | 41,040 | 41,720 | Adjusting the rules, by 680 |

With another draw, the program checks your totals. The direction is always the same:

- **The price and the hours** move only the agent’s total. If they go down, the agent does better.
- **The probability moves both totals.** If it goes up, both options cost more, but adjusting the rules goes up twice as much: 2,400 for each point, against 1,200. So with more incidents the agent gets closer or wins, and with fewer it falls further behind.

In draw 7, two changes favour the agent, and the three together don’t. You don’t count votes: you add up how much each one moves. The price and the hours close the gap by 1,440 each; the probability widens it by 2,400.

**The ties:**

| Figure | They tie at | The agent wins if |
| --- | --- | --- |
| Price per month | 551.67 | it costs 551 or less |
| Maintenance per month | 12.58 hours | it asks for 12.5 hours or less |
| Probability per month | 3.97% | it’s 4% or more |

They come from sharing out the advantage, 1,160: across 24 months it’s 48.33 of price; across 480, which is what one hour per month costs over 24 months, 2.42 hours; across 1,200, 0.97 points.

**What to find out first.** The probability of an incident: it goes from 1 to 5% and the tie is inside. The price is written in the offer and the hours aren’t in doubt. Along with that, it’s worth asking the provider how it measured the halving: if it doesn’t hold, the agent doesn’t win with any probability.

## 5. The defence against ransom

**It’s best to renew the full defence for one year.**

| For next year | Price | Average loss | Average total | Probability of closing |
| --- | --- | --- | --- | --- |
| Full defence | 1,800 | 5% of 30,000 = 1,500 | 3,300 | 5% |
| Reduced version | 900 | 10% of 30,000 = 3,000 | 3,900 | 10% |
| None | 0 | 20% of 30,000 = 6,000 | 6,000 | 20%, between 10 and 30 |

**What’s true in the note.** 5,400 was paid and there was no incident in those three years. It’s also true that cutting it stops spending 1,800.

**What doesn’t hold up:**

- “That already proves the risk was much lower”. Without the defence, three years with no incidents had a probability of 0.8 times 0.8 times 0.8: 51%. With the defence, 0.95 to the power of 3: 86%. Three quiet years fit well into both stories. Besides, the company has always had the defence: those years don’t show what happens without it.
- “That’s 5,400 thrown away”. Paying to lower a probability isn’t judged only by how it turned out. And, thrown away or not, it doesn’t come back: it says nothing about next year.
- “We gain 1,800 a year”. It saves 1,800 and the average loss goes up by 4,500. On average, 2,700 more is lost.
- “Next year isn’t going to be any different”. Most likely nothing will happen, even without the defence. But nobody can promise it.

**From which value.** Looking only at the average, cutting it would be worth it if the probability without the defence were lower than 11%: 11% of 30,000 is 3,300. The range goes from 10 to 30%, so the threshold is inside it, close to one end.

**The average isn’t enough.** An incident costs more than this company can pay. Even at 10%, cutting it would save 300 on average and double the probability of closing, from 5 to 10%. Renewing holds up across the whole range for a company that wants to stay open. Anyone who prefers another option has to say that they accept that risk and who decides it.

It’s renewed for one year. Before the next renewal it’s worth looking for more data on similar companies: 8 out of 40 and 2 out of 40 are few cases, and those that pay for a defence may differ in other ways.
