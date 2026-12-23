---
original: 01fb32c06aaa
---
# A reference solution

Your sentences may be different. The numbers in part 2 and the places in parts 4 and 5 have to match.

## 1. The used cars

1. They know what their car is really worth. The buyer offers at most the average value of the cars sold the day before, because that’s all they know.
2. It’s worth 9,000 and its owner only sells if they get more than half: more than 4,500. The offer is exactly 4,500. The next day that car is gone, the average drops to 4,000 and the same thing happens to the one worth 8,000.
3. Hidden attributes: the quality of the car or the health of someone buying medical insurance. Hidden actions: how hard someone works or how careful someone is once their home is insured.
4. The average is 5,400. Whoever has a car worth 9,000 accepts from 4,500, so they sell. So do those who have one worth 0. Not being able to tell them apart doesn’t always drive the good ones out: it depends on the numbers.

## 2. Eleven audits

| Round | Costs that remain | Average cost | Offer | Who drops out |
| --- | --- | --- | --- | --- |
| 1 | 1,000 to 2,000 | 1,500 | 1,800 | 1,900 and 2,000 |
| 2 | 1,000 to 1,800 | 1,400 | 1,680 | 1,700 and 1,800 |
| 3 | 1,000 to 1,600 | 1,300 | 1,560 | 1,600 |
| 4 | 1,000 to 1,500 | 1,250 | **1,500** | nobody |

**Six** remain: the ones that cost 1,000, 1,100, 1,200, 1,300, 1,400 and 1,500. The one at 1,500 would spend exactly what it’s offered and stays. The five best ones left.

1. The five that left cost 9,000 and were worth 10,800. The difference, **1,800**, is what the network and those teams could have shared if the network had been able to tell them apart. Nobody gets it.
2. Nobody. The first offer is 1,500 × 1.4 = 2,100, and the most expensive one costs 2,000. All eleven remain.
3. In The Economy the cheapest car is worth 0, so the average can keep falling down to 0. Besides, each owner asks for more than half of what theirs is worth, and that’s exactly the average when the values start from 0. Here the cheapest one costs 1,000: even if the best ones leave, the offer never falls below 1,200, and at some point it covers all the ones that remain. With costs from 0 to 2,000 and the same rule, they’d all leave except the one at 0.
4. **For the one at 2,000, yes.** Its audit is worth 2,400. It can charge up to 2,400, pays 100 for the exam and spends 2,000: it’s left with up to 300. Without the exam it drops out and is left with 0. **For the one at 1,000, no.** It would show that its audit is worth 1,200, and with the 100 for the exam it would be left with up to 100. Showing nothing, it’s paid 1,500 and is left with 500.

That last calculation is the idea of the class. The exam costs the same for both, but showing themselves only suits the good one. What’s costly for the other isn’t the 100: it’s letting people see what it’s worth.

## 3. What they recommend asking

1. You ask the manufacturer, for example, for the list of third-party components (SBOM) or the plan to eliminate whole classes of flaws. On your own you can look at whether the basic version includes logs and SSO, whether there’s a policy for receiving reports of flaws, whether it publishes its CVEs on time or whether it has taken CISA’s pledge.
2. Because it should be a public page. Nobody needs to tell you about it.
3. On the abilities of the people who do the test. You should check that the team has the qualifications and skills your systems call for, and tell them if you have anything unusual.
4. That what was tested has no known issues, on the day it was done. A new one may appear the next day.

## 4. Ten sentences

| Sentence | Place | Line | Why |
| --- | --- | --- | --- |
| **A** | I can check it | 1 and 2 | I turn on the second step in the trial account and read the price in the contract. It would be refuted if it were missing from the plan or listed with a separate price. |
| **B** | Only their word | 6 | The supplier wrote the summary. The company that did the test hasn’t said anything, and nobody even knows which one it is. |
| **C** | A third party shows it | 4 | It’s stated by a body that reviewed the office. I saw the register, not the office. |
| **D** | I can check it | 3 | I go to the site and look for the page. It would be refuted if it weren’t there or didn’t say how to report. |
| **E** | A third party shows it | 5 | The network of clubs has the same plan and downloaded six complete months. I can’t see that with a 15-day account. |
| **F** | Only their word | none | The contract sets no deadlines and nobody describes a case. |
| **G** | I can check it | 1 | I create several accounts and look at what it asks for. It would be refuted if any of them came with a password already set. |
| **H** | A third party shows it | 5 | Whoever received the notice says so: an hour later. |
| **I** | Only their word | none | The proposal says “expert team”, with no names or track record. |
| **J** | Only their word | none | The contract doesn’t mention it. |

You check three yourself, a third party shows three and four are only their word.

**The most confusing ones:**

- **A** is also mentioned by the network of clubs, but it goes in the first place that applies: I can see it myself. Besides, the clubs don’t say whether they pay for it separately.
- **C** is true as far as anyone knows, and it says nothing about the program.
- **E** looks like something for the trial account, because you can see logs there. What you can’t see is six months of them.
- **B** names a third party and doesn’t bring one. What counts is who’s speaking, not who’s mentioned.

## 5. Before or after

1. **B** and **I** are about something that’s already true or false today: there was or wasn’t a test with that result, and those two people do or don’t have that experience. **F** and **J** are about what the supplier will do. Perhaps it’s already known today whether they have people to fix things in 72 hours, but that’s a different sentence.
2. For example, **A**: the second step may start being charged when the contract is renewed. Or **D**: the page may still be published without anyone reading the reports.

## 6. Three requests

Here are all four. Three are enough, and others that pass both checks are accepted.

| Sentence | What I ask for | Who and when | What rules them out | Why it would be costly |
| --- | --- | --- | --- | --- |
| **B** | The full report, with its date, what was tested and how serious each issue is | The company that did the test, straight to the network or in a meeting, before signing | The company says it didn’t test this program, or the report includes a serious issue | They’d have to get another company to lie for them |
| **I** | The names of the two people, and to talk to two similar organisations where they’ve done tests | Those organisations, before signing | Neither of the two confirms that those people tested its network | They’d have to make up two organisations that answer |
| **F** | In the contract: 72 hours from the report, the date of each serious flaw and of its fix on a page we can see, and leaving at no cost if it runs over. Also, the serious flaws of the last two years with those two dates | The supplier, before signing. The network looks at the page every month | They don’t accept the deadline in writing, or one of the earlier ones took more than 72 hours | If they can’t deliver, they lose the customer each time they run over, and it shows |
| **J** | In the contract: nobody accesses the data without written permission, a log of those accesses that the network can open, and leaving at no cost if one without permission appears | The supplier shows the log in the trial account, before signing. The network reviews it each month | They don’t accept the clause, or there’s no log the network can open | An access without permission would leave a mark that the network can see |

A refusal doesn’t prove the sentence is false. Here it rules them out because the network decided beforehand that it won’t sign without that. In **B**, if the report is confidential, it can be read in a meeting.

The log in **J** is produced by the supplier: it lowers the risk and doesn’t remove it. They could fail to record an access. It’s worth writing that down.

**Requests that don’t pass:** “have them sign that it’s true” would be given just as easily by either of the two suppliers. “Have them send more information about the test” doesn’t say which result rules them out. “There should be a good response to flaws” doesn’t let you know whether it happened.

## 7. Two proposals

**With what’s known today, for those four hours, the evidence is on Y’s side.** It’s also valid not to sign yet and make the request to X first. What doesn’t hold up is choosing X because its certificate or its logos show that it restores in time.

- **X’s certificate** is shown by a third party, and it’s about the office. It says nothing about the four hours. It isn’t useless either: if the club were worried about how X looks after its office, it would count.
- **The logos** were put there by X. They don’t say whether those customers ever restored anything.
- **Y’s restore** was checked by the club: same size, a Sunday night, two hours and ten minutes. Offering that test would be very costly for a supplier who can’t do it, because they’d fail it in front of the club.

**What is still unknown.** About X, whether it restores in four hours; not allowing a trial doesn’t prove it can’t. About Y, how it protects the data it keeps and whether it will take the same time a year from now. The contract helps with that last one: the month isn’t paid for if it goes over four hours, and the club can leave.

**The request to X.** “We want to upload a made-up file, delete it and ask you to restore it on the day and at the time we choose, before signing. If it takes more than four hours, we rule you out”. If they say it can’t be done for security reasons, suggest doing it with a separate account, with nobody’s data in it.

**A possible answer:** “X’s certificate is about its office. What we need is to get the data back in four hours, and we’ve only seen that from Y, once. Let’s ask X for the same test before deciding, and ask Y to show us how it protects what it keeps”.

## Checking the market with a program

This is optional. This Python program repeats the rounds of part 2. The messages it prints are in Spanish: `oferta` is the offer, `se van` the ones that leave and `quedan` the ones that remain.

```python
def rondas(costos, porcentaje):
    quedan = list(costos)
    while True:
        oferta = sum(quedan) * porcentaje / 100 / len(quedan)
        se_van = [c for c in quedan if c > oferta]
        print("oferta:", oferta, "se van:", se_van)
        if not se_van:
            return quedan
        quedan = [c for c in quedan if c <= oferta]

once = range(1000, 2001, 100)
print("quedan:", rondas(once, 120))
print("con 40 % más, quedan", len(rondas(once, 140)))
```

Save it as `rondas.py` and run `python3 rondas.py`. The 120 means that each audit is worth 120% of what it costs. This is the output it gave on macOS, with Python 3.14.3:

```text
oferta: 1800.0 se van: [1900, 2000]
oferta: 1680.0 se van: [1700, 1800]
oferta: 1560.0 se van: [1600]
oferta: 1500.0 se van: []
quedan: [1000, 1100, 1200, 1300, 1400, 1500]
oferta: 2100.0 se van: []
con 40 % más, quedan 11
```
