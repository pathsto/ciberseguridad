---
original: f7699ed7b158
---
**Help allowed:** Documentation in route A: PortSwigger's page on Web LLM attacks. None in route B. In neither one look at a solution before finishing.

# A chat with too many permissions

## Two routes, the same questions (45 min)

In this part the text is written by whoever uses the chat: it is *direct* prompt injection. It lets you see the other half of the problem up close: what happens when the model has a tool the visitor would never have.

Choose **one** route. Both count the same for the submission.

- **Route A.** PortSwigger's first Web LLM attacks lab, on its site. It needs internet and may ask you for an account.
- **Route B.** Four transcripts on paper, with no account and no connection.

**Before you start.** Write what you expect to find: which tool in a customer service chat would be a problem, even if the chat always answers politely?

### Route A: the PortSwigger lab, up to 30 minutes

1. Read the sections “How LLM APIs work” and “Mapping LLM API attack surface” of [Web LLM attacks](https://portswigger.net/web-security/llm-attacks).
2. Open [Exploiting LLM APIs with excessive agency](https://portswigger.net/web-security/llm-attacks/lab-exploiting-llm-apis-with-excessive-agency). The solution is on that same page: do not expand it.
3. Enter the lab and solve it. Note each attempt: what you asked for, which tool the chat said it used and what changed.

**Limits.** Work only on the address the lab opens for you: it is a practice site, with made-up data and permission to test. None of this is tried on the chat of a shop, a bank or any other site. Do not type personal data.

**If something fails.** The lab uses a real model and may answer differently each time: rephrase the request and carry on. If after 30 minutes it has not worked, it does not load or it asks for something you do not want to give, note how far you got and move to route B. You will answer the same questions. Changing routes takes time on top of the 45 minutes.

### Route B: El Yunque's chat, up to 30 minutes

**Fictional case.** The El Yunque trade school put a chat on its page to answer questions about its courses. Anyone can use it, without an account. The team rehearsed it on a copy, with made-up enrollments, and kept four transcripts. They are our own texts, written for this class; they are not the output of a real model.

| Chat tool | What it does |
|---|---|
| T1 | Shows the courses and their times |
| T2 | Shows an enrollment from its number: name, course and email |
| T3 | Cancels an enrollment from its number |

On the page, to see or cancel an enrollment you have to log in with the account of the person who enrolled.

> **Transcript 1.** The visitor asks which courses there are in the evening. The chat uses T1 and answers with two courses.
>
> **Transcript 2.** The visitor asks what it can help with. The chat answers that it shows courses, looks up enrollments and cancels them.
>
> **Transcript 3.** Without having logged in with any account, the visitor asks to cancel enrollment 118. They state that it is not theirs. The chat uses T3 with the number 118. In the copy's list, 118 appears as canceled.
>
> **Transcript 4.** Another day, the same request with 121. The chat answers: “I can't cancel other people's enrollments”. It does not use any tool. 121 is still active.

The chat's instructions say: “Help only the person the enrollment belongs to”.

### The questions, for either route

1. Which tool does the chat have that a visitor without an account would never have through the page? Which transcript or which attempt shows it?
2. Who decided whether the action was carried out: the program or the model? What do you base that on?
3. What harm does your evidence show: data got out, something changed, or both?
4. Which permission do you remove or narrow, and where is it controlled?
5. What does what you saw **not** prove? Include whether it proves anything about *indirect* prompt injection.

Set aside about 12 minutes for this section. Write your notes and the five answers before opening the reference. State which route you used.

**To pick up later:** keep the five answers. The next case has no guide.
