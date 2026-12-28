---
original: b1bfbce9b6e2
---
# What a network rule doesn't protect (7 min)

You can now say whether someone reaches a machine. What is left is what isn't in any machine of yours.

## There is another way in

File storage, the console where the configuration is changed and the keys created there are the provider's services. They are used through its **API**, the way in for requests, and that way in is on the internet.

A request from outside to read a file in a bucket goes from whoever asks to the provider. **It doesn't go through your machines or your network**, so your firewall rules don't see it. What decides there is the **access policy**: who can ask for what, and with which credential.

| Problem | Does closing ports in your network stop it? | What stops it |
| --- | --- | --- |
| Anyone gets into a machine on port 22 | Yes | A rule, or removing its public address |
| A bucket was left public | No | Its policy |
| Someone copied an access key | No: they use it from home | Withdrawing the key, and narrowing what it could do |
| Someone who left gets into the console | No | Removing their account's access |

## Sometimes, both

A machine has administration open to the internet and runs with an identity that reads every bucket. Those are two excesses. If you close the port, the identity still reads too much. If you narrow the identity, the port is still open. To leave both things as they should be, you have to touch **the network and the policy**.

The question that separates the cases: **if I fix only this, is anything that worries me left unfixed?**

## The word “network” also appears in a policy

Some providers let you write, in a bucket's configuration, which addresses requests are accepted from. Google calls it *bucket IP filtering*. That does look at addresses, but it is an option of the bucket, not a firewall rule of your network. In this class it counts as access policy, because the decision is made at the provider's way in.

That is why the right sentence isn't “the network doesn't matter”. It is a shorter one: **closing ports on your machines doesn't close the API**.

## A case to decide

**Fictional case.** In a quarry, the database has no public address and nobody reaches it from outside. Every night, a program saves a copy in a bucket. The report says: “The data can't be read from the internet, because the database is in a closed network”. Write down which part has been checked, which part hasn't, and which file you would ask for to find out.

## To take away

- Address, route and permission, in that order. The first thing missing may not be the only one.
- The smallest number decides, even if another rule is more specific. And you have to know what happens if none speaks.
- A rule that names an identity applies to every machine that is given it.
- Your firewall rules take care of your machines. Storage, the console and keys are taken care of by the access policy.

> **Sources:** a bucket's filter by address, from [Bucket IP filtering](https://docs.cloud.google.com/storage/docs/ip-filtering-overview), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary. The table and the cases are our own. The quarry is invented.
