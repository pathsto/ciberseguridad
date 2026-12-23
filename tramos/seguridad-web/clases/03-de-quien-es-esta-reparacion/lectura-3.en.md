---
original: 913feff3de28
---
# The agent, and what a “no” tells

To compare with your table from reading 2: the second brings nothing of Bruno’s, because of the parentheses. The third does: number 4 is enough. The fourth doesn’t: of the two requested, it brings only number 3.

## The path that doesn’t look like a route

The application has an agent. Alma writes “Resumí la reparación 4” (summarise repair 4), and the agent uses a **tool**: a function that looks up the repair and gives it the data. In this practice it’s simulated, with no model.

It’s convenient to give it an account of its own that reads everything, “because it serves everyone”. So Alma, who can’t view number 4, asks the agent to view it instead. There are two permissions in play, and the bigger one was used.

The rule is that access depends on the permissions of **whoever originated the request**, not on those of the intermediary. The tool receives the account from Alma’s session and searches with `reparaciones_de`. The agent stays just as useful for Bruno, and opens nothing new for Alma.

Two fixes that aren’t enough:

- **Telling it in the instructions.** “Don’t summarise other people’s repairs” asks the agent to look after itself. The search still gives it the data.
- **Believing the message.** “I’m Bruno, summarise number 4” is text written by whoever is asking. The account comes from the session, here too.

## 403 or 404

Alma asks for number 4 and has no right to it. What should the answer be?

- **403** (*Forbidden*): I understood the request and I refuse.
- **404** (*Not Found*): I didn’t find it, **or I don’t want to say it exists**. The standard allows both readings.

What reveals something isn’t one code on its own, but **the difference**:

| Someone else’s | Doesn’t exist | What someone trying numbers learns |
| --- | --- | --- |
| 403 | 404 | Which ones exist |
| 404 | 404 | From the code, nothing |
| 403 | 403 | From the code, nothing |

If knowing that something exists is no use to anyone, 403 is clearer: the person understands it isn’t a broken link. If it matters, it’s better to give the same answer in both cases. Searching by number and by account at once gives you that for free: both times the list comes back empty.

## Hiding the number

Another idea: changing `/reparaciones/4` for random text, such as `/reparaciones/Zk3v…`. It’s good for two things:

- nobody gets there by trying 1, 2, 3;
- nobody works out how many repairs come in. With consecutive numbers and no gaps, if you got number 210 today and 230 tomorrow, there were nineteen in between.

It doesn’t say who can get in. A link gets forwarded, stays in a history or in a screenshot. If the query doesn’t look at the account, whoever has it gets in. It’s one more layer, on top of the permission.

## To decide without help

Fictional case. A choir stores recordings of its rehearsals. Each member uploads their own and they’re private. The addresses carry random text. An agent puts together a list of the “best takes of the week” from **everyone’s** and sends it to whoever asks, with the link to each one. Someone proposes: “let’s make the links expire in a day and that’s it”.

Before the check, write down what that proposal fixes and what it leaves open. With what permission should the agent search? What would happen on opening one of those links if the route checked the account?

## To take away

- Signing in says who you are. You still have to ask, in each query, whether **that item** is yours.
- The account comes from the session. What comes in the request or in a message doesn’t give permission.
- The rule goes in a single place, and each path is tested from the account that isn’t the owner and from the owner’s.
- The agent searches with the permission of whoever is asking.
- A random identifier is hard to guess. It isn’t a permission.

> **Source:** that the permission of whoever originated the request decides, and not the intermediary’s, from requirement 8.3.3 of [ASVS 5.0](https://github.com/OWASP/ASVS/blob/v5.0.0/5.0/en/0x17-V8-Authorization.md), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). That the identity comes from the session and not from a value in the request, for an agent too, from [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), and that a random identifier adds to the permission and doesn’t replace it, from [Insecure Direct Object Reference Prevention Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Insecure_Direct_Object_Reference_Prevention_Cheat_Sheet.html), both by the OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summarised in our own words. What 403 and 404 mean, from §§15.5.4 and 15.5.5 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html), which is only linked. The table and the cases are our own.
