---
original: 8530c6cbb27d
---
# From what gets done to what is needed

## Start at the end

When making an inventory, the first thing that comes to mind is to walk around the place and write down what you see: computers, a printer, a router. That list is useful, but it leaves out what is not in sight: a program that runs at another company, a piece of data, a person who is the only one who knows how to do something.

In this class we start from the other end. Three words:

- **Service:** something the organization does for someone and that is noticed when it is missing. “Delivering the orders” is a service. “Having internet” is not: it is something used to deliver.
- **Dependency:** what a service needs to get all the way to the end. It can be a system, a piece of data, a supplier, a person or an agent.
- **Agent:** a program that uses an AI model and does things on its own, such as answering a message.

The Cybersecurity Framework from NIST, a public agency of the United States, points the same way: it calls assets the data, hardware, software, facilities, services and people that let the organization achieve what it is after. People are on the list. Agents do not appear under that name: we add them here.

## A worked case

Fictional case. A laundry washes linen for three hotels at night and returns it in the morning. This is what is known:

1. Each hotel enters its order on a web page before 18:00. The page runs on another company’s computers.
2. At night, a program reads the orders on that page, works out the route and sends it to the phone of Omar, who does the deliveries.
3. There are two washing machines. With only one, the work finishes later: the last hotel gets its linen after midday.
4. Omar knows the usual route by heart.

The service is **returning the clean linen**. We ask “what does this need?” and, with each answer, once more: “and what does that need?”.

- Returning the linen → washing machines, Omar, knowing what belongs to whom.
- Knowing what belongs to whom → the orders.
- The orders → the page → the company where it runs.

Read the arrow as “needs”. The company where the page runs only turns up at the third step, and nobody would see it by walking around the premises.

## What happens if it is missing

For each dependency, imagine it is not there today. There are three answers:

- **It stops:** nobody can get to the end.
- **It continues in part:** some people get there and others do not, or they get there late or with more work.
- **It continues as usual:** nobody notices the difference that day.

| If this is missing today… | Returning the linen… | Line |
| --- | --- | --- |
| One washing machine | Continues in part: the last hotel gets it late | 3 |
| The program, at night | Continues in part: Omar knows the usual route, not a different one | 2 and 4 |
| The program, once Omar has left | Continues as usual: he already has the route on his phone | 2 |
| The page, at 17:00 | Hotels that had not entered their order cannot do so; for the others, line 1 does not say whether there is a copy | 1 |

Compare the two rows about the program. The same thing is missing and the answer changes: **the time of day matters**.

> **Source:** the definition of asset is summarized from [The NIST Cybersecurity Framework (CSF) 2.0](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.pdf), category ID.AM, page 18, by NIST, [public domain in the U.S.](https://www.nist.gov/open/license#techpubs). Changes: summary. The case, the three answers and the way of asking are our own.
