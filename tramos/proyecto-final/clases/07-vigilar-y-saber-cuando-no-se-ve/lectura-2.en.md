---
original: f800dde2cb83
---
# One silence, two explanations

## It didn’t happen, or it can’t be seen

A silent rule can mean two things: there was nothing, or there was something and it didn’t get written down. In the list of alerts they look the same. To separate them you have to look at whether the source was logging.

There are three ways for something to be missing, and each is discovered differently:

| What is missing | How it shows |
| --- | --- |
| Whole hours of a source | With a **signal**: a line the source writes every hour, even if nothing happens |
| A line that arrived broken | By counting it: read plus rejected have to give the total |
| Something no source logs | It doesn’t show by looking at the logs. You have to ask what the system does and look for where that is left |

**Coverage** brings the three together: which hours could be looked at, what was rejected and what nobody watches. It always goes next to the list of alerts.

## One half solved

Fictional case. We’re still at the tool library. This is a piece of its website’s log:

| Hour | Is there a signal? | Requests |
| --- | --- | --- |
| 13 | Yes | 4 |
| 14 | Yes | 0 |
| 15 | No | 0 |
| 16 | Yes | 3 |

Hours 14 and 15 have zero requests and they don’t say the same thing:

- **About 14** you can say that the website logged no request while it was logging.
- **About 15** you can’t say anything. A rule that watches the website had nothing to look at.

The building’s router keeps its own log, on another machine, and there the signal is complete. About hour 15 it says: twenty-two connections to the website, from a single address.

**Complete the missing reason.** The router is an **independent observer**: it saw the same thing from another place, and whatever broke the website’s log didn’t touch it. With it you can state that at hour 15 the website had activity. You can’t state which tools that person looked at, because… Write the end of the sentence before going on to the check.

## How far each check goes

**The signal** says the source could write at that hour. It doesn’t guarantee it wrote everything. A program can send its signal and lose exactly the line you care about.

**A test event** that appears in the log shows that that event was saved. About the others it says nothing.

**Comparing with a list of what was expected** goes further: if someone independent knows there were ten requests and the log has nine, one is missing. For that, you have to set the period before comparing. And the list can’t come from whoever wrote the log: if it forgot a request in one place, it will forget it in the other too.

**A gap** doesn’t prove that someone deleted something. The disk filled up, the power went out or the program was switched off. That it’s missing is a fact, and the reason is investigated separately.

## What gets rejected is information too

A log reader finds a line that is cut short. What’s missing looks obvious and it’s tempting to fill it in. If you fill it in, nobody will be able to separate what the log said from what you assumed.

It’s rejected, counted and saved with its reason. Afterwards the rules check it: if the trace id you’re looking for is in a rejected line, the answer is `no se sabe`, even if that hour’s signal is there.

> **Source:** the independent observer, the period set beforehand, what a test event shows and not taking something missing as proof come from question 4 and from “Don’ts”, in the [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.en). Changes: summary, our own translation and example. The hourly signal and the rejected lines are this class’s own.
