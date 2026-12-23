---
original: 7e4829dea16c
---
# Simulate, and know what’s still unknown (9 min)

The radio station’s table had six rows. With twelve months and ten possible costs, there are too many combinations for a list by hand. You can draw them at random.

## How to simulate

**Simulating** is repeating a random draw many times and counting what came out. This way of doing it is called the **Monte Carlo method** (*Monte Carlo simulation*). For one year:

1. In each month, draw a number between 0 and 1. If it’s smaller than the probability, there was an incident.
2. If there was, draw how much it cost.
3. Add up the twelve months.

That gives **one** possible year. Repeated a thousand times, it gives a thousand years. You sort them and read the same four numbers.

They aren’t a thousand years of data. They’re a thousand years made up with the rules you set. If the probability is wrong, all thousand come out wrong.

You don’t always need to simulate, either. If there are few possible results, as at the radio station, the table is enough.

## A case to decide

**Fictional case.** A plant nursery estimates that each month there’s a 2% probability of an incident. Nobody kept a record, and they say it could be anywhere from 1 to 5%. The costs come from a list of ten, with an average of 10,000. The nursery accepts going over 20,000 in losses in 3 out of every 100 years, at most.

These are five real runs of a program, a thousand years each:

| Run | Probability per month | Years with no losses | Average | Years over 20,000 |
| --- | --- | --- | --- | --- |
| 1 | 2% | 780 | 2,086 | 20 |
| 2 | 2% | 786 | 2,394 | 24 |
| 3 | 2% | 773 | 2,407 | 23 |
| 4 | 1% | 879 | 1,120 | 11 |
| 5 | 5% | 550 | 5,056 | 51 |

What would you do before deciding whether the nursery is within what it accepts? Write it on your sheet, with your reason. It goes in the check.

## Three reasons why a number changes

- **Each year’s luck.** One year loses nothing and another loses 57,000. That’s the risk, and it’s what the distribution shows.
- **The draw.** Runs 1, 2 and 3 use the same data and don’t give the same result. With more simulated years, that difference shrinks.
- **What you don’t know.** Between 4 and 5, what changes is the probability someone estimated. That doesn’t shrink by simulating more. It shrinks by finding out.

## Check with a separate calculation

Two numbers come out without drawing, if the probability is the same every month:

- **Years with no losses:** nothing happening in a month has a probability of 0.98. In all twelve, 0.98 to the power of 12: 0.785. Out of a thousand years, about 785.
- **Average:** 12 times 0.02 times 10,000, 2,400.

The 2% runs have to be around those numbers. They won’t match exactly. If one is a long way off, look for a mistake in the sheet before blaming chance.

## Write it in two sentences

For the radio station in the first reading:

> “The most common thing is a year with no losses, 64 out of every 100; in 19 out of every 100 more than 30,000 is lost, and spread over many years the average is 12,000.
>
> It comes from a 20% probability per half-year and two possible costs estimated by the technical team; there’s no record of earlier years, and we don’t know whether an incident can cost more than 50,000.”

The first sentence says what can happen and how often. The second, where it comes from and what isn’t known. If the probability has a range, the first one carries it too.

## To take away

- An average can be right and not happen in any year.
- The 95th percentile isn’t the worst that can happen.
- Simulating more shrinks the difference between runs, not what you don’t know.
- Next to each number go its range, its origin and what’s still unknown.

> **Source:** that a simulation repeats the calculation with randomly drawn values to show a range of results, and that it isn’t always needed, comes from §2.3.2.4 of [NIST IR 8286A r1](https://nvlpubs.nist.gov/nistpubs/ir/2025/NIST.IR.8286Ar1.pdf), by NIST, public domain in the US. Changes: summary and translation. The nursery, the radio station, the three reasons and the way of writing it are our own. The five runs came from a program like the one in the practice, with the list 1,000, 1,000, 2,000, 2,000, 3,000, 4,000, 6,000, 9,000, 15,000 and 57,000.
