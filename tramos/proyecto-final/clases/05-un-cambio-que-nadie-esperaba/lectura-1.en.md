---
original: 770ab1f0b2db
---
# A change reaches further than the part that changed

## What was taken for granted

Any finished work rests on things that were taken to be true. The plan assumes that the provider rarely fails. A rule assumes that a number comes in kilometres. A test assumes that whoever signs in is a member. While they’re true, nobody notices them.

That’s what an **assumption** is: something that has to be true for the work to be any use, and that wasn’t checked every time. When news arrives, the first question isn’t “which program do I touch?”. It’s **“what stopped being true, and what was resting on it?”**

SP 800-128, a guide by NIST, the United States standards institute, asks for this with any change: understand it, see what it does to the defences already in place, and only then decide. It also says something useful for news like yours: a change nobody planned is analysed all the same, as soon as possible.

## Where they are written

| Where | Example | How to find it |
| --- | --- | --- |
| In the paperwork, stated as an assumption | “We assume it fails twice a year” | Reread the list |
| In the paperwork, without saying so | “Answers for it: Marta” assumes Marta is still there | Look for every name, date and quantity |
| In the program | `if wind > 40` assumes a unit | Read the comparison and ask where each value comes from |
| In a test | The test signs in with a member’s account | See which account and which data it runs with |

The last two are the ones that get missed most, because no document names them.

## A worked case

Fictional case. A rowing school calls off its classes when there’s a lot of wind. Every morning, a program asks a weather service for the wind and applies this rule: `if wind > 40: call_off()`. Today the service announces: “From Monday we’ll send the wind in metres per second”.

1. **What changed?** The unit. The value has the same name and is still a number.
2. **What was resting on that?** The `40`. It was meant in kilometres per hour, and nothing says so anywhere.
3. **What happens if nobody does anything?** A wind of 54 km/h arrives as 15. It isn’t over 40, so there’s class. No error appears, because to the program it’s a calm day.
4. **What didn’t change, and how do I know?** The notice to families: it receives “class” or “no class”, and never sees the wind. The code shows that, not the impression that “it’s got nothing to do with it”.

| Assumption | Where it was | State |
| --- | --- | --- |
| The wind comes in km/h | `weather.py`: `wind > 40`, with no unit | fell |
| The service answers before 7 | The plan, row 2 | holds: the news says nothing about times |
| Families read the notice in time | The plan, row 5 | holds: the notice doesn’t change |

The rows that hold are worth having too. They say that somebody looked, and why nothing there needs touching.

## Neither starting from scratch nor pretending nothing happened

There are two comfortable ways out. One is to redo everything: it uses up the hours and wipes out decisions that were still fine. The other is to fix whatever visibly broke: if the program stopped with an error, fix the error and that’s that. The rowing school shows what’s wrong with the second one: **the worst thing that happened to it gives no error at all**.

This work sits in between: go over what was done, mark what fell and where, and touch only that.

> **Source:** analysing what effect a change has on the controls already in place, doing it before the change and also with unplanned changes, adapted from sections 2.3.9, 3.3.2 and 3.3.3 of [NIST SP 800-128](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-128.pdf), *Guide for Security-Focused Configuration Management of Information Systems*. The summary is ours. The table and the case are ours too.
