---
original: 4cc1fcf3c09c
---
# Three questions for a credential (8 min)

To get into the cloud you have to show something: a password, a key, a token. That is a **credential**. Whoever shows it gets in with the identity and the permissions behind it, whoever they are.

An **access key** is the credential usually given to a program: an identifier and a secret text. It is written in a file and, in general, it is valid until someone withdraws it. The copy works just like the original.

A **temporary credential** is requested on the spot and carries its expiry. Whoever copies it can also get in, but for a while. Nobody has to find out about the copy for it to stop working.

For any credential, ask:

1. **How long does it last?** “Until someone withdraws it” is also an answer.
2. **Who else can use it if it is copied?** Look at where it is written, who reaches that place and what it allows.
3. **What replaces it?** It depends on who gets in and from where.

## What replaces each one

| Who gets in | What they should get in with |
| --- | --- |
| A person | Their own account and a second factor, in a single sign-in place. From there they receive a temporary credential |
| A program that runs **in** the cloud | The **role** of the machine or container where it runs. The provider gives it a temporary credential and renews it on its own |
| A program that runs **outside**, on a platform that issues tokens | That platform's token, which the cloud exchanges for a temporary credential |
| A program that can't do any of that | A long-lived key, looked after and with a date for changing it. It is the exception, and the reason is written down |
| An agent | The same as a program, depending on where it runs. With its own identity, even if it works for a person or another program |

A **role** is an identity with no password or key of its own: someone or something authorised takes it on for a while.

In AWS, a session requested with another platform's token lasts one hour unless you say otherwise. You can choose from 15 minutes up to the role's maximum, which goes from 1 to 12 hours.

## A solved case

**Fictional case.** In a print shop cooperative, the program «presupuestos» (quotes) runs on a virtual machine in the cloud. Its key has been in a file on the machine since 2023.

- **How long does it last?** It doesn't expire: it is valid until someone withdraws it.
- **Who else can use it?** Anyone who copies that file, or a backup that includes it, from anywhere.
- **What replaces it?** The program runs in the cloud, so it can use its machine's role. The key is deleted, and there is nothing left to store.

What about changing it every month? It improves the first answer and leaves the others the same: there is still a file to copy.

## Two programs on the same machine

The role belongs to the **machine**. If «presupuestos» and another program run together and both ask the machine for the credential, they receive the same one. Then one of them can't be given less, and the log doesn't tell them apart. For each to have its own role, they run separately: on another machine, or in containers to which the provider gives a role each.

## The emergency account

If the sign-in place fails, nobody gets in. That is why an **emergency account** is kept, one that doesn't depend on that system. Its password lasts a long time, on purpose. Other things make up for it: a second factor, being stored offline, an alert every time someone gets in, and a rehearsal to know that it works. It isn't used for daily work.

Before the check, cover the table and say from memory what replaces a key in a program in the cloud and in one outside.

> **Sources**, link only: people and programs with temporary credentials, from [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html); what a temporary credential is, from [Temporary security credentials in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp.html); a machine's role, from [Retrieve security credentials from instance metadata](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/instance-metadata-security-credentials.html); how long the session lasts, from [AssumeRoleWithWebIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRoleWithWebIdentity.html); the emergency account, from [Establish emergency access process](https://docs.aws.amazon.com/wellarchitected/latest/security-pillar/sec_permissions_emergency_process.html). They are from Amazon Web Services. The print shop, the table and the explanation are our own.
