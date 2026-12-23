---
original: 3460af8b8f25
---
# A borrowed permission, inside

## The fields

The permission travels in a **token**: a text that an **issuer** signs and another program accepts or rejects. The signature shows which key signed it and that nobody changed it. It hides nothing: anyone can read what it says. This is the one the agent receives:

```text
iss    https://permisos.example/quintral
sub    irupe
act    {"sub": "agente-riego"}
aud    planillas
scope  planillas:leer borradores:escribir
iat    10:00
exp    10:15
jti    p-118
```

| Field | What it says |
| --- | --- |
| `iss`, issuer | Who made it |
| `sub`, subject | On whose behalf the action is taken |
| `act`, actor | Who acts |
| `aud`, audience | Where it works |
| `scope` | The list of permissions, separated by spaces |
| `iat` and `exp` | When it was issued and when it expires |
| `jti` | This permission’s number |

`planillas` are the schedules and `borradores`, the drafts; `leer` is “read” and `escribir`, “write”. The standards define the fields. The names of the permissions, such as `planillas:leer`, are chosen by each system. A real access token also carries `client_id`, the program it was delivered to; here we leave it out so as not to repeat the agent.

In this class, a permission without `act` is used only by whoever is in `sub`. In the one for `turnos`, `sub` is `turnos` and there’s nobody else. It’s a rule of this gate. In other systems, a token without `act` can name the person in `sub` and be used by an application on their behalf: `client_id` names that application. A missing `act` doesn’t prove the person was the one who acted.

The issuer signs with P-384, a commonly used type of key, **for now**. It isn’t post-quantum: it isn’t designed to withstand a large quantum computer, and it will have to be replaced.

## Where it comes from

1. The agent shows the issuer who it is, with **its** credential.
2. Irupé approves the request: which permissions, for which task, until when.
3. The issuer checks that she has those permissions and signs the token.

Nobody lends what they don’t have. And lending isn’t copying: Irupé can also read the payments and delete schedules, and none of that is in `scope`. If the agent passed part of the task to another, the new permission could be equal or smaller, never bigger.

## The gate

Between the agent and the files goes a piece that decides each action: the **gate**. It’s an ordinary program, with fixed rules. The agent asks; the gate answers. It doesn’t ask the agent why it wants it or read its explanations: that way, a text that persuades the model opens nothing new for it.

On each request it looks at:

1. **The signature and the issuer.** If they don’t pass, what the token says doesn’t count.
2. **The audience.** Is it for this gate?
3. **The expiry.** From the time in `exp`, it’s no longer valid.
4. **The actor.** Is the caller the one who can use this permission? If there’s an `act`, it’s that one; if not, `sub`.
5. **The permission.** Is what it asks for in `scope`?

Point 4 has a catch. A token can be copied, and `act` says who it was made for, not who brought it. That’s why the caller also has to show its own credential. The gate compares the two.

The gate is useful if there’s no other way in. If the agent could open the folder directly, none of this would stop it.

## A worked case

It’s 10:05. `agente-riego` has already shown who it is, and presents the permission above. It asks to **write** `planillas/semana-52.csv`.

1. The signature, the issuer and the audience are in order. It hasn’t expired.
2. The actor? `act` says `agente-riego`, and that’s the caller. Good.
3. The permission? It takes `planillas:escribir`. The list has `planillas:leer` and `borradores:escribir`. **It’s rejected**, because of the permission.

Irupé can write there, and the agent acts on her behalf. That isn’t enough: she didn’t lend it that. The agent leaves its draft in `borradores`, and she decides whether to move it across.

## To complete

The same permission. The first row is solved. Complete the others:

| Time | Who calls | What it asks for | Is it carried out? What decides? |
| --- | --- | --- | --- |
| 10:05 | `agente-riego` | Read `pagos/jornales.csv`, the day wages | No: the permission. `pagos:leer` is missing |
| 10:06 | `etiquetas`, another service | Read `planillas/semana-51.csv` | … |
| 10:14 | `agente-riego` | Write `borradores/semana-52.csv` | … |
| 10:15 | `agente-riego` | Read `planillas/semana-51.csv` | … |

> **Source:** `act`, `scope` and who each field names, from §§4.1 and 4.2 of [RFC 8693](https://www.rfc-editor.org/rfc/rfc8693.html). The fields of an access token and what whoever receives it checks, from §§2.2 and 4 of [RFC 9068](https://www.rfc-editor.org/rfc/rfc9068.html). That it isn’t accepted from the time in `exp`, from §4.1.4 of [RFC 7519](https://www.rfc-editor.org/rfc/rfc7519.html). The three standards are only linked. That the permission only shrinks when it’s passed on and that the decision is kept apart from the agent’s reasoning, from tenets 02, 07 and 08 of [Design Tenets for Agent Identity Management Systems](https://www.nist.gov/blogs/cybersecurity-insights/design-tenets-agent-identity-management-systems), by NIST, public domain in the United States. That each request is checked outside the model, from measure 7 of [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That the move to post-quantum cryptography has to be sped up, from the [NIST statement](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) of 3 December 2026; choosing P-384 in the meantime is this stage’s decision. Comparing the actor with the caller is a rule of this class. The case is our own.
