---
original: 7ea262041a50
---
# Short, and possible to withdraw

To compare with your table from reading 2: the second row isn’t carried out, because of the actor. The third is: at 10:14 it’s still valid. The fourth isn’t: at 10:15 it has already expired.

## One permission per task

Irupé’s permission lasts fifteen minutes and is enough for one draft. Tomorrow, for another task, another one is needed. Between one and the next, the agent keeps its **identity** and has **no permission**. This is called *zero standing privilege*: nothing granted permanently.

Something concrete is gained. If at night someone manages to take control of the agent, they find a credential that says who it is and no valid permission to use.

## Changing your mind halfway

It’s 10:10. Irupé sees something odd and withdraws the permission. When does it stop being valid?

The token doesn’t find out. It’s signed, and it says it expires at 10:15. The gate checks it without asking anyone, so at 10:11 it still looks good.

| | Short expiry | List of withdrawn permissions |
| --- | --- | --- |
| How it works | The gate compares the time | The gate looks for the `jti` in a list |
| When it cuts off | At the time written in the token | Once the gate sees the new list |
| What it needs | A clock set to the right time | Someone to maintain the list and the gate to look at it |
| What happens if it’s neglected | The permission expires anyway | The permission goes on until it expires |

They don’t compete. The list cuts off sooner; the expiry cuts off even if nobody does anything. And it helps the list: a `jti` that has already expired can be taken off it.

An alternative to the list is for the gate to ask the issuer on each request whether the permission is still valid. It also cuts off straight away, and adds one query per action.

## What withdrawing doesn’t undo

Withdrawing stops what’s **left** to do. What the agent has already read, it has read. What it has already written stays written. That’s why the log matters here too: it says what the agent managed to do before the cut-off, and what it tried afterwards.

The log goes where the agent can’t write. If it could change it, the log would be no use for knowing what it did.

## If the gate can’t decide

The list can’t be read, or the check breaks with an error. Is the request carried out or not? Rejecting it is called *failing closed*. The agent is stuck for a while, and it shows. If it were accepted, the control would disappear just when something is going wrong, and without anyone noticing.

## To decide without help

Fictional case. A sail factory uses an agent that adjusts measurements in the drawings. Each permission lasts eight hours, “so as not to interrupt”. The gate looks at no list. Someone proposes: “let’s add the list of withdrawn permissions and that’s it”. Another person says: “let’s cut the permission to twenty minutes and that’s it”.

Before the check, write what each proposal fixes and what it leaves open. What would you do if a permission is withdrawn after five minutes? And if nobody notices it has to be withdrawn?

## To take away

- A service acts on its own behalf. An agent acts on someone’s behalf: both names go in the permission and in the log.
- Lending a permission isn’t lending the account. What the task needs goes in it, for one audience and for a while.
- A gate with fixed rules decides, not the agent. It looks at the signature, the audience, the expiry, who calls and which permission it asks for.
- The expiry cuts off by itself, at its time. To cut off sooner, the gate has to find out.

> **Source:** that an agent keeps no permissions when it isn’t working, and that the permission is short, for one audience and can be withdrawn, from tenets 03 and 04 of [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), by NIST, public domain in the United States; that the log is kept out of the agent’s reach, from tenet 10. That withdrawing a token that can be checked on its own needs something between the issuer and whoever receives it, and that a short one limits the wait, from §3 of [RFC 7009](https://www.rfc-editor.org/rfc/rfc7009.html), which is only linked. Rejecting when the check fails, from [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP Cheat Sheets Series Team, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The table and the cases are our own.
