---
original: a2c5d3946d16
---
# Wait, correct, ask or hand over

## The questions, in order

When an action fails, the program has four ways out. These questions choose one:

1. **Did the tool say the request is wrong?** → **Correct.** The reason goes back to the model as a result, and the model can ask for something else. Sending the same thing is no use.
2. **Did it say that it did nothing and that it may work later?** → **Wait and repeat.**
3. **Is it unknown whether it was done?** Then, does doing it twice leave the same as doing it once?
   - Yes → **Wait and repeat.**
   - No, but you can look up how things ended up → **Ask about the state.**
4. **Is none of the above possible, or have there been too many attempts?** → **Hand over to a person**, with what is known and what isn't.

## When repeating makes no difference

An action is **idempotent** if doing it several times has the same intended effect as doing it once.

- “Set the state of task 5 to *finished*” is: the second time, it was already finished.
- “Create a task” isn't: each time adds another.
- Reading changes nothing, so repeating a query duplicates nothing.

§9.2.2 of RFC 9110, the document that defines HTTP, uses this idea to say what a program may repeat on its own when the connection drops. You'll read it in the practice.

## Waiting has rules

If the desk is busy and a hundred programs keep insisting without a pause, they make it busier. That's why:

- **You wait between one attempt and the next, longer each time.** For example, 1, 2 and 4 seconds. It's called *backoff*.
- **There is a cap.** In this class, four attempts in total. That's our choice: factor 9 of 12-Factor Agents speaks of about three.
- **Only one of them repeats.** If the program tries four times and the model, on receiving the error, asks for the same thing four times, that makes sixteen.

## Asking has a limit

Asking about the state is reading: “is there a task for this?”. If it shows up, it was done. If it doesn't, there's still story 3 from the previous reading: the request may be running late and arrive afterwards. “It isn't there” means “it isn't there now”.

You also have to be able to recognize it. If the desk has three tasks to update E-2, which one is yours? The next reading solves that.

## A case to complete

The desk has another tool, `enviar_aviso` (send a notice), which sends a message to an area's phone. It keeps no copy, there is no way to look up what was sent and the documentation says nothing about repeating. Recepción adds one machine to its count for each message it receives. The program asks to tell them “One more machine came in for repair”, and there is a timeout.

| Question | Answer |
| --- | --- |
| 1. Did it say the request is wrong? | No: it said nothing |
| 2. Did it say that it did nothing? | No |
| 3. Does doing it twice leave the same as once? | ______ |
| 3. Can you look up how things ended up? | ______ |
| So | ______ |

Complete it on paper. Then write the sentence you would send to the person. A hint: “the notice could not be sent” states something the program doesn't know.

> **Source:** the definition of idempotent and when to repeat, from [§9.2.2 of RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html#section-9.2.2), by Roy Fielding, Mark Nottingham and Julian Reschke, only linked. The growing waits, the cap and the repetitions that multiply, from [Timeouts, retries, and backoff with jitter](https://builder.aws.com/content/3EumjoZascWd1oZiEgL8ORlv3qE/timeouts-retries-and-backoff-with-jitter), on AWS Builder Center, only linked. Counting the errors and handing over to a person adapts [factor 9 of 12-Factor Agents](https://github.com/humanlayer/12-factor-agents/blob/main/content/factor-09-compact-errors.md), by HumanLayer, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary in our own words. The order of the questions and the cases are our own.
