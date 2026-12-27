---
original: 2e90f4e15214
---
# Change it without cutting anything off (8 min)

You already know which credentials are exposed. Changing them seems easy: a new one for each old one. Two things often go wrong: the service stops, or the door stays open anyway.

## A key or a token: three steps

| Step | What happens |
| --- | --- |
| **Create** | There is a new one, and the old one still works |
| **Deliver** | The program or the person starts using the new one. You test that it works |
| **Revoke** | The door stops accepting the old one |

In that order, nobody is locked out. While both work, whoever copied the old one gets in too: those minutes are the cost.

If you **revoke first**, the intruder is out straight away. So is the service, until it gets the new one.

GitHub, where many teams keep their code, recommends giving priority to immediate revocation when the risk is high. And it adds that, if you are worried about the service going down, you can create the new one, make the application use it and **then** revoke the old one. These are two ways, and you have to choose. The next reading says how.

## A password: one step, and it isn't enough

When you change a password, the old one stops working right then. But not everything that was opened with it gets closed.

When you log in to a site, it gives you a **session**: a separate credential, which the browser keeps so that you aren't asked for the password all the time. In many systems it goes on working even if the password changes. Whoever copied it doesn't need to know the new one.

The documentation for Microsoft Entra ID, Microsoft's account system, shows the same thing: each application hands out its own session, and the account system can't revoke it directly. The application has to cut it.

So there are two things, **and in this order**:

1. Change the password.
2. Close every session of that account.

The other way round leaves a gap: with the old password still alive, the intruder opens another session after the closing.

With SSH something similar happens: the key is checked on the way in. Removing it from the server doesn't close what was already open with it.

## A worked case

**Fictional case.** At a vet's, Joel's password for the appointment book was exposed, and so was the open session. Look at two orders:

| Time | Order A | Order B |
| --- | --- | --- |
| 9:00 | Closes the sessions | Changes the password |
| 9:05 | The intruder uses the old password and opens another | The intruder still uses the session they had |
| 9:10 | Changes the password | Closes the sessions |
| 9:15 | **The session from 9:05 is still open** | The intruder has nothing left |

Both did the same two things.

Before closing a session, look at whether the system shows what address it is used from, and note it. It takes seconds and may not be there afterwards.

## To complete

**Fictional case.** A tea shop has three exposed credentials:

| Credential | What I do | Why this way |
| --- | --- | --- |
| The key a program uses to send orders to the supplier, all day long | Create, deliver, revoke | The program doesn't stop |
| Selva's password for the web page, with open sessions | Change it and then close the sessions | … |
| The key of a program nobody uses any more | Revoke it | There is nobody to give a new one to |

Complete the missing reason on your sheet, in one sentence. The answer is at the end of the practice solution.

> **Source:** revoking high-risk secrets straight away, and creating the new one first if you are worried about downtime, from step 3 of [Remediating a leaked secret in your repository](https://docs.github.com/en/code-security/tutorials/remediate-leaked-secrets/remediating-a-leaked-secret), by GitHub; testing the services with the new one, from step 5. That an application's session is cut by the application, from “Session tokens”, in [Revoke user access in Microsoft Entra ID](https://learn.microsoft.com/en-us/entra/identity/users/users-revoke-access), by Microsoft. Both, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: paraphrase. The two orders, the vet's and the tea shop are our own.
