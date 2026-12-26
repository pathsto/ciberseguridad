---
original: 953b761bb6b9
---
# Choose, change little and be able to go back

To compare with your row: the notice test couldn’t fail because of the unit, and it doesn’t need to. It looks at the time, and the news says nothing about the time. **Useful.** If you wrote “not enough, because the notice could say the wrong thing”, you found something true: that belongs to the test of the rule, not to this one.

## Waiting is an option, with three facts

Faced with a change, a risk can be avoided, reduced or accepted. Waiting is accepting it for a while. It stops being “I did nothing” when it says:

- **Who** keeps watch in the meantime.
- **Until what day.** “Later on” never expires.
- **Which signal** brings the change forward.

The school can wait a week: whoever teaches the class looks at the wind on the jetty and decides. It costs half an hour a day and doesn’t touch the program. Or it can convert the unit: three hours, once. Both are compared with the same questions: how long it takes, what it fixes, what it leaves as it is and what happens if it goes wrong.

## The smallest change that is enough

The school converts: `wind_kmh = wind * 3.6`, at the point where the value arrives, and everything else stays as it was. It could have changed the 40 to 11.1 in every rule. That’s more places, and the day a new rule appears, somebody will think in kilometres again.

A small change can be understood, tested and undone. If you take the chance to tidy up three other things and something fails, you no longer know which one it was.

The new test is written **before** the change. It has to fail on the earlier system: it uses an answer in the new form, 15, and expects class to be called off.

## The way back

It’s prepared before the change and rehearsed on a copy. It has four parts:

1. **The steps, in order.** Sometimes the order matters: if you granted a new permission and added the program that limits it, the permission goes first.
2. **Until when it works.** The school can go back to the earlier version until Monday. After that, going back is worse than staying.
3. **What doesn’t come back.** You can recover a program. You can’t recover a message already sent, data somebody has already seen or a password somebody already knows.
4. **What else comes back.** If you restore last week’s folder, whatever you had removed on purpose comes back too.

## Run everything

At the end you run **everything**, not only what you touched. A failing test in some distant part is the news of an assumption you didn’t find. Then you correct the paperwork: an inventory that describes last week’s system will mislead the next person, who may well be you.

## Your turn to decide

The weather service adds a notice: during the coming month it will sometimes send the old unit and sometimes the new one, and the answer carries a field that says which. Is multiplying by 3.6 enough? What would you do with an answer that doesn’t have that field? Answer before the check.

## To take with you

- News knocks down assumptions. Look for them in the paperwork, in the program and in the tests.
- A passing test isn’t enough. Ask whether it could fail because of what changed.
- What gets stopped is tested together with what gets allowed.
- Waiting counts if it says who, until when and which signal brings it forward.
- The way back is rehearsed, and it says what doesn’t come back.

To compare with what you decided: always multiplying isn’t enough, because it spoils the answers that come in the old unit. You read the field and convert only when needed. If the field is missing, you don’t guess: you treat it as if the service hadn’t answered, and call off the class.

> **Source:** that a risk can be accepted, avoided or reduced, and that a change is tested beforehand, checked afterwards and followed by correcting the documents, adapted from sections 3.3.2 and 3.3.3 of [NIST SP 800-128](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf). The summary is ours. The four parts of the way back and the case are ours too.
