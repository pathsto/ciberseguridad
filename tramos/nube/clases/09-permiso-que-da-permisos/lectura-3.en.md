---
original: da83425fe4ed
---
# Cutting the path and not the work (8 min)

Once you have found the path, you have to choose which line to change. The good candidate is the one that **gives more than the task asks for**. There you can narrow it down without anyone having to stop working.

## Three attempts on the same line

**Fictional case.** In a diving club, `role/tienda` publishes the shop: it creates a new machine and gives it `role/vidriera`. For that it has `ec2:RunInstances` and `iam:PassRole` on `*`. The medical certificates are read by `role/medico`, which also trusts EC2. So `role/tienda` reaches the certificates with the **machine** step.

| Attempt | Does it cut today? | And tomorrow? |
| --- | --- | --- |
| Forbid `role/tienda` from reading the certificates | **No.** The machine makes the request, with `role/medico`. The prohibition belongs to another identity | No |
| Forbid it from passing `role/medico` | Yes | **No.** If `role/medico-2` is created, it can pass that one too |
| Allow it to pass only `role/vidriera` | Yes | Yes: what is created later isn't included |

The third one names **what it can do**, instead of what it can't. It also says to which service:

```json
{
  "Sid": "PonerRol",
  "Effect": "Allow",
  "Action": "iam:PassRole",
  "Resource": "arn:aws:iam::111122223333:role/vidriera",
  "Condition": {
    "StringEquals": { "iam:PassedToService": "ec2.amazonaws.com" }
  }
}
```

`role/tienda` keeps one arrow, to `role/vidriera`. That's fine: it is its job, and it ends at the shop window.

Naming isn't always enough. If `role/vidriera` could read the certificates or take another role, the path would go on. That is why after each change you run **two things** again: the walk, to see whether it was cut, and the task table, to see whether everything still works.

## Whoever reaches everything

Someone has to create identities and give permissions. That identity reaches everything, and there is no line to cut without leaving the account with nobody to administer it. You don't hide it: you write it down, and ask for something in return.

- **A separate account.** For email and daily work they use another one, with few permissions. That way, an everyday slip doesn't hand over the whole account.
- **A second factor**, preferably with a physical key or a passkey, the credential your device keeps.
- **Logging and an alert.** What changed is recorded, somewhere that identity can't delete it alone, and another person gets an alert.
- **Nobody else reaches it.** Whoever can create a key for the administrator is already an administrator.

None of this takes power away. It makes it harder for someone else to use it, and easier to find out.

## What “it doesn't reach” doesn't say

The walk looks at five steps and the lines you gave it. It doesn't see, for example:

- other services that also receive a role, or other ways of changing permissions;
- whoever gets into a machine that is **already running**, or changes the program that runs on it: they use its role without creating anything;
- two people who work together.

The sentence you can support is “with these files and these five steps, it doesn't reach”.

## A case to decide

In the same club, `user/ema` renews the key of `user/sensor-tanque`, the air tank meter. The line allows `iam:CreateAccessKey` on `user/*`, and `user/lola` handles the accounts. Write down what you would change and what you would run again. The check starts there.

## To take with you

- A permission that doesn't name data can reach it if it lets you act as another identity.
- An arrow isn't a fault. Follow it to the end.
- You cut by naming what the task needs, not by forbidding what looks scary today.
- After each cut, the walk and the tasks.
- Whoever administers reaches everything: write it down and ask for something in return.

> **Sources:** the separate account, the second factor, the physical key and the alert, adapted from [Super administrator account best practices](https://docs.cloud.google.com/resource-manager/docs/super-admin-best-practices), and whoever gets into a machine with an attached account, from [Best practices for using service accounts securely](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: translation, summary and our own examples. Limiting which role is passed and to which service, from [Grant a user permissions to pass a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html) and [IAM condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_iam-condition-keys.html); passkeys, from [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), by Amazon Web Services, only linked. The club is invented.
