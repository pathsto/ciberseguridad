---
original: 9c0e9eac67ef
---
# A report that leads to a fix

A security **flaw**, or vulnerability, is a mistake in a program that someone can use to do harm: read what isn’t theirs, change it or cut it off. Finding one fixes nothing. It’s fixed by whoever can change the program, and for that they have to find out and understand.

## Who to tell

First, **whoever can fix it, and in private**: the vendor, or the person who maintains the program. The more people know about it before the fix, the more likely it is that someone will use it.

- Look for an address for flaws: a security page, an email like `security@` or a file called `security.txt` on their site.
- If there’s only a general contact, ask who to talk to. Don’t send the details to whoever answers.
- If there’s no way to reach them, you can turn to a **coordinator**: a team that isn’t the vendor, looks for whoever is responsible and helps both sides. INCIBE-CERT, in Spain, and CERT/CC, in the United States, do that work.

## A solved case

Fictional case. Abel sings in a choir and installed on his computer the program the choir uses to share sheet music. He entered three made-up singers. He found that someone who has been removed can still download the files with their old link.

First he wrote this:

> Your program leaks like a sieve. Anyone gets into everything, in every version. You have 48 hours. If you want to know how, let’s talk about a payment.

Whoever receives it can’t fix anything: they don’t know what happens, where or how to see it. Besides, “anyone”, “everything” and “every version” haven’t been checked. And asking for money to describe the flaw can look like a scam or, worse, like extortion.

Then he rewrote it:

> I found a flaw in version 3.1, installed on my computer with made-up singers.
>
> **What happens:** someone who has been removed can still download sheet music with their old link.
> **How to repeat it:** 1) create a singer; 2) copy her link to a piece; 3) remove her; 4) open the link without signing in. I expected an error and the file downloaded.
> **What I didn’t test:** other versions, or any choir’s installation.
> **In the meantime:** if the piece is deleted and uploaded again, the old link stops working. I tested that on my copy.
> **Contact:** abel@correo.example. Can you confirm you received this, and when we can talk about a date for making it known?

## What changed

| Part | What it’s for |
|---|---|
| Version and where it was tested | Repeating it on the same program |
| What happens and what was expected | Understanding why it’s a flaw |
| Steps, on a copy of your own | Seeing it for themselves, without touching anyone’s data |
| What wasn’t tested | Not promising too much or too little |
| A measure for the meantime, if you tested it | Letting people protect themselves before the fix |
| Contact and a question | Keeping the conversation going |

Asking for a reply or proposing a date **isn’t demanding something in return**. Demanding means setting a condition: “if you don’t pay, I won’t say how” or “if you don’t pay, I’ll publish it”.

Look at “what I didn’t test”. It doesn’t weaken the report. It tells the vendor where they have to look.

> **Source:** who to tell, what the first report carries and why not to demand payment: “Reporting Vulnerabilities”, in the [Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary and an example of our own. That describing the flaw and how it was found is what’s required: INCIBE-CERT’s [Vulnerability Disclosure Policy](https://www.incibe.es/en/incibe-cert/about-us/vulnerability-disclosure-policy), link only. None of this is legal advice.
