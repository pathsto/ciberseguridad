---
original: 841df50a5a7a
---
# What you take out before showing it

## The model is data too (10 min)

Your project gets published. If it describes a system that exists, it also tells people where it could fail. NIST's guide to controls asks for a system's security plan to be protected from people who should not see it. The same idea applies to your model.

**The simplest thing is for the system not to exist.** You have three options, from the one that needs the least care to the one that needs the most:

1. **A fictional system.** You invent all of it, or use the one this class prepares.
2. **A disposable one.** You built it to practice, it holds nobody's data and you are going to delete it.
3. **A real one, transformed.** You need permission from whoever is responsible for it, and you have to remove or change what follows.

Ask two questions about every line, every drawing and every photo:

- **Does it let someone work out which system or which person I am talking about?** Names, phone numbers, address, the shop's brand, a photo of the front, a detail only that place has.
- **Does it save work for someone who wants to get in?** Usernames, passwords, internal internet addresses, program versions, where the key is, what time nobody is there, a fault that is still open.

**Worked example · fictional case.** The model of an ice cream shop that exists says:

| Line | Question | What I do |
|---|---|---|
| “F4: name, phone number and order” | Neither: it names kinds of data, not data | Stays |
| “E2 Rosario, manager of the evening shift” | Points to a person | “E2 Manager” |
| “The only ice cream shop on the pedestrian street” | Points to the place | “A shop that takes orders” |
| “The till program, version 4.2” | Saves work | “The till program” |
| “Branch 2, possible: the storeroom is left open on Mondays” | Both, if someone recognizes the place | The owner is told. It does not go out while it is still open |

### Changing the name is not enough

One detail on its own may say nothing. Three together do: “sells ice cream”, “is on the pedestrian street” and “opens on Monday nights” may leave a single place. Readers can also combine them with things they already know. So, at the end, read the whole version and ask: **would someone from the neighborhood recognize it?** If in doubt, change the type of business or use a fictional system.

Look at **the file** too. A photo of your drawing can show what was on the table, and sometimes it stores the place where it was taken. The file name or a document's earlier versions can say what you deleted. The safest thing is to make a clean copy in a new file.

And look at **who is publishing**. Your name next to “my aunt's shop” can point to the place. Do not say how you are connected to the system.

**Keep two versions.** The full one stays with you and with whoever is responsible for the system. The one you show, with its list of records, is also the one you paste into your assistant if you validate the project with it. Changing details in order to show it does not change the conclusions: if removing a line breaks a thread, put an equivalent invented one in its place. Say that some details were changed, without saying what they were.

What is published cannot always be undone: someone may have kept a copy. The review comes first.

**Decide with no help. Fictional case.** Nadia made the model of her aunt's clothing repair shop, which exists. Her aunt gave her permission to publish it. These are six parts:

1. “E2 Employee: logs in to the program with username and password”.
2. “The password is written on a piece of paper, under the cash register”.
3. “The shop is opposite the only school in town”.
4. “F3: name, phone number and garment”.
5. A photo of the diagram, taken on the counter. The list of jobs can be seen to one side.
6. “There is no record of who can delete a job”.

For each one, write whether it stays, is changed or is removed, and why. Note whether there is anything to do before publishing. Keep the sheet: the check comes back to this case.

> **Sources:** that the security plan is protected from people who should not see it comes from [SP 800-53 Rev. 5](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-53r5.pdf), control PL-2, item e, by NIST, not subject to copyright in the US. It talks about organizations' security plans; carrying it over to a threat model is ours. That several pieces of data that do not identify anyone on their own can do so together, or with others from outside, is adapted from [De-Identification of Personal Information](https://nvlpubs.nist.gov/nistpubs/ir/2015/NIST.IR.8053.pdf), NISTIR 8053 (2015), section 3.4, by Simson L. Garfinkel, a NIST work, not subject to copyright in the US. That the model should be stored so that those who need it can see it, from [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), section “Review and Validation”, by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). That a photo can store where it was taken, from [Why Metadata Matters](https://ssd.eff.org/module/why-metadata-matters), by EFF, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, plus our own two questions, three options, split into two versions and cases.
