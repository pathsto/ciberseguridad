---
original: b3797d9569b6
---
**Help allowed:** no help. Use paper, a calculator and this class’s readings. In parts 1 and 3 you open pages. Write each answer before checking it.

# Eleven audits and ten sentences (146 min)

**Fictional case.** A network of community libraries has to buy two things: a security audit and a program to manage loans. In both, the seller knows more. You’re going to simulate what happens if the network does nothing about it, and then you’re going to ask for evidence.

You can stop at the end of part 2 and carry on another day. Save the table of rounds and your predictions.

## 1. The used cars (22 min)

Open section 12.6 of [The Economy 1.0, “Missing markets: Insurance and lemons”](https://books.core-econ.org/the-economy-v1/book/text/12.html#126-missing-markets-insurance-and-lemons). Read it from the start to the heading “Adverse selection in the insurance market”. Where it mentions other units, carry on.

Answer in your own words:

1. What does someone selling a car know that the buyer doesn’t? How much does the buyer offer, and where does that number come from?
2. Why does the car worth 9,000 drop out first? What changes the next day?
3. Write down one hidden attribute and one hidden action that the text mentions.
4. Go to the end of the section and do question 12.6 before looking at the answer. Why are all the cars sold in that case?

**If the page doesn’t open,** write that down and use this summary. Ten cars are worth 0, 1,000, 2,000 and so on up to 9,000. The buyer can’t tell them apart and offers the average value of the ones sold the day before: 4,500 on the first day. Each owner sells only if they’re paid **more** than half of what their car is worth. A hidden attribute is the health of someone buying medical insurance; a hidden action, an employee’s effort. In question 12.6 there are six cars worth 9,000 and four worth 0; the buyer knows that proportion and offers the average, and each owner accepts **from** half the value.

## 2. Eleven audits (26 min)

Eleven teams offer to audit the network. Each one knows how much it’s going to spend on doing its audit: 1,000, 1,100, 1,200 and so on, in steps of 100, up to 2,000. These are the rules:

1. To the network, each audit is worth 20% more than it costs to do.
2. The network can’t tell them apart. It knows which costs remain, but not whose is which.
3. In each round it offers a single price: the average value of the ones that remain.
4. Whoever would spend **more** than they’re offered drops out and doesn’t come back. Whoever would spend exactly that stays.
5. It repeats until there’s a round in which nobody leaves.

**Before calculating,** write down how many you think will remain and whether the best one will be there.

Fill in one row per round, including the last one, in which nobody leaves:

| Round | Costs that remain | Average cost | Offer (average × 1.2) | Who drops out |
| --- | --- | --- | --- | --- |
| 1 | 1,000 to 2,000 | | | |

Since the costs go in steps of 100 with no gaps, the average is half the sum of the lowest and the highest.

**Check:**

- at the last price, none of the remaining costs is higher than the offer;
- the ones that left plus the ones that remained add up to eleven;
- each one that dropped out would spend more than the offer in **their** round.

If something doesn’t match, see whether you recalculated the average after each withdrawal.

Then answer:

1. Add up what the audits that left were worth to the network and subtract what they cost to do. What is that number?
2. If each audit were worth 40% more than it costs, who would drop out? Predict, then calculate.
3. In The Economy the market disappears and here it doesn’t. Look at how much the cheapest one costs in each case and suggest why.
4. An independent exam appears. It costs 100, the auditing team pays for it and it shows exactly what their audit is worth. The network pays up to that value to whoever shows it. To whoever doesn’t, it keeps offering your last price. Is it worth paying for the team that spends 2,000 and for the one that spends 1,000? Do both calculations with that maximum.

## 3. What they recommend asking (22 min)

Read two short texts.

**First,** in the [Secure by Demand guide](https://www.ic3.gov/CSA/2024/240806.pdf), by CISA and the FBI, the introduction and the page that starts with “Software Manufacturer Questions”. You’ll need these terms:

- **SBOM:** the list of third-party components a program uses.
- **Logging:** keeping logs, that is, writing down who signed in, when and what they did.
- **SSO:** signing in to several programs with a single account.
- **MFA:** asking for something more than the password to sign in.
- **CVE:** a public record of a known flaw, with its number.

1. There are two lists of evidence: what you ask the manufacturer for and what you collect yourself. Write down one example of each in your own words.
2. Why is the policy for receiving reports of flaws on the list of what you collect yourself?

**Then,** in the [NCSC’s guidance on penetration testing](https://www.ncsc.gov.uk/guidance/penetration-testing), only the start of “Using penetration testing effectively”, up to “Types of testing”, and the first paragraph of “Initial engagement of the external team”.

3. What does the quality of a test depend on? What should be checked before hiring?
4. What does a finished test show, and about which day?

**If either doesn’t open,** write that down and use this summary. The CISA and FBI guide suggests asking the manufacturer for the list of components and its plan to eliminate whole classes of flaws. It suggests looking for yourself at whether the basic version includes logs and SSO, whether there’s a public policy for reporting flaws and whether it publishes its CVEs on time. The NCSC says that the quality is closely linked to the abilities of the people doing the test, that the team should have the relevant qualifications and skills, and that a test can only validate that there are no known issues on the day it’s done.

## 4. Ten sentences (26 min)

An invented supplier offers the network the loans program and, on top of that, one penetration test per year. This is **everything** the network has at hand today:

1. **A trial account**, open for 15 days. It’s the basic plan, the same one it would buy, with every feature. You can create as many accounts as you need.
2. **The full draft of the contract.** It says that the second step when signing in is included in the price of the basic plan. It doesn’t mention logs, deadlines for fixing flaws or who can look at the data.
3. **The supplier’s public site**, with all its pages.
4. **The public register of a body that certifies offices**, which has no connection with the supplier. It shows that the supplier’s office meets the security standard, with a certificate in force. It states that it reviewed the office and not the program.
5. **An email from a network of clubs** that has used the basic plan for three years and has no other connection with the supplier. It says three things: they use the second step when signing in; this month they downloaded the access logs for the last six months and they were complete; and when the service went down, on 9 May at 10 in the morning, they were told an hour later.
6. **A page that summarises an external test.** The supplier wrote it and it doesn’t say which company tested the program. The network asked and was told it’s confidential.
7. **The proposal for the yearly test.** It says “expert team”, with no names or track record.

These are the supplier’s ten sentences:

| | Sentence |
| --- | --- |
| **A** | “The second step when signing in comes with the basic plan and isn’t charged separately”. |
| **B** | “An external company tested the program this year and found nothing serious”. |
| **C** | “Our office meets the security standard”. |
| **D** | “We publish a page explaining how to report a flaw to us”. |
| **E** | “On the basic plan, access logs are kept for six months”. |
| **F** | “If a serious flaw appears, we’ll fix it in under 72 hours”. |
| **G** | “Each new account chooses its first password: we don’t hand out a default one”. |
| **H** | “When the service went down in May, we told the network of clubs the same day”. |
| **I** | “The two people who do our yearly tests have already tested networks like yours”. |
| **J** | “Nobody at our company will look at the readers’ data without asking you for permission”. |

Put each one in **the first place that applies**, with what’s at hand today: I can check it before signing, a third party shows it, or it’s only their word. Next to it, write the number of the line you used. If it goes in the first place, also write what you’d do and which result would refute it.

**Check your table:** every sentence you put in the first two places has a line that covers the whole sentence. Every sentence you left in “it’s only their word” has none.

## 5. Before or after (10 min)

1. Take the sentences that ended up in “it’s only their word”. For each one, decide: is it about something that’s already true or false today, or about something the supplier will do after signing?
2. Choose one of the sentences you can check yourself. What could change after signing even if it checks out today?

## 6. Three requests (22 min)

Choose three of the sentences that are only their word, with at least one of each type from part 5. Replace each one with a request for evidence and fill in:

| Sentence | What I ask for | Who shows it and when | Which result rules the supplier out | Why it would be costly to give if the sentence were false |
| --- | --- | --- | --- | --- |

For what comes after signing, the request has a written commitment, a way of seeing it and a consequence.

**Check each request:**

- ask yourself the two-supplier question: if the one for whom the sentence is false would give it to you just as easily, change it;
- read only the result column: from that alone it has to be possible to say whether it happened or not.

If a request doesn’t pass, what’s missing is almost always who shows it or a number.

## 7. Two proposals, no guide (18 min)

**Fictional case.** A rowing club is choosing who keeps the backups of its registrations. It needs just one thing: if the data is deleted, to have it back in under four hours. Two suppliers charge the same and say: “We restore your data in under four hours”. Nothing is known beyond this:

- **Supplier X.** In the public register of a certifying body, its office meets a security standard. The register states that it reviewed the office, not the services. Its page has the logos of forty customers. It doesn’t offer a trial, “for security reasons”. The contract is for one year and doesn’t mention any restore time.
- **Supplier Y.** It has no certificates. Before signing, it lets the club upload a made-up file the same size as its own, delete it and ask for it to be restored on the day and at the time it wants. The club did so on a Sunday night: it took two hours and ten minutes. The contract is month to month, and if a restore takes more than four hours, that month isn’t paid for.

Someone at the club wrote:

> “X is more secure. It’s certified and has forty customers. Y, on the other hand, can’t show a single piece of paper”.

Decide what you’d do with what’s known today and answer them. Your answer has to say what each piece of evidence shows about the four hours, what is still unknown about each supplier, and one request to X, with the result that would rule it out.

Before opening the solution, write down which of your classifications in part 4 leaves you with the most doubts.
