---
original: b5b1d6aa4661
---
# Who each part belongs to

A signature says that someone agrees. For it to **authorize** as well, that person has to be able to decide about what is going to be touched.

In a security test you look for flaws on purpose, so they can be fixed. You almost never touch just one system: the business uses rented computers, other people’s programs and its staff’s phones. That is why asking “do we have permission?” is not enough. You have to ask it **part by part**:

1. **Who decides about this part?** The owner of the system. If it is a company, you need a person who can decide on its behalf.
2. **Have they already said something in writing?** It can be a permission for this test, or a rule published for all their customers.
3. **Who else does it reach?** Maybe there are other people’s things on the same machine, or data inside about people who do not know about the test.

## A worked case

Fictional case. A museum wants to test its audio guide, a program that describes each room. The director can sign for the museum and signs: “I authorize testing the audio guide and everything that makes it work.”

| Part | Who decides? | Have they said anything? | Who else does it reach? |
|---|---|---|---|
| The program, made by the museum | The museum | Yes: the director’s signature | Those who are using it |
| The building’s wifi network | The foundation that owns the building and lends it the network | No | The offices in the same building |
| The map the program shows | The map company | Yes, published: “You may test your account in our trial environment. Not our real system” | Everyone who uses those maps |

With that signature you can test the program. For the network, the foundation’s permission is missing. For the map you can use the trial environment, because its owner already allowed it, and nothing else.

The director did not mean to deceive anyone. They wrote “everything that makes it work” about things that do not belong to the museum. **The sentence includes the network, and still does not authorize it.**

## Four things that get mistaken for being the owner

- **Paying.** Renting a server, a computer that answers requests over the network, gives you the right to use it as the contract says. On testing, what the owner has written is what counts.
- **Having the password.** Someone who manages a system can go in to work. That does not mean they can allow another person to put it to the test.
- **Being the boss.** A business owner decides about their business, not about the personal phone of someone who works there.
- **Being in plain sight.** A page anyone can open is not an invitation to look for flaws in it. The code of ethics of ACM, a professional computing association, says so in principle 2.8: a system being public is not enough on its own.

## The permission that is already published

Sometimes the owner answers before being asked. Amazon, for example, publishes a policy for those who rent its servers: they can test what is theirs on the services in a list, without asking permission each time. The same page leaves out Amazon’s infrastructure and several actions, such as flooding a system.

A permission like that is valid **only for what it says and while it is still published**. You have to read it in full on the day of the test and keep a copy. In the practice you will read a guide that still says Amazon requires a form: the guide is out of date on that example, and the policy may have changed again by the time you read this.

> **Source:** that the client does not speak for its providers, and that data from several organizations live together in the cloud, comes from “Dealing with Third Parties”, in [Pre-engagement](https://web.archive.org/web/20250103002608/http://www.pentest-standard.org/index.php/Pre-engagement) by PTES, GFDL 1.2: link only. What is in plain sight: principle 2.8 of the [ACM Code](https://www.acm.org/binaries/content/assets/about/acm-code-of-ethics-booklet.pdf), link only. Published policy: [Penetration Testing](https://aws.amazon.com/security/penetration-testing/) by AWS, read on 23 December 2026, link only. Changes: our own summary, table and case. This is not legal advice.
