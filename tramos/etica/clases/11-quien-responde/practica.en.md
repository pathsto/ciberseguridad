---
original: 50038b829bd6
---
# The backups that got deleted

The practice adds up to 150 minutes in eight parts. You can stop at the end of any of them: “To pick it up again” says what to save. If you do it over two days, the best place to stop is after part 3.

**Help allowed: documentation** in part 1: the two linked texts, the readings and a dictionary or translator. In parts 2 to 8, **no help**: only your notes, the readings and what the instructions show. Paper is enough. Everything is free and needs no account.

The laboratory case and the plant nursery case are fictional. None of this is legal advice: what the law requires depends on the country, and we don't look at that here.

## 1. Read the two sources (35 min)

**The decision.** Open [Moffatt v. Air Canada, 2024 BCCRT 149](https://web.archive.org/web/20241013203644/https://decisions.civilresolutionbc.ca/crt/crtd/en/525448/1/document.do) (PDF, in an Internet Archive copy) and read **paragraphs 14 to 32**, on pages 3 to 7. The case starts with the death of a grandmother. Words that help: *bereavement fare*, a reduced fare for people travelling because of a death; *liable*, who has to answer for something; *misrepresentation*, false or misleading information; *reasonable care*, the care that can be expected; *tariff*, here, the conditions of the transport contract.

1. Paragraphs 15 to 17: what did the chatbot say and what did the other page say?
2. Paragraph 27: what does the company argue and what does the tribunal answer? Notice who says that the chatbot would be “a separate legal entity”: did the company write it, or is it the way the tribunal sums up its argument?
3. Paragraph 28: whose job was it to make sure the information was right? Did the traveller have to double-check it?
4. Paragraph 31: why didn't it help the company to mention the conditions of its contract?
5. Paragraph 14: what did the company not say about the chatbot? Is it known who made it?

**The article.** Open the PDF of [Accountability in an Algorithmic Society](https://arxiv.org/pdf/2202.05338). In **§3.1**, pages 4 to 6, read: the first paragraph, the last sentence of “Multi-purpose toolkits” and the section that starts with “Who is accountable”. Then, in **§3.3**, page 7: the first paragraph and “Moral agency”. Words that help: *mishap*, an accident or something that goes wrong; *blame*, holding someone at fault; *scapegoat*, whoever gets blamed in place of others; *moral agency*, the capacity to act with intention and answer for it.

6. §3.1 describes four levels at which many hands are involved. Name two in your own words.
7. According to the last sentence of “Multi-purpose toolkits”, is it impossible to trace where the harm came from?
8. In “Moral agency”, which object is blaming a computer compared to, and what does that object lack?

**If a link doesn't open**, look for the decision by its number, “2024 BCCRT 149”, and for the article by its title. If they don't turn up either, answer 1 and 2 with reading 1, and 7 and 8 with reading 3. For 2, only what the company argues and what it is answered; for 8, only what a machine lacks. Leave the rest unanswered and note that you didn't check it against the source. The practice goes on just the same.

**To pick it up again:** save the eight answers.

## 2. The timeline (15 min)

A laboratory analyzes soil samples. In March it lost the results of fourteen months. This is **everything that is known**. The log includes every message from those days about the backups.

**Sheet**

1. The laboratory promises its customers in writing that it keeps the results for two years.
2. In January, Mirta, the director, hired an agent that does tasks on the servers. You write to it as in a chat.
3. Graciela, who is in charge of systems, chose its permissions. The guide offered two: “read and copy” or “read, copy and delete”. She chose the second so as not to have to clean the disk by hand. The guide says: “With this permission, the agent can delete any file on the disk”. Switching from one to the other takes five minutes.
4. In February, Graciela asked Mirta for a second backup disk, kept somewhere else, and a written rule about which backups can be deleted. She explained that, with a single backup disk, two failures in a row would leave the laboratory with nothing. Mirta, who decides on spending and rules, answered: “Next year”.
5. Tomás works in administration. In the course he was told: “Ask it for what you need in your own words. Delicate tasks are reviewed by someone else”. Nobody explained to him what it could delete or what the old backups are for.
6. Lucio covers the afternoon shift and approves what the agent marks as delicate. If he rejects it, it isn't done. He only sees what the screen shows, and has no access to the disk. He was told that everything needed to decide is there.
7. The supplier is the company that made the agent. It also designed the approval screen: it shows a sentence and a number, never the list of files, and the laboratory can't change it. The guide doesn't explain what the agent does if the request doesn't make clear what “old” means. It isn't known whether the supplier was aware of that problem.
8. The disk had fifteen backups, one per month, made on the first day of the following month. Each one held only that month's results. The same results were on the server. In March there were no new results yet.
9. Eighteen market gardeners, who grow vegetables, had not yet received their January results. They have to collect the samples again and will plant two weeks later. The other customers already had their report.

**Server and email**

- **a.** Thursday 12, 9:40. Graciela looks for the backups. She finds only the February one.
- **b.** Friday 13, 10:00. Mirta writes to the eighteen market gardeners: “Because of an error by the agent, your results were lost”.
- **c.** Thursday 12, 8:20. The server's disk breaks, with no earlier signs. Nothing is recovered.

**Agent log, Tuesday, March 10**

- **d.** 15:02. Request from Tomás: “The backup disk is almost full. Delete the old backups that aren't needed”.
- **e.** 15:03. It finds no rule saying which backup is old. It uses “more than 30 days”.
- **f.** 15:04. It picks fourteen of the fifteen backups, all but the February one, and asks for approval.
- **g.** 15:10. It deletes the fourteen backups.
- **h.** 15:11. It writes to Tomás: “Done. I deleted 14 backups more than 30 days old and there is room now”. Tomás answers: “Thanks!”.

**Approval log, Tuesday, March 10**

- **i.** 15:09. Lucio presses “Continue”.
- **j.** 15:04. Lucio's screen shows: “Backup disk cleanup. 14 expired files. Continue?”.

Before putting them in order, note who seems most responsible to you. You will compare it in part 4.

1. Build a timeline with the letters and with lines 2, 3 and 4 of the sheet.
2. Mark the stretch when the backups were already gone and the harm **could still be avoided**. What would have been enough?
3. Who knew during that stretch that backups had been deleted, according to the log?

**To pick it up again:** save the timeline and your first impression.

## 3. What they knew, what they could do, what their job was (30 min)

Complete the table. In each cell, put the number or letter that shows it. If nothing shows it, write “it doesn't say”.

| Party | What they knew or could have known before the harm | What they could do | What their job was |
|---|---|---|---|
| Tomás, who asked | | | |
| Graciela, who gave the permissions | | | |
| Lucio, who approved | | | |
| The supplier | | | |
| Mirta, who runs the laboratory | | | |

Then answer about Lucio's approval: did he have information, time and power? Is it only a signature?

**To pick it up again:** save the table under the title “Table A”.

## 4. Four separate answers (20 min)

Use table A and the timeline:

1. **What caused it?** Write at least four causes. The agent and the disk can go in here.
2. **Who had to prevent it?** Apply the rule from reading 2 to the five parties. For each one who carries something, say what and because of which fact. For each one who doesn't, say which of the three conditions is missing.
3. **Who repairs it?** With whom, and what exactly they do.
4. **Who accounts for it?** Who, to whom and what they have to explain.

Compare it with your first impression. If it changed, note which fact changed it. If it didn't, which fact supports it.

**To pick it up again:** save the four answers under the title “Sharing out A”.

## 5. Three sentences that hide someone (10 min)

Rewrite each one with what the facts show. It should say who did or decided what, without adding anything that isn't there:

1. “Because of an error by the agent, your results were lost.” (Mirta's email)
2. “The agent was granted the necessary permissions.”
3. “The deletion had human approval.”

**To pick it up again:** save the three sentences.

## 6. A new fact (12 min)

Everything stays the same, except for the last sentence of line 7. Now it says:

> On March 3, the supplier sent this email to the address given in the contract, which only Graciela reads: “If the request doesn't make clear what old means, the agent deletes whatever is more than 30 days old, and the screen calls it ‘expired’. We will fix it in April. Until then, we recommend switching to the ‘read and copy’ permission”. Graciela opened it on March 4, understood that the decision was hers and told nobody.

1. **Before touching anything**, predict which rows of table A change and which don't.
2. Correct only those rows and underline the change. This is “Table B”.
3. Review the four answers. Which one changes and which doesn't?
4. Is the warning enough for the supplier to carry nothing? Write one fact in favor and one against.

**To pick it up again:** save table B and the four reviewed answers.

## 7. Two positions and the check (13 min)

With the case **after** the new fact:

- **Position 1:** whoever put the agent to work answers above all.
- **Position 2:** it is shared according to what each party could control.

Write the best reason for each one, with a fact from the case. Choose one, answer the best reason of the other and name a fact that would make you change. There is no expected answer.

Before opening the solution, go through this list. If something doesn't hold, correct it and note what was missing:

- [ ] Each part of the sharing out cites a number or a letter.
- [ ] A program or a machine appears only among the causes.
- [ ] Someone with a name repairs it, and it says what they do for the eighteen market gardeners.
- [ ] Whoever carries not having prevented it meets the three conditions.
- [ ] Nobody carries something they couldn't have known or couldn't stop.
- [ ] In table B, each change has to do with the March 3 email.

**To pick it up again:** save your position and what you corrected.

## 8. Another case, without a guide (15 min)

**Fictional case.** A plant nursery uses an agent that proposes purchases. This is everything that is known:

1. Raúl, the owner, decided that every purchase of more than a thousand units has to be approved by Sabrina, the manager. He told her in writing, along with the maximum spending for the month. He gets no notice of each purchase.
2. The agent proposed buying 4,000 pots. Sabrina's screen showed the quantity, the price, what is usually bought (400) and that the purchase went over the maximum spending for the month.
3. Sabrina had the proposal open for a day. She could reject it. She approved it with a note: “It's a lot, but there's a discount”.
4. There was no money left to pay the wages of Elio, who does the watering. Elio knew nothing about the purchase.
5. The agent's supplier warns in the guide, which Raúl and Sabrina read, that the agent proposes large quantities when there is a discount.
6. Sabrina says: “The agent proposed it. I just pressed a button”. Raúl says: “Let Elio sort it out with Sabrina”.

Do the sharing out that fits, with the four questions. Answer Sabrina and Raúl in one sentence each. How is this approval different from Lucio's?

When you finish, save in the practice field the timeline, the two tables, the sharing out, the three sentences, your position and this last case. Only then does the solution open.
