---
original: 76b9e726b6e6
---
# Three cuts: action, resource and condition (8 min)

With the table written, the policy is cut down on three sides. We use the AWS format, which is JSON: text with braces, brackets and quotes.

```json
{
  "Sid": "LeerTurnos",
  "Effect": "Allow",
  "Action": "s3:GetObject",
  "Resource": "arn:aws:s3:::vet-archivos/turnos/*"
}
```

This is one of the rules for «recordatorios». `Sid` is a name to recognise it by. `vet-archivos` is the bucket. The text that starts with `arn` is the **ARN**, the full name of a resource in AWS. This policy is attached to the program's identity, so there is no need to say whose it is.

## The action, by name

| Action | What it allows |
| --- | --- |
| `s3:GetObject` | Reading or downloading a file |
| `s3:PutObject` | Saving a file, also on top of one that already exists |
| `s3:DeleteObject` | Deleting a file |
| `s3:ListBucket` | Asking for the list of the files in a bucket |
| `s3:PutObjectAcl` | Changing who can use a file |

The asterisk `*` is a **wildcard**: it stands for any number of characters. There is another, `?`, which stands for just one. `s3:Put*` looks like “save”, and it also reaches `s3:PutObjectAcl`. That's why it is better to name each action.

## The resource, with its slash

In an ARN, the wildcard doesn't stop at slashes. `turnos/*` reaches `turnos/hoy.csv` and also `turnos/2025/marzo/hoy.csv`: for the storage, the slash is one more character in the name.

Look at what changes when it's missing:

| Resource in the rule | `turnos/hoy.csv` | `turnos-cirugia/luna.pdf` |
| --- | --- | --- |
| `…:vet-archivos/turnos/*` | yes | no |
| `…:vet-archivos/turnos*` | yes | **yes** |

Both names start the same way. The slash before the wildcard leaves the neighbour out.

## The condition, when the resource isn't enough

Asking for a list is different: you ask for it **on the bucket**, not on a file. In a rule for `s3:ListBucket`, the resource is `arn:aws:s3:::vet-archivos`, with nothing after it. And like that, the rule shows the names of everything.

The cut is made with a **condition** on a piece of data in the request. When a program asks for a list, it can say what the names have to start with. That piece of data is called `s3:prefix`:

```json
"Condition": { "StringEquals": { "s3:prefix": "turnos/" } }
```

`StringEquals` asks for the value to be equal. `StringLike` does the same, and accepts wildcards. **If the request doesn't carry that value, neither of them is met**, and the rule allows nothing. So whoever asks for the list with no prefix, to see everything, is left out.

A condition isn't always needed. It is needed when the action and the resource alone let through something the table rejects.

## A case to complete

«recordatorios» also saves the summary on the 1st, in `resumenes/`. Complete the rule on your sheet:

```json
{
  "Sid": "GuardarResumen",
  "Effect": "Allow",
  "Action": "…",
  "Resource": "arn:aws:s3:::vet-archivos/…"
}
```

The action is… because the task… The resource ends in… so that it doesn't reach…

To compare: `s3:PutObject` and `resumenes/*`. It has no `s3:GetObject`, because the program saves them and doesn't read them. It has no condition either: it doesn't ask for lists.

> **Sources**, linked only: how far a wildcard reaches, from [Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html); what happens if the request doesn't carry the value, from [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html); the condition on the prefix, from [Bucket policy examples using condition keys](https://docs.aws.amazon.com/AmazonS3/latest/userguide/amazon-s3-policy-keys.html); saving on top of a file, from [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). They are by Amazon Web Services. The examples are our own.
