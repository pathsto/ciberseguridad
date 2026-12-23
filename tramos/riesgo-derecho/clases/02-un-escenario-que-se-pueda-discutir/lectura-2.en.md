---
original: a4082bc1fcec
---
# A range that says where it comes from

## How many times and how many hours (8 min)

Class 3 of Introduction to security orders risks with words: high, medium or low likelihood, and “uncertain” when there are not enough indicators. Here you put numbers on what you know and leave what you do not know in plain sight.

For each scenario you write down two things: **how many times a year** it happens and **how many hours of work** it costs each time. Each one has a minimum, a maximum and its source. A NIST guide reports that, for some specialists, a range is more helpful than a single number and probably more accurate.

**Worked example · fictional case.** At a plant nursery, the automatic watering switches itself off. Every case is written down:

| | Year 1 | Year 2 | Year 3 |
|---|---|---|---|
| Times | 2 | 5 | 3 |

Going back to watering by hand took between 3 and 10 hours each time.

1. **Times a year:** from 2 to 5. They are the year with the fewest and the year with the most.
2. **Hours each time:** from 3 to 10. They are the cheapest time and the most expensive one.
3. **Hours a year:** minimum times minimum and maximum times maximum. From 2 × 3 = **6** to 5 × 10 = **50**.
4. **Source:** the nursery’s record, three full years.

The range tells you what was seen. It does not promise that next year will fall inside it: three years is not much.

## Where a number can come from

- **From your own record.** The smallest and the largest, as at the nursery. If you only have a few months, you can scale up to a year the month with the fewest and the month with the most. It is wide on purpose: it assumes twelve months like the quietest one, or twelve like the worst. The range comes out wide, and that is fine: you know little.
- **From similar organizations.** First count among how many and over how long. Eight nurseries recorded 12 cases in 3 years: that is 12 ÷ (8 × 3) = **0.5 a year** in each one, in other words, once every two years.
- **From an opinion.** It works if you say whose it is and what it is based on. “Between 20 and 60 hours, according to the manager, based on what the last move took.”
- **From nowhere.** Then there is no number. Write **no data** and which piece of data is missing.

## Zero cases is not zero risk

The nursery has not had a fire in three years. That lets you write “0 cases in 3 years”. It does not let you write “it happens 0 times a year at most”. Something that hardly ever happens may not show up in a short record. To set a maximum you need another source, for example how many similar nurseries have had one.

Nor is “0 cases recorded” the same as “nobody records it”. In the first case someone looked. In the second there is no data.

**Complete one reason.** Two months ago the nursery started using a program that answers enquiries. In the first month 1 answer had to be corrected; in the second, 4. Someone writes: “It makes 30 mistakes a year.” Finish on your sheet: “Instead of 30 I would write from … to …, because…”.

> **Sources:** NIST, [IR 8286A Rev. 1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf) (2025), page 50: why use ranges. Adapted from [A basic risk assessment and management method](https://www.ncsc.gov.uk/collection/risk-management/a-basic-risk-assessment-and-management-method), by the UK National Cyber Security Centre, steps 6 and 7: look at similar organizations and do not give a certainty you do not have. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Changes: summary, the rules for building the range and the cases.
