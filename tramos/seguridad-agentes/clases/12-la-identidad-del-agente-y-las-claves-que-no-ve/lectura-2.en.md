---
original: a3a5136a80d7
---
# One credential for each door

## The same key at two doors

Back to the orchestra, a fictional case. Bea's key had been issued for the score archive. The program also took it to the fees service, and fees accepted it: it checked that the key existed and nothing more.

So whoever gets hold of the key at the archive, where papers are lent, can record charges in the other service.

A token is issued **for an audience**, the service it's meant for. Each service has to ask two questions:

1. Does this token exist, and is it still valid?
2. **Was it issued for me?**

Only the service receiving it can answer the second, each time it receives it.

## Passing the token along

MCP, a protocol for offering tools to an agent, has a name for this fault: ***token passthrough***. It's a server that accepts a token without checking that it was issued for it, and passes it unchanged to the next service. Its documentation forbids it, and gives two reasons that hold outside MCP too:

- **Controls get bypassed.** Limits and validations often depend on who the token is meant for.
- **The log stops being useful.** The service behind sees an identity that isn't that of whoever is talking to it.

The broker avoids both if it keeps **one credential per service**, issued in the agent's name:

| Service | Credential | In the name of |
| --- | --- | --- |
| scores | `t-81…` | orchestra-agent |
| fees | `t-c4…` | orchestra-agent |

If the scores one leaks, it gets someone into scores. Not into fees.

NIST's tenet 04 asks for something more: that permissions be **short-lived**, for one audience and easy to withdraw, instead of a fixed key that works forever. In today's lab the tokens don't expire, so as not to add another piece. In a real system, they have to expire.

## Errors talk too

The broker calls fees and something goes wrong. The service answers:

```text
fees: there is no musician 212 (token received: t-c4…)
```

If the broker passes that text to the model, the credential gets back into the conversation through the back door. And if it records it, it stays in the log.

The model gets an error of the broker's own, a short one: “doesn't exist”. Some detail is lost. The detail stays for whoever maintains the system, in a separate place and also without the credential.

## A case to complete

Nico asks the agent to lend score 90. The model asks for `prestar_partitura(numero=90)` (lend score). It's allowed, and the archive answers: `90 is already on loan (token received: t-81…)`. Complete this on your sheet:

```text
credential the broker adds:            ______
what the model reads:                  ______
the two names that go into the log:    ______ and ______
```

You'll compare it at the start of the next reading.

> **Sources:** the definition of token passthrough and its risks are summarized from “Token Passthrough”, in [Security Best Practices](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices), by Model Context Protocol, in English, link only. The point about short-lived permissions for one audience is adapted from tenet 04 of [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), by NIST, in English, public domain in the United States. Changes: summary in our own words. The cases and the tables are our own.
