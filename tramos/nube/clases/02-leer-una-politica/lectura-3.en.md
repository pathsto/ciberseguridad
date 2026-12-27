---
original: 461d5da105e6
---
# When, and what can't be known (8 min)

A line can also carry a `Condition`: it only counts if it is met. The condition looks at **values that come with the request**, for example a tag the object has.

```json
"Condition": {
  "StringEquals": { "s3:ExistingObjectTag/estado": "publicado" }
}
```

It reads: “when the object's `estado` (status) tag is `publicado` (published)”. In this class we use three comparisons:

| Operator | It is met if | Does it use `*` and `?`? |
| --- | --- | --- |
| `StringEquals` | The value is equal | No. A `*` there is an asterisk |
| `StringLike` | The value matches the pattern | Yes |
| `StringNotEquals` | The value is **not** equal | No |

If a list has several values, one is enough for the first two; `StringNotEquals` asks that it be none of them. If there are several conditions, all of them have to be met.

## When the value doesn't come

What if the object doesn't have the tag? The request doesn't carry the value, and each operator answers something different:

- `StringEquals` and `StringLike`: **not met.** There is nothing to compare.
- `StringNotEquals`: **met.** What isn't there is not equal to `publicado`.

The effect depends on where the condition is. With a file that has no tag:

| Line | Is it met? | What happens |
| --- | --- | --- |
| `Allow` if `estado` is equal to `publicado` | No | It is not allowed |
| `Deny` if `estado` is different from `publicado` | Yes | It is forbidden |
| `Allow` if `estado` is different from `reservado` (restricted) | **Yes** | **It is allowed** |

The third looks careful and lets through everything nobody tagged.

## Two rejections that are not the same

In both cases the request is rejected today. On S3 and within a single account, the AWS error message usually says which one it was, but many programs only show “access denied”. In the policies you tell them apart like this:

- **There is no permission:** no line allows it. AWS calls it an *implicit deny*. If someone adds an `Allow` tomorrow, it goes through.
- **It is forbidden:** a `Deny` matches. AWS calls it an *explicit deny*. If someone adds an `Allow` tomorrow, it is still rejected.

If something must never happen, being rejected today is not enough: look at which of the two it is.

## When the answer is “I can't evaluate this”

AWS policies have many more elements. For example, `NotAction` means “every action except these”. In this class we read a **subset**: `Effect`, `Principal`, `Action`, `Resource` and those three conditions, on S3 and within a single account.

If a policy that touches the request has anything else, the answer is **“I can't evaluate this”**, and we say what stopped us. It is not “there is no permission”: skipping a line we don't understand could hide a `Deny`, or a huge `Allow`.

## A case to decide

**Fictional case.** A choir keeps recordings in a bucket. `role/pagina` (the website) has a single line: `Allow`, read, the whole bucket, if `sala` (room) is different from `ensayo` (rehearsal). Someone uploads a recording and forgets to tag it. Write down whether the website can read it and what you would change. The check starts there.

## To take with you

- Everything starts denied; an `Allow` is needed; a `Deny` always wins.
- Read every line of both policies: the one on whoever is asking and the one on the bucket.
- A wildcard compares letters. Whatever starts the same gets in too.
- Ask what happens if the condition's value doesn't come.
- “There is no permission”, “it is forbidden” and “I can't evaluate this” are three different answers.

> **Sources:** the operators and what they give when the value is missing, from [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html); several values and several conditions, from [Conditions with multiple context keys or values](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-logic-multiple-context-keys-or-values.html); the two rejections, from [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html); what the error message says, from [Troubleshoot access denied (403 Forbidden) errors in Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/troubleshoot-403-errors.html). They are by Amazon Web Services, only linked and in our own words. The subset and the choir belong to this class.
