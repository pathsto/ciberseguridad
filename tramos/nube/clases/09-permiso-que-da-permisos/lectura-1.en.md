---
original: e5d993815726
---
# Acting as another identity (8 min)

A permission may not name any data and still be a way to reach the data. It is enough for it to let you **act as another identity** that does read it. That is called **privilege escalation**: getting more permissions than you were given.

## What you need to remember

Three sentences about policies. Every request starts out rejected. It is accepted if an `Allow` line matches who is asking, what and on what, and a `Deny` that matches always wins. A `*` at the end of a name covers everything that starts the same way, including what is created tomorrow.

And two words. An **identity** is whoever asks: a person or a program with its own user, `user/hugo`, or a **role**, `role/pista`, which someone authorized takes for a while. Who can take a role is stated in its **trust policy**, a separate policy. It can name a person, another role or one of the provider's services, such as the one that runs machines.

## Five steps

If one identity can act as another, we draw an **arrow**. In this class we look at five ways, with the names used by Amazon Web Services, AWS:

| Step | What it allows | What it takes |
| --- | --- | --- |
| **take** | Asking for a credential of the role | The role's trust policy names you |
| **open** | Changing a role's trust policy, adding yourself and taking it | `iam:UpdateAssumeRolePolicy` on that role |
| **key** | Creating an access key for another user, and getting in with it | `iam:CreateAccessKey` on that user. Roles don't have keys |
| **machine** | Creating a machine with a role attached. What runs there asks with that role | Three things: `ec2:RunInstances`, which creates machines; `iam:PassRole` on that role, towards EC2; and the role's trust policy naming EC2, the machine service |
| **write** | Giving an identity whatever permissions you like | `iam:PutUserPolicy` or `iam:PutRolePolicy`, or `iam:AttachUserPolicy` or `iam:AttachRolePolicy`, which attach a policy already written |

`iam:PassRole` means passing a role: giving it to a service so that it works with it. Whoever creates the machine also chooses which program runs when it starts. That is why they don't need to log in to it.

None of the five says “read data”. They are all ordinary jobs: renewing keys, publishing a site, tidying up permissions.

## A worked case

**Fictional case.** A fencing club has four identities:

| Identity | Its lines |
| --- | --- |
| `user/hugo` | Allows `iam:CreateAccessKey` on `user/*` |
| `user/delia` | Allows reading the medical records |
| `role/pista` | Trust: EC2. Allows `iam:PassRole` on `*` |
| `role/fichas` | Trust: EC2. Allows reading the medical records |

1. **Does Hugo reach Delia?** Yes, with **key**: `user/*` includes that user. Hugo has no permission on the records. With the new key, Hugo asks as Delia, who does.
2. **Does Hugo reach `role/fichas`?** Not with that step. A role has no keys, and its trust policy names EC2, not Hugo.
3. **Does `role/pista` reach `role/fichas`?** No. It looks as if it does, because it can pass any role and `role/fichas` trusts EC2. One of the three things is missing: no line lets it create a machine.

The third teaches you not to be scared by a `*`. The first, not to relax because the permission is about keys.

Before the check, cover the table and say the five steps, with what each one takes.

> **Sources:** the ways of escalating by acting as another account, adapted from “Protect against privilege-escalation threats”, in [Best practices for using service accounts securely](https://docs.cloud.google.com/iam/docs/best-practices-service-accounts), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.en). Changes: translation, summary and conversion to the AWS names. The rest, only linked and in our own words, is by Amazon Web Services: passing a role, from [Grant a user permissions to pass a role](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_passrole.html); what it takes to create a machine with a role, from [Use an IAM role to grant permissions to applications](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_use_switch-role-ec2.html); what runs at start-up, from [Run commands when you launch an EC2 instance](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/user-data.html); trust, from [AssumeRole](https://docs.aws.amazon.com/STS/latest/APIReference/API_AssumeRole.html); keys, from [CreateAccessKey](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateAccessKey.html); changing permissions and trust, from [PutRolePolicy](https://docs.aws.amazon.com/IAM/latest/APIReference/API_PutRolePolicy.html). The list of five is this class's own selection. The club is invented.
