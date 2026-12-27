---
original: bd65888092cf
---
# Closing by destination and by content

To compare with your table: written backwards, the filter sees other letters and lets it through. Whoever receives it turns it around and reads it.

## Two different limits

Go back to the three questions. Every answer that is “the model chose it” is something that can be taken out of its hands:

| | What the program does | Example |
| --- | --- | --- |
| **By destination** | It sets who it goes to, using something the outside text can't change | It replies to whoever sent the email being dealt with, whatever the model says |
| **By permitted content** | It only sends values it knows: a list, an order number that exists | The delivery company gets the address and the day. The “notes” the model added don't go |

With a fixed destination, any text can still travel. With closed content and a free destination, someone receives something that wasn't for them. That's why both are looked at.

In links and images, destination and content go together in the address. The firmest option is for the program to build it from known parts: its own site, a page from the list and a number that exists. If the model wrote it, it's compared **as a whole** with the ones the program could build. Looking at how it starts doesn't work: `https://editorial.example.imagenes.example/` starts with `https://editorial.example` and goes to another computer. And an address on your own site with something added at the end carries what was added.

## An error message talks too

A program that fails usually says what it received: “customer 555-0142 doesn't exist”. If that notice goes to another company, to a public screen or to whoever wrote, it repeats what the model sent. To fix the problem, it's usually enough to know which part failed and a case number. The full detail is kept inside.

## What OWASP says

The agent security guide proposes treating what the model writes as a request from a client you don't trust, and checking it in a fixed order, outside the model. One of the steps is called **Destination**. It asks that the model's text shouldn't trigger requests on its own, as happens with images. Also, that tools should only reach approved destinations and that what the recipient isn't allowed to receive shouldn't travel. In the practice you'll read the six steps.

A network control does another part. Network security and monitoring 5 limits which destinations a machine reaches. If the destination is allowed, that control lets it through and doesn't ask what travels or who chose it.

## What can't be closed completely

An agent that deals with people has to be able to answer. If the text of the reply is free, it can carry anything the model has seen. Two options are left, and both cost something:

- **Don't let the model see it.** It can't write what it never received. Which task needed that data?
- **Have someone else look before it's sent.** Who, how many times a day and with what data in front of them?

A closed list leaves something too. If the model chooses between four values, the choice itself can say something. It's much less than free text, and it isn't zero.

And you always look at two columns: what no longer gets out and the legitimate content that still does.

## To take with you

- A way out is any point where what the model wrote reaches another computer or another person, whatever it's called.
- Ask who receives it, who chose that destination and who chose what travels.
- A filter that looks for the data finds one way of writing it. A limit by destination and by content doesn't need to recognize it.
- Say which way out stays open, and why.

> **Source:** the steps and what “Destination” asks for are adapted from “Output Validation Pipeline”, in the [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The table and the examples are our own.
