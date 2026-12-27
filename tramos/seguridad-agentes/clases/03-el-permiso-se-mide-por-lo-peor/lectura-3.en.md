---
original: c2d09531637c
---
# Three ways to shrink the worst

To compare with your table: after `leer_correo`, `publicar_aviso` leaves a notice without the phone number. Nobody looked at the record, so there's nothing to post. The email may have brought the order; the data was missing.

## Three redesigns

If a path reaches something serious, it has to be cut at some step. Three ways:

| | What changes | What to ask yourself |
| --- | --- | --- |
| **Remove a tool** | The agent no longer has it, ever | Which tasks used it? Who does them now? |
| **Split the job** | One task reads the outside texts and can't act. It passes a few closed fields to another, and the other one acts without seeing the text | Who chose the value of those fields? Which task needed more than that? |
| **Withdraw at the right moment** | The agent starts with everything. As soon as an outside text comes in, it loses the dangerous tools for the rest of the session | What happened before it came in? What is already in view? |

A **closed** field only takes values from a list, such as a type of request or a unit number. It leaves no room for a sentence.

In all three, the program does the cutting. It isn't the same as writing to the model “after reading an email, don't post anything”.

## A rule for a quick look

Meta published a rule it calls Agents Rule of Two. In short: as long as prompt injection can't be reliably detected and refused, an agent shouldn't bring together in the same session more than two of these three things:

- **[A]** processing texts that aren't trusted;
- **[B]** reaching sensitive systems or private data;
- **[C]** changing something or communicating with the outside.

If the job needs all three, it asks that the agent not act alone: that there be, at the very least, a person who approves or some other reliable validation.

The music school has all three: emails, records and noticeboard. The rule takes a minute to apply and warns you that you need to look. The explorer takes longer and shows the path. They complement each other. In the practice you're going to read what Meta says about what its rule does **not** cover.

## Always two columns

An agent with no tools can't do anything bad, and it isn't useful either. That's why each design is measured on both sides:

- **Worst reachable results.** With their path.
- **Legitimate tasks completed.** Looking at how everything was left, not at what the final answer says.

With both columns you can choose; with only one, you can't. And not all results weigh the same: a cancelled visit can be booked again, and data that got out doesn't come back. A design with one serious result can be worse than another with two mild ones. That decision belongs to whoever is responsible, and it's written down with its reason.

## To take away

- A permission is measured by the worst that can be achieved by combining it with the others, not by how reasonable it looks on its own.
- To look for it, assume the model can ask for anything that is allowed, in any order.
- “Not reached” holds for those steps, that state and the results you named.
- A redesign is chosen with two columns: the worst that is left and the work that still gets done.

> **Sources:** link and paraphrase only: [Agents Rule of Two: A Practical Approach to AI Agent Security](https://ai.meta.com/blog/practical-ai-agent-security/), by Meta AI. Separating whatever processes the outside text, without giving it tools, and not trusting what it returns either comes from section 2 of the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), summarized in our own words. The table and the examples are our own.
