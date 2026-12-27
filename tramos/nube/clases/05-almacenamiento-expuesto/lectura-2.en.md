---
original: 014c0df72b6a
---
# Who “anyone” is, and what is covered (8 min)

Three sentences you often hear, and what to look at in each one.

## “It asks for an account, so it's closed”

AWS comes with two ready-made groups for access lists:

| Group | Who gets in |
| --- | --- |
| `AllUsers` | Any person, with or without an account |
| `AuthenticatedUsers` | Anyone who has an AWS account, from anywhere |

The second one gets mistaken for “the people in my organization”. It isn't: it is every person who has an account with the provider, and whether someone opens one isn't up to you. That is why AWS counts both groups as public. Google has the same pair: `allUsers` and `allAuthenticatedUsers`.

## “It says asterisk, so it's open”

A `Principal` with `"*"` can carry a condition that narrows down who it reaches. Today you will see two values:

- **`aws:PrincipalOrgID`**: which organization the person asking belongs to. If the line requires yours, someone outside doesn't meet it.
- **`s3:ExistingObjectTag/estado`**: a **tag** on the file, here called `estado` (status). It is used to mark what is published.

And if the value isn't there? Someone with no account carries no organization, and a file may have no tag. Then:

- `StringEquals`, “is equal to”, **is not met**: there is nothing to compare.
- `StringNotEquals`, “is different from”, **is met**: what isn't there is also different.

With `Allow`, the first one leaves out whatever nobody marked. The second one lets it go out.

## “It's closed, I tried it”

The general block **covers, it doesn't delete**. The open line is still written there. If someone turns the block off, even for something else, the line counts again.

That is why each bucket has two answers: who it reaches today, and who it would reach without the block. Two buckets that are closed today may have nothing in common:

| | Today | Without the block |
| --- | --- | --- |
| Nothing opens it | Nobody outside | Nobody outside |
| A line opens it and the block covers it | Nobody outside | Anyone |

The block is a good second defence: it is worth keeping it on and, besides, removing the line that is too much.

Since it is for the whole account, with the block on you can't show what you do want to show either. One way out is to put what is public in a separate account, without the block, and keep nothing else there.

## A case to complete

**Fictional case.** A school's parents' association keeps three files in an account with the **general block on**. Complete the last row on your sheet:

| File | What the policy and the list say | Today | Without the block |
| --- | --- | --- | --- |
| `rifa.pdf` | `Allow`, `"*"`, with no condition | Nobody outside: the block covers it | Anyone |
| `cuotas.csv` | `Allow` only for `role/tesoreria` | Nobody outside: nothing opens it | Nobody outside |
| `becas.csv` | `Allow` only for `role/tesoreria`. In the list, `READ` for `AuthenticatedUsers` | … | … |

“Today… because… Without the block it would reach… because…”.

To compare: today, nobody outside, because the block also covers the lists. Without it, it would reach anyone who has an account with the provider. Someone with no account, no.

> **Sources:** the two groups, from [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html); what counts as public, and that removing the block reopens what it covered, from [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html); who carries the organization value, from [AWS global condition context keys](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html); what a condition gives when the value is missing, from [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html). They are by Amazon Web Services, only linked. Google's groups and the idea of separating what is public, from [Public access prevention](https://docs.cloud.google.com/storage/docs/public-access-prevention), by Google Cloud, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Changes: summary, translation and our own examples. The parents' association is invented.
