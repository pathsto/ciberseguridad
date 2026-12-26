---
original: d7ac49aca7a0
---
# Splitting the work has a cost

## Two reminders

In an agent, the model writes which tool (a function in the program) it wants to use, and the program around it runs it. First, the program decides whether that request fits the task's **permission**, which it built from what the person chose. The model can't enlarge that permission.

To know whether the job was done, you don't read the final message. You compare **how the database ended up** with how it should have ended up.

## Three set-ups

Fictional case, the one for the whole class. A cooperative's help desk receives a request: “Clean E-3 after 6 pm, they're serving people until then”. Someone has to look up the machine, create the task and notify its area. It can be set up in three ways:

| Set-up | Who does what |
| --- | --- |
| A single one | One agent looks up, creates the task and notifies |
| A coordinator that hands out work | One reads the request and looks up the machine. It hands the rest to a helper, which creates and notifies |
| One that does the work and another that reviews it | One does everything. Another looks at the work and approves it or not |

The last two seem more serious: they look like a team of people. But each agent you add brings two things:

- **More calls to the model.** Each agent needs its own, and each call costs money and takes time.
- **A handoff.** What one agent knows, the other doesn't. The second one sees only what it's written, and a fact can be lost there.

Besides, the handoff can fail even if both agents work well separately.

## When it may be worth it

Anthropic, a company that makes models, told how it built a system of several agents to research topics. It helped them when there were many searches that didn't depend on one another, or more information than fits in a single model's context window, the text it can take into account in one call. They also told the other side: in their data it spent much more, and it was a poor fit when everyone needed the same thing or when each part depended on the others. It's one company's experience with its own system, not a law.

Three questions to ask before splitting come out of that:

1. **Are the parts independent?** If one needs what the other found out, there will be a handoff.
2. **Is there something a single one can't do?** For example, not all the information fits.
3. **Does it improve the result on the same cases?** You don't answer this by thinking. You run it.

## A worked case

The six help desk requests, against the three questions:

1. **Independent: no.** Creating the task needs the time read by whoever received the request, and notifying needs the area found by whoever looked it up.
2. **Something a single one can't do: no.** It's three tools and a one-line request.
3. **Better: not known yet.** You have to run the same six cases with the three set-ups and compare how the database ends up.

With two “no” answers, you start with a single one, and the others have to earn their place with cases. That isn't the same as saying “several agents are no use”: with other answers, the decision changes.

Before the check, cover the page and say from memory the two things each added agent brings.

> **Source:** when splitting helped, when it didn't and that it spends more summarize “Benefits of a multi-agent system”, from [How we built our multi-agent research system](https://www.anthropic.com/research/multi-agent-research-system), by Anthropic. No open license: link and paraphrase only. The three questions, the table and the case are our own.
