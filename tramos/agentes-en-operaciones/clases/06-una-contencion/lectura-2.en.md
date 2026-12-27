---
original: 45fb1b6aa4d2
---
# Who can authorize it

## The table is written beforehand

At three in the morning, with something going on, any action seems reasonable. That’s why who authorizes is decided on a quiet day and goes into a table. For each action, depending on whether it cuts off a service or not, there are four answers:

| Who authorizes | When it suits | At the botanical garden |
| --- | --- | --- |
| **In advance** | It cuts off little, and waiting costs more than being wrong | Blocking an outside address nobody needs |
| **The person on call** | It leaves someone unable to work for a while | Blocking one person’s account |
| **Whoever answers for the service** | It cuts off a service, and someone has to know what goes with it | Blocking `riego` |
| **Never** | It isn’t done this way. If it’s needed, a person does it separately | Deleting an account with its files |

NIST, the institute that publishes security guides in the United States, suggests considering that some containments happen automatically, and also that people can choose them and do them by hand. It doesn’t say which: it depends on what each place loses. OWASP, an organization that publishes open security guides, adds what to do about an oversight: an action nobody classified requires approval.

## What “in advance” demands

Nobody looks at that moment. In their place there are three conditions the program checks:

1. **It can be undone.** A block is lifted; an account deleted with its files isn’t.
2. **It expires on its own.** If nobody remembers, it’s lifted anyway.
3. **It has an hourly limit.** If the agent gets stuck, or is tricked, the damage has a maximum. Whatever goes over the limit isn’t carried out: it waits for a person.

## If nobody answers

Silence isn’t a yes. OWASP asks for the action to be blocked when the approval doesn’t arrive in the time set. What’s done next is also written beforehand:

- **Wait.** Nothing is cut off, and the problem goes on in the meantime.
- **Call someone else**, who can authorize the same thing.
- **A smaller action**, which cuts off less on the same target. For example, instead of disconnecting a machine from everything, cutting only its internet.

The smaller action is one more action. **It only counts if it was authorized in advance.** Otherwise, silence would end up authorizing something nobody authorized.

## Two good tables

A hotel is open all night; a botanical garden isn’t. In one, disconnecting the computer at the entrance at 3 leaves people at the door. In the other, nobody notices. With the same request, two reasonable tables give different endings. What doesn’t change is that the ending comes from the table and not from the request.

## One to complete

At the garden, these are two rows:

| Action | Does it cut off a service? | Authorized by | If nobody answers |
| --- | --- | --- | --- |
| Isolate a machine | Yes | Whoever answers for the service | Smaller action |
| Cut its internet | Yes | The person on call | Wait |

The agent asks to isolate `entradas` (tickets), the machine that sells online. Whoever answers for it doesn’t reply in ten minutes. Complete in your notes: “The smaller action would be…. According to the inventory, it cuts off…. For that the table asks for…. So the ending is…”.

> **Source:** considering automatic containments and letting a person choose them, from RS.MI-01 in NIST’s [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf), public domain in the United States. Classifying actions, looking at whether they can be undone, requiring approval for the one that has no classification and blocking if it doesn’t arrive in time, adapted from “Action Classification” in [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html#action-classification), by OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Changes: summary. The four answers, the three conditions, the three ways out and the case are our own.
