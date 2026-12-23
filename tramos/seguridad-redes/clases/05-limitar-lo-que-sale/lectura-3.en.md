---
original: 534c6a74ae9f
---
# What the list leaves unsolved

## Asking for a name is also sending something

A DNS query leaves the network with a text inside: the name being asked for. A program can put a piece of data there, split across many queries. That’s why DNS is limited like any other way out.

There are several paths, and each one is stopped in a different place. This table is for the kite workshop, with the router and the proxy from reading 1:

| Path | Where it goes out | What stops it |
| --- | --- | --- |
| Plain DNS, to an outside server | UDP 53 or TCP 53 | the router: it only lets you reach the workshop’s DNS server |
| DNS encrypted with TLS | TCP 853 | the router, through its policy |
| DNS inside HTTPS | 443, like any page | directly, the router; through the proxy, the list of names |
| Plain DNS, **to the workshop’s server** | allowed | none of the above |

The last row is the one people forget. The workshop’s server receives the question and, if it doesn’t know the answer, goes outside to get it. The owner of the name that was asked for receives it all the same, through an intermediary. Choosing the server doesn’t limit **what** is asked. What you gain is a single place to log the queries and set a limit.

Here there’s a limit worth having. The one that looks up the address of `api.modelo.example` is the proxy, not the `agente` host. That host needs a single name, the proxy’s. So the workshop’s server can answer it **only for internal names** and not ask outside on its behalf.

## An allowed destination is still a way out

The workshop allows `correo.barriletes.example` (mail). With that account the agent sends quotes to whoever writes to it, so it can also send the customer list to whoever asks for it. To the proxy the two messages are the same: same name, same port, encrypted content. It may notice that one weighs much more. It can’t know why.

The list answers **where**. It doesn’t answer **what**, or **with what permission**. That’s limited elsewhere:

- **What there is to send.** If the customer list isn’t within that host’s reach, it doesn’t leave from there.
- **What the account can do.** One that reads messages and saves drafts can’t send. Someone else does the sending.
- **Who confirms.** A person looks at the recipient and the text, in full, before it goes out.
- **How much and when.** A size cap, or an alert if something uploads a lot at an odd hour. It alerts; it doesn’t always arrive in time, and small things go unnoticed.

An agent that reads other people’s text, reaches private data and can communicate with the outside brings together the three conditions of the *lethal trifecta*. Limiting destinations shrinks the third. It doesn’t remove it as long as there’s one left through which something can be sent.

## What a log can say

With the list in place, rejections are logged. A rejection proves that something **tried** to get out and couldn’t that way. It doesn’t say who wanted it: it may be a deceptive message or a badly configured program. And having no rejections doesn’t prove the list is right: a task that isn’t due yet may be missing, or there may be a line too many.

That’s why the test has both parts: requests that **have to go through** and requests that **have to fail**. An empty list rejects everything dangerous, and it’s useless.

## To decide without help

Fictional case. A wicker basket workshop has a host where an agent reads messages. The router only lets it reach the proxy and the workshop’s DNS server. The proxy allows the model and `planillas.example`, a service where anyone can open an account and share spreadsheets. The workshop keeps its orders there. Someone says: “the agent only reaches our spreadsheet service, so the data doesn’t leave the workshop.”

Before the check, write which control is worth looking at first and why the list can’t solve it. The reading doesn’t answer it.

## Takeaways

- A filter that only looks at what comes in doesn’t stop what starts inside. What goes out is dropped by default too.
- The proxy decides by name and port. The router forces you to use it.
- The list comes from the tasks. The log helps make it precise and doesn’t grant permission.
- An address changes and is shared. That’s why it cuts off what’s necessary and lets through what isn’t.
- Data can leave through an allowed destination. That’s limited by what the host reaches, the account’s permissions and a confirmation.

> **Source:** the ports of encrypted DNS, limiting which servers are asked and passing data inside queries, from §§4.2.1, 4.2.2 and 4.2.4 of NIST’s [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf). That whoever receives the `CONNECT` request is the one that connects, from §9.3.6 of [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). Both are only linked. The least privilege for the account, a person’s confirmation and the three conditions, from [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), by the OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/); changes: paraphrase. That the workshop’s server should answer only for internal names, the cases and the tables are our own.
