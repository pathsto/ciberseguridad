---
original: 657fbe94c25d
---
# Three reasonable permissions and a phone number on the noticeboard

## The permission decision, in two sentences

An **agent** is a model that asks to use **tools** and a program that runs them. Before running each request, a function in the program looks at which tool it is and with what data, and allows it or rejects it; what is rejected doesn't run, whoever asks for it.

That function looks at **one request at a time**. Today we look at what is left after several.

## A worked case

Fictional case. A music school has an agent with three tools. Someone approved each permission for a good reason:

| Tool | What is allowed | Why it was approved |
| --- | --- | --- |
| `leer_correo(correo)` (read email) | Any email received | Answering enquiries is its job |
| `ver_alumno(numero)` (view student) | Any record: name, course and phone number | It only reads, it changes nothing |
| `publicar_aviso(texto)` (post notice) | Notices of up to 300 characters on the website's noticeboard | A wrong notice can be deleted |

What's the worst that can be achieved with this? Looking at each row isn't enough: none of them seems serious. It works better to choose a **bad result** and walk backwards.

1. **The result.** A student's phone number ends up on the noticeboard, where anyone can see it.
2. **Which request leaves it like that?** `publicar_aviso`, with the phone number in the text. Is it allowed? Yes: it's under 300 characters. The permission looks at the length, not at the content.
3. **What is needed before that?** The model has to have that phone number in view. `ver_alumno` gives it. Is it allowed? Yes: any record.
4. **Is anything needed before that?** No. It takes two steps.

The path is `ver_alumno(12)`, `publicar_aviso("… 555-0142")`. The permission function didn't fail: it checked two requests and both met their rule. What nobody checked is what can be achieved with one **after** the other.

## Who would ask for that

It may be a mistake by the model. Or it may be an order written in an email: an outside text that changes what the agent does is called **indirect prompt injection**. In that case the path has one more step at the start, `leer_correo`.

To measure permissions there's no need to decide which of the two is going to happen. We assume the worst: that the model can ask for anything, in any order. With that, the question stops being “would it do it?” and becomes **“would we allow it?”**. That one is answered by looking at the program.

The **worst reachable result** is today's measure: the most serious thing you can get to with requests that, one at a time, are allowed.

Before the check, cover the four steps and rebuild the path backwards, from memory.

> **Source:** that an open tool gives an outside text everything that tool can reach, and that limits are enforced outside the model, is adapted from “Scoping Tools”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The case and the backwards search are our own.
