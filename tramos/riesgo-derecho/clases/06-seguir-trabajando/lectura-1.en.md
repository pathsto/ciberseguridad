---
original: 56771fdfa541
---
# Two limits that are decided beforehand

## How much time, how much work

When something stops working, the first question is usually “how much longer?”. Before the failure, two others are worth asking:

- **How long can this service be down** before the harm becomes unacceptable? The guides call it maximum tolerable downtime (MTD).
- **How much work already done can be lost?** It is written in hours: “up to 2 hours of requests”. The guides call it the recovery point objective (RPO): the moment, before the failure, that you have to be able to get back to.

They are two different clocks. The first one runs **forwards**, from the failure until work resumes. The second looks **backwards**, from the failure to the last backup that works.

Thinking about what harm a failure causes, and from when, is called **business impact analysis** (BIA). **Continuity** means being able to keep going, even if it is in another way, while something is missing.

## A worked example

Fictional case. A workshop repairs the fridges of the neighbourhood’s shops. Requests come in through a form and go into a schedule that the technicians use. The owner, Rosa, noted what happens if that stops:

| Since the failure | What happens |
| --- | --- |
| 1 hour | Requests are taken by phone and written on paper. More work, nobody goes without a visit |
| 3 hours | Some visit is made twice. A phone call fixes it |
| More than 5 hours | Whoever asked in the morning no longer gets a visit that day and loses their stock |

**Time limit: 5 hours.** It comes from the first harm that more work cannot fix.

For the other limit, Rosa asked herself what happens if requests that were already entered are lost. A lost request is a shop waiting for someone who is not coming. Each request from the form also reaches the workshop’s phone as a message, and the phone keeps the ones from the last 2 hours: those can be entered again.

**Data limit: 2 hours.** It comes from what can be put together again some other way.

Rosa decided them, because she answers for the service. Whoever repairs the systems says how long it takes; that is something else. A limit does not go up because the repair is slow.

## The backup looks backwards

The workshop makes a backup every day at 22:00. One Tuesday it fails at 10:00.

- **That day**, what was entered between 22:00 on Monday and 10:00 is lost: 12 hours.
- **In the worst case**, the failure comes right before the next backup. Almost a day is lost.

Both figures are over the 2 hours. To know whether the plan complies, look at **the worst case**: nobody chooses what time something breaks. With backups every 2 hours, the most that can be lost is 2 hours.

One clarification: what counts is the last backup **that works**. If the newest one does not open, the clock goes back to the previous one.

> **Source:** the two limits and the impact analysis are summarized from [Contingency Planning Guide for Federal Information Systems, SP 800-34 Rev. 1](https://nvlpubs.nist.gov/nistpubs/Legacy/SP/nistspecialpublication800-34r1.pdf), §§3.2 and 3.2.1, pages 15 to 17, by NIST, in English, [public domain in the US](https://www.nist.gov/open/license#techpubs). Changes: summary. The guide defines the RPO as a point in time; here we write it in hours going back. The case and the way of choosing each limit are our own.
