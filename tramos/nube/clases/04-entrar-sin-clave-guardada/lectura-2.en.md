---
original: 4b5297657bfb
---
# The key that stays, and how to change it (8 min)

Sometimes there is no replacement: an old device or a closed program that only accepts an access key. Then you decide in writing how it is looked after.

- **Where it is kept.** In a single place: the one the program reads. Not in an email, a spreadsheet or a repository. A cloud **secret manager**, which stores keys and gives them to whoever has permission, seems better. But to ask it for the key, the program has to show another credential. If it already has one the cloud accepts, it didn't need the key.
- **Who reads it.** The account the program runs with. Whoever administers it can replace it without knowing the previous one: if it is lost, another is made.
- **What it allows.** Only that program's task. And one key per program, so one can be withdrawn without cutting off the others.
- **How often it is changed.** The providers don't say the same. Google recommends at least every 90 days. AWS says “when needed”, for example if someone leaves. Choose a period you can keep and write down the next date, and who does it.

What about giving the key an expiry? Google advises against it in a production service: if nobody changed it in time, it expires and the work is cut off. A role's temporary credential doesn't have that problem: it renews on its own. A long-lived key doesn't. A reminder before the date is better.

## The order, when there is no hurry

Changing a key is called **rotating** it. So as not to stop the work, both are valid for a while:

1. **Create** the new one. The old one keeps working.
2. **Put** the new one in the program.
3. **Check** that the whole task works with the new one.
4. **Look at** when the old one was last used. If anyone else uses it, it shows up here.
5. **Deactivate** the old one. It can be activated again if something fails.
6. **Wait** as long as the task takes to repeat, including what rarely happens.
7. **Delete** the old one. There is no way back from this.

## When the key has already been copied

The order above assumes nobody else has it. If it was copied, every hour with the old key active is an hour in which someone else can get in. **The wait in the middle goes: the old one is deactivated now.**

Before or after creating the new one? It depends on what costs more. If creating and placing the new one takes minutes, it is done back to back. If it is going to take long, or if the key allows reading or changing something sensitive, you deactivate first and the work is cut off for a while. What doesn't work is waiting for days with both.

Three more things:

- **Deactivating the key doesn't reach what was already obtained with it.** In AWS, a key can be used to request temporary credentials, and those stay valid until they expire. To cut them off sooner you have to change the permissions.
- **Look at the log** since it was copied: what was done with that key and what you don't recognise.
- **Deleting the message or the file isn't enough.** You don't know who already saved it.

## A case to complete

**Fictional case.** In a plant nursery, the key of «riego» (watering), which only saves measurements, appeared in a photo of the control panel published yesterday. Placing a new key takes ten minutes. Complete on your sheet:

> Today I do, in this order: … I don't wait for … because … Then I look at … The temporary credentials someone may have requested with the key …

To compare: I create the new one, place it, check and deactivate the old one, all now. I don't wait for several days of use, because someone else may be using it. Then I look at the log since yesterday. The temporary ones stay valid until they expire, or until I change the permissions. Deactivating first is also fine: ten minutes of measurements are lost.

> **Sources:** how often to rotate, the expiry and the secret manager, adapted from [Best practices for managing service account keys](https://docs.cloud.google.com/iam/docs/best-practices-for-managing-service-account-keys) and [Service account key rotation](https://docs.cloud.google.com/iam/docs/key-rotation), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: translation, trimming and our own examples. Link only, by Amazon Web Services: the order, from [Update access keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/id-credentials-access-keys-update.html); what to do if it was copied, from [What to do if you inadvertently expose an AWS access key](https://aws.amazon.com/blogs/security/what-to-do-if-you-inadvertently-expose-an-aws-access-key/). The nursery is our own.
