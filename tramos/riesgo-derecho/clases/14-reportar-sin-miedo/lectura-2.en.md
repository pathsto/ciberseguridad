---
original: a24db73c8dd2
---
# From judgement to condition

## What the report is written for

After an incident it is worth writing down what happened. In the teams that keep systems running, that text is called a *postmortem*. Google’s book on that work gives it three goals: that the event is documented, that its causes are understood, and that changes are made so that it does not happen again or does less harm. It also says that writing one is not a punishment, and that you do not “fix” people: you fix the systems and processes they work with.

A report that looks for someone to blame fails at all three. If the cause is “Julia is careless”, there is nothing to change, except Julia. And whoever reads it learns that it is better not to tell.

## Three kinds of sentences

- **Fact:** it has a time, a record or someone who saw it.
- **Judgement:** it gives an opinion about the person or guesses their intention. “Without thinking”, “only then”, “deigned to”, “confessed”.
- **Condition:** something about the place, the program or the rule that made the mistake easy, or made it bigger, and that **can be changed**.

Rewriting means keeping the facts, taking out the judgements and going to look for the conditions, which are almost never in the first report.

## A case to complete

Fictional case. A cooperative delivers vegetables to people’s homes. The report says:

> “Out of carelessness, Julia sent the cost prices to all 340 customers. She didn’t even look at who she was writing to. She only told us an hour later.”

Someone asked Julia and looked at the program. When you type “cust”, the program offers two lists, one below the other: “Customers” and “Customers – internal”. Julia chose the first one thinking it was the second. She spent that hour looking for a way to cancel the message, because nobody had told her that it cannot be done.

| In the report | What it is | In the new one |
| --- | --- | --- |
| “Out of carelessness” | Judgement | Goes out |
| “sent the cost prices to all 340 customers” | Fact | “A person in Deliveries sent the cost prices to all 340 customers” |
| “She didn’t even look at who she was writing to” | Judgement: nobody saw it, and she says otherwise | The condition comes in: “The two lists have almost the same name and appear together” |
| “She only told us an hour later” | A fact with a judgement stuck to it | ___ |

Complete the last row: which part stays, which word goes and which condition appears. You will answer it in the check.

## Two things to watch

**No fact is lost, not even the awkward ones.** The reader has to be able to see that the prices were sent, that there were 340 customers and that an hour went by. A kind report that hides the hour is no use. Before rewriting, number the facts; when you finish, look for them one by one.

**The name is almost never needed.** To understand what failed, the job is enough: “a person in Deliveries”. In a small team, perhaps everyone knows who it was. It still changes something: the report is no longer about her. The actions do carry names, because there they say who takes care of it.

## An action that can be checked

“Be more careful” cannot be checked, and it depends on nobody being tired. An action says **what changes, who does it, by when and how you can see that it was done**. A quick test: if someone is working in a hurry on Monday, does the change still help?

- “Julia will check twice”: it does not help if she forgets.
- “Omar renames the internal list ‘Team: cost prices’, before Friday”: it helps even if nobody remembers.

> **Source:** the goals of the report and the idea of fixing systems instead of people are summarized from [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/), by John Lunney and Sue Lueder, Google, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/) (link only). The three kinds of sentences, the case and the quick test are our own.
