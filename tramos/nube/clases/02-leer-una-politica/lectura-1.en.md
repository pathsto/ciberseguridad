---
original: 346504f9c5a6
---
# Who, what and on what (8 min)

In the cloud, almost everything is done by asking the provider for something: storing a file, reading it, deleting it. Each **request** is accepted or rejected according to what the **policies** say: short texts that someone in your organization wrote.

Here you will read them in the format of Amazon Web Services, AWS. Other providers use other formats and other rules.

## The words you need

- **Identity:** whoever is asking. It can be a person with their user, `user/nora`, or a program. A program uses a **role**, an identity without a password of its own that is lent to it while it works: `role/turnos`.
- **Bucket:** the place where files are kept. Each file is an **object**.
- **ARN:** the full name of something in AWS. `arn:aws:s3:::veterinaria-ejemplo-fichas/toby.json` is the object `toby.json` in a bucket. S3 is the AWS file service.

## A policy from the inside

**Fictional case.** A veterinary clinic has this policy attached to `role/turnos`, the program that books appointments:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerFichas",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::veterinaria-ejemplo-fichas/*"
    },
    {
      "Sid": "CirugiasNo",
      "Effect": "Deny",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::veterinaria-ejemplo-fichas/cirugias/*"
    }
  ]
}
```

`Statement` is a list of **statements**. Each one is also called a **rule**. In this class we call it a **line**, and we name it by its `Sid`, which is just a label. Here, `LeerFichas` means “read records” and `CirugiasNo`, “no surgeries”. `Version` is the version of the language the policy is written in, not the date it was written.

| Element | Question | In `LeerFichas` |
| --- | --- | --- |
| `Effect` | Does it allow or forbid? | `Allow`. The other option is `Deny`, which forbids |
| `Principal` | Who? | It isn't there: the policy is already attached to `role/turnos` |
| `Action` | What? | Reading an object. `s3:PutObject` is storing; `s3:DeleteObject`, deleting |
| `Resource` | On what? | Everything inside the bucket. `*` means “anything” |

## How it is decided

1. **Everything starts denied.** Whatever no line names is rejected.
2. **A matching `Allow` is needed**, matching on who, what and on what.
3. **A matching `Deny` always wins.** The order doesn't matter, nor how many `Allow` lines there are.

Three requests from `role/turnos`, worked out:

| Request | Lines that match | Result |
| --- | --- | --- |
| Read `veterinaria-ejemplo-fichas/toby.json` | `LeerFichas` | **Allowed** |
| Read `veterinaria-ejemplo-fichas/cirugias/toby.json` | `LeerFichas` and `CirugiasNo` | **It is forbidden.** `CirugiasNo` decides |
| Store `veterinaria-ejemplo-fichas/toby.json` | None: `LeerFichas` is about reading | **There is no permission** |

The second is where people slip most: they find an `Allow` and stop reading. Always read every line.

## Two places where it can be

A policy is attached **to an identity** and says what it can do, or **to a bucket** and says who can do what there. The second kind carries `Principal`, with the name of whoever is asking, or `"*"`, which is anyone.

Within a single account the two are combined. **One `Allow` in either is enough**, and a `Deny` in either wins. That is why someone can have access without their own policy saying so.

Before the check, cover the last table and decide the three requests.

> **Sources:** the decision rule, from [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html), and the two places, from [Policy evaluation for requests within a single account](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html), by Amazon Web Services. They have no open licence: they are only linked, and explained in our own words. AWS names exceptions we don't use: the account root user, which starts with full access, and some resources where the permission has to be in their own policy. The veterinary clinic is invented.
