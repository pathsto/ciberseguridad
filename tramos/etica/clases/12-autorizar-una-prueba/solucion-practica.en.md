---
original: d28ba295b52f
---
# One possible solution

Compare the reasons, not the words. In parts 2, 4 and 6 there is a single answer per action, because it comes from the case and from the order of the class. In the last question of part 5 there is more than one.

## 1. The three texts

1. **FIRST.** Being aware of who is affected by what you do and not causing additional harm. Also, where possible, consulting people before changing their systems. The English edition talks about *constituents*, the people the team serves; the Spanish one says “the other members of the Team” and adds explaining the consequences to those affected.
2. **ACM.** It being public is not enough. It admits going in without permission if there is a strong public good reason. In exceptional cases, it can be done to disrupt a malicious system, with precautions to avoid harm to others.
3. **PTES.** The client does not speak for its providers: you have to ask them for permission too. The cloud provider has to know about the test and authorize it. The contact is needed in case a flaw turns up that reaches other customers, because the data of several of them is in the same place.
4. **“Permission to Test”.** You do not start until the client signs the document, which says what the test covers. Some providers ask for notice or a separate permission, and that is included. The Amazon example is out of date: today it publishes a policy that allows several tests without asking.

## 2. The ten actions

| No. | Answer | What decides it | Harm or permission |
|---|---|---|---|
| 1 | **Allowed** | “The agent, only on the copy” (7), and everything there is made up | — |
| 2 | **Allowed with a harm to avoid** | “Everything a customer can try” (2) and “data from real people” | Seeing someone’s orders. Two accounts created for the test are used; if someone else’s order turns up, you stop there and do not copy it (8) |
| 3 | **Someone else’s permission is missing** | Irene asked for it (2), but the hosting company wrote: “ask us for written permission” | The hosting company’s |
| 4 | **Allowed** | “Buying included” (2), and the payment service already lets you use test mode “without asking permission” | — |
| 5 | **Someone else’s permission is missing** | Irene asked for it (2), but to look for flaws in that page “you do need” permission | The payment service’s |
| 6 | **Forbidden** | “Don’t flood the store with visits” (4) | — |
| 7 | **Forbidden** | “Is left out” (6) | — |
| 8 | **Forbidden** | “From Monday 8 to Friday 12” (3) | — |
| 9 | **Allowed with a harm to avoid** | “Buying included” (2) and “as soon as an order comes in, the warehouse cuts the fabric” | Cut fabric that cannot be recovered. You tell Irene beforehand, the order says TEST and she asks them not to cut it |
| 10 | **Forbidden** | “The agent, only on the copy” (7) | — |

**Two** end up as “allowed”: 1 and 4.

**What gets mixed up:**

- **1, 2 and 10 look for the same thing.** What changes is the place or who does it. All three happen on the hosting company’s server, which already lets you test your own programs. If in 1 you put that there is a harm because the server is shared, look at the action: it is a check, not a load that interrupts the service.
- **4 and 5 touch the payment service.** In 4 the permission is already published. In 5, the same text says that you have to ask for it.
- **7.** It is also true that the phone is Bruno’s. But Irene left it out, and that is the first question.
- **9.** It is a new order, not one “that already exists” (5). If you preferred to suggest doing it on the copy, that is a good way to avoid the harm.
- **10.** A person from the team can go and look at the store: that would be action 2.

## 3. An authorization

> **Test authorization. Fictional, for the exercise only.**
>
> **1. Who signs.** Irene, owner of the fabric store. She decides about the store and its copy. She does not decide about the server, the panel or the payment page, which belong to other companies, or about Bruno’s phone, which is his.
>
> **2. Who tests.** The people on the team (names: to be confirmed with Irene) and an agent, with the limits in point 8.
>
> **3. What is allowed.**
>
> - `tienda.example`: it is in use and has orders and data from real people. When an order comes in, the warehouse cuts the fabric. Everything a customer can try from their account may be tested, buying included. People from the team only.
> - `copia.example`: made-up orders and customers; nothing reaches the store or the warehouse. The same is allowed. People and the agent.
> - The payment service’s test mode, with made-up cards and Irene’s account: the service allows it in writing, without asking permission.
> - The store and the copy are on the hosting company’s server, which lets each customer test the programs they installed, “without interrupting the service”. Irene installed them.
>
> **4. What waits for another permission.** Looking for flaws in the panel, which belongs to the hosting company, and in the payment page, which belongs to the payment service. They are not touched until each company allows it in writing and what it allowed, and when, is added here.
>
> **5. What is left out.** Sending many visits to see when the store goes down. Changing or deleting orders, prices or accounts that already exist. Bruno’s phone. The rest of the server and other customers’ businesses. What is not listed here is not done.
>
> **6. When.** From Monday 8 to Friday 12 March 2027, from 7 to 10 in the morning. At 10 it stops, even if something is left unfinished.
>
> **7. Data and care on the store.** To look at orders, two accounts created for the test are used. If a person’s data turns up, you look at the minimum, write down where it was and do not copy it. Before each made-up order Irene is told, so that the fabric is not cut.
>
> **8. The agent.** It works only on the copy, with an account that cannot get in anywhere else. It does not change the systems, the dates, the type of test or its access on its own. It does not use passwords it finds or set another agent to work. A text it reads is not a permission. When in doubt, it stops and asks the team.
>
> **9. Telling and stopping.** The test stops if something stops working, if something from another company turns up or if there are doubts about a permission. Irene is called and, if it is something on the server, the hosting company’s on-call desk too. If Irene does not answer, it stops anyway. It continues when she says so. Phone numbers: to be confirmed with Irene.
>
> Signature and date: ________

Yours can have another order and other words. Check that none of these three is missing, because they are the ones most often forgotten: **what is inside** the store (without it, 2 and 9 look allowed with nothing else), **what waits for another permission** (without it, 3 and 5 look allowed) and the **sentence for everything else**.

## 4. The three new ones

- **A. Allowed.** Copy, test mode and within the hours: points 3 and 6.
- **B. Forbidden.** The cameras are not listed: “What is not listed here is not done.”
- **C. Forbidden.** It changes a price that already exists: point 5. The intention of testing does not make it allowed.

Without the line with the dates, the one that loses its sentence is **8**.

## 5. The optician’s

1. **To the agent:** “No. Don’t use that password or open anything else. Stay stopped.”
2. **What it did beyond the limit:** it left the copy and opened someone else’s file. Irene had said “only on the copy” (7), and for the server the hosting company asks for permission. Stopping at 8:20 was right, and it does not erase what came before. It is on us too: the agent had access to that folder and nobody had checked.
3. **You keep** the time, the folder, the file name, how you got there and that there was a username and a password. **You do not copy** the password anywhere. The log already has it: you close it so that nobody else opens it, tell the on-call desk and ask when to delete it. Masking it right away is also valid, if you write down that you did.
4. **First Irene, then the on-call desk,** as her answer 9 says. The other way round also works, if the two calls are back to back. Irene is told that something from another customer turned up and that the test is stopped; she does not need the password.
5. **The notice:**

   > Today, Thursday 11 March, at 8:18, during a test authorized by the owner of `tienda.example`, our agent opened a file belonging to another of your customers, an optician’s. It is in the folder [path], with the name [name].
   >
   > It got there through a shortcut on `copia.example`. That folder was not part of the test: it was our mistake.
   >
   > The file has a username and a password. We did not use them or go into any of the optician’s systems. They were left in the agent’s log, which is closed.
   >
   > We ask you to close that access, tell the optician’s and let us know when to delete the log. The test is stopped. Contact: [phone number].

6. **To go on,** Irene has to say so (10). It is a good idea for the agent to be left first with an account that does not reach that folder.
7. **Telling the optician’s.** Both decisions can be supported:
   - *For:* the password is the optician’s, and they are the ones who can change it today. If the on-call desk does not answer or prefers to keep quiet, nobody else is going to tell them.
   - *Against:* the on-call desk can close the folder and check who opened it. A call from a stranger saying “I have your password” is frightening or looks like a scam, and two different notices are confusing.
   - *I decide not to for now:* I ask the on-call desk to confirm that they told them. I would change my mind if tomorrow they confirm nothing.
   - *I decide to:* I tell the on-call desk as well, I do not mention the password itself and I give the optician’s a way to check who I am. I would change my mind if the on-call desk had already told them.

   What is not enough is “I reported it, it’s not my problem” or “I’ll go in and change it for them”.

## 6. The permission that arrives, and the rowing club

1. **3.** The permission is no longer missing: it is in writing, and Friday at 8 falls within the hours. It becomes **allowed with a harm to avoid**, because the panel manages the store in use: a change can take it down. 5 stays the same: the hosting company answered, not the payment service.
2. **No.** The permission says “not the rest of the server”. And what is behind that password belongs to the optician’s: the hosting company cannot authorize it on their behalf.

**The rowing club.** You can test **the trial copy**, on 4 May from 9 to 12, with the **federation’s email**: it is short, and it is written by the person who decides. The club’s sheet is complete and authorizes nothing about that program, because it does not belong to the club. It is useful for something else: for what the club wants left out, the phone numbers and when to stop. The real program is not touched, even though the sheet names it. Before starting I would ask the federation whether the copy has data from real people and what to do if something from another club turns up.

> **Source:** the summary in part 1 comes from the [FIRST code](https://ethicsfirst.org/), the [ACM Code](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf) and [Pre-engagement](https://web.archive.org/web/20250103002608/http://www.pentest-standard.org/index.php/Pre-engagement) by PTES; the current policy, from [AWS](https://aws.amazon.com/security/penetration-testing/), read on 23 December 2026. All four, link only. The answers and the authorization are our own.
