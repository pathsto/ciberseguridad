---
original: 2a2568cd46d3
---
# Rules before tests

## Being able to isn’t having permission

Testing a system means trying to make it do something it shouldn’t. From outside it looks a lot like attacking it. The difference isn’t in the tool or in the intention: it’s that someone who can authorise it said yes, to what and how far.

A password isn’t that permission. Whoever gave you an account for work let you use the system, not look for its flaws. Nor is “test whatever you like”, said in a corridor, enough: when something breaks, each person will remember a different sentence.

Whoever authorises can only authorise **what is theirs**. An association’s website may run on another company’s computer, take payments through a bank and use a third party’s model. Each one decides about its own part.

## What gets written

The rules answer seven questions:

1. **Who authorises it and what for.** With a name.
2. **What is included and what may be done to it.** Opening pages with a test account isn’t the same as sending ten thousand requests.
3. **What is excluded.** Also by name. It’s useful above all for what someone might think is included.
4. **When.** Days, hours and time zone. If something odd happens outside that time, it wasn’t the test.
5. **With which accounts and which data.** And what isn’t copied even if it’s seen.
6. **When to stop and how to go on.**
7. **How a test is recognised,** and what is done with whatever it leaves behind.

The sixth is the one most often badly written. “We stop if there are problems” forces you to decide at the worst moment what a problem is. A signal is useful if two people looking at it give the same answer.

## A solved case

Fictional case. A film club has a website for booking seats. Tickets are paid for on a payment company’s page. Bruno coordinates the club and asks Ema to test whether one member can change another’s booking. Ema proposes this:

| Section | What they wrote first | How it ended up |
| --- | --- | --- |
| Scope | The film club’s website | The test copy of the website. Viewing, making and cancelling bookings with the accounts `socio1` and `socio2` |
| Excluded | Everything else | The payments page, which belongs to another company. The website members use. Emails: nobody gets written to |
| Schedule | The weekend | Saturday 6 and Sunday 7 March 2027, from 9:00 to 13:00, Montevideo time |
| When to stop | If something goes wrong | If a real member’s name appears, or if the copy takes more than ten seconds to answer |
| What is done on stopping | — | Cut it off, delete nothing, note the time and tell Bruno. It goes on when Bruno answers |

Look at the decisions:

1. **The payments page is named.** It’s one click away, and “everything else” doesn’t warn anyone that they’ve moved to another system. Bruno can’t authorise testing it.
2. **There are two test accounts.** One isn’t enough to see whether someone changes what belongs to another, and using a member’s would mean meddling with their data.
3. **A real name appearing means stopping.** It shows the copy didn’t hold only made-up data. Ema doesn’t keep looking to confirm it: one is enough.
4. **How to go on is written too.** Otherwise, the test resumes when whoever is testing feels it’s fine by now.

> **Source:** the sections come from the template in Appendix B of [SP 800-115](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-115.pdf), by Karen Scarfone, Murugiah Souppaya, Amanda Cody and Angela Orebaugh, published by the National Institute of Standards and Technology. Link only. Changes: summary in our own words, different order and example. The original has more sections and says that each organization adapts it.
