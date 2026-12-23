---
original: 47229d125236
---
# Permissions and risks: what access does the task require? (7 min)

**Fictional workshop.** Today an address was changed with authorization. The correct list arrives after the delivery round has left, and there is a printout from yesterday. Inés started this note: “Before leaving I would check the printed address against today's authorized change because ___”. Complete it in the check.

## From the request to the permission

To assess a task, write down who does it, what information it needs, at what moment and what actions it is allowed to take. Distinguish the request from the authorization: the first describes the desired result; the second, what can be done even if nobody asked for it.

**Fictional workshop.** Inés wants an on-screen summary of the messages in an orders folder. Her artificial intelligence assistant is authorized to read that folder and to send email. Its profile does not mention other actions.

An email could contain instructions that the assistant mistakes for a request from Inés. This is called **indirect prompt injection**: the request arrives inside the material being processed. You do not need to test it. Record the connection as an asset: who authorized it, what it can read, what actions it can execute and which ones require confirmation. Do not attribute permissions to it that are not listed.

> **Source:** adapted from [LLM03:2026 Excessive Agency](https://genai.owasp.org/llm2026/llm032026-excessive-agency/), by OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: partial adaptation and simplification of scenario 1 for the workshop; our own questions. © 2025 OWASP Foundation, Inc., with no warranty of service or accuracy.

## From the permission to the risk

**Fictional case.** Inés uses the same password for the email and for an account whose list of passwords was exposed. Let's sort out the problem before choosing a measure.

| Concept | In the case |
|---|---|
| Asset: what we want to protect | The email account. |
| Threat: something that could cause harm | Someone gets in without permission and sends fake notices. |
| Vulnerability: a weakness that makes it easier | Reusing the exposed password. |
| Control: a measure to reduce the risk | Use a password exclusive to that account and require a second proof of identity (second factor). |

In *Your Security Plan*, the Electronic Frontier Foundation (EFF) calls **risk** the likelihood that a threat materializes, and treats the consequences separately. In this class we follow NIST: to assess risk, combine that likelihood with the impact. Do not make up percentages. Write down separately what would change if the account could authorize orders instead of only receiving newsletters.

> **Source:** adapted from [Your Security Plan](https://ssd.eff.org/module/your-security-plan), by Electronic Frontier Foundation, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary of the definition of risk to compare it with NIST's.

> **Source:** adapted from [An Introduction to Information Security, SP 800-12 Rev. 1](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-12r1.pdf), Michael Nieles, Kelley Dempsey and Victoria Yan Pillitteri, NIST, [public domain in the U.S.](https://www.nist.gov/open/license#techpubs). Changes: summary of risk concepts for the fictional workshop. Republished courtesy of the National Institute of Standards and Technology.

> **Source:** adapted from [Create and maintain strong passwords](https://securityinabox.org/en/passwords/passwords/), by Security-in-a-Box, Front Line Defenders, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: the recommendations on exclusive passwords and second factor were combined in a fictional example.
