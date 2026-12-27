---
original: 74ca9df312d0
---
# All the rules that touch a file (8 min)

A file in the cloud isn't public or private by itself. The provider decides every time someone asks for it, and it looks at several rules together. Here you will read them in the Amazon Web Services format, AWS. Its file service is S3. Other providers use other names.

A **bucket** is the place where files are kept. Today's question is always the same: does this file reach someone outside?

## Three places to look

**1. The bucket policy.** It is a list of lines. Each one says whether it allows (`Allow`) or forbids (`Deny`), to whom (`Principal`), what (`Action`), on what (`Resource`) and, sometimes, under what condition (`Condition`). Everything starts denied: a matching `Allow` is needed, and a matching `Deny` always wins.

For someone outside, the lines that count are the ones where `Principal` is `"*"`, which means anyone. It can also be written `{"AWS": "*"}`.

**2. The access control list** (ACL). It is older and simpler: a list of permissions that each file has, separate from the policy. It gives permissions to accounts or groups, and it can't forbid. The `READ` permission on a file lets them read it. In new AWS buckets the lists come disabled, but in the ones that already existed they may still count. In this class's cases they are enabled.

The bucket also has its own list. There, `READ` lets them see the names of what is inside, not open it.

**3. The general block** (*Block Public Access*). It is a switch for the whole account: while it is on, whatever the policy or the list opens to the public doesn't count. In AWS it is four options; in this class, “on” means all four. It can also be turned on for a single bucket. Here we use only the account's.

## In what order to decide

1. Does any `Deny` reach whoever is asking? Then **it is forbidden**: the file doesn't reach them, even if the list opens it.
2. Does something open it, in the policy **or** in the list? One is enough. If nothing opens it, **there is no permission**: it doesn't reach them.
3. If something opens it, is the block on? Then today it is covered.

## A solved case

**Fictional case.** A rowing club keeps everything in `remo-ejemplo-club`. The general block is off. The policy has three lines:

```json
"Statement": [
  {
    "Sid": "Secretaria",
    "Effect": "Allow",
    "Principal": { "AWS": "arn:aws:iam::111122223333:role/secretaria" },
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::remo-ejemplo-club/*"
  },
  {
    "Sid": "Calendario",
    "Effect": "Allow",
    "Principal": "*",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::remo-ejemplo-club/carreras/*"
  },
  {
    "Sid": "ActasNo",
    "Effect": "Deny",
    "Principal": "*",
    "Action": "s3:GetObject",
    "Resource": "arn:aws:s3:::remo-ejemplo-club/carreras/actas/*"
  }
]
```

`Sid` is the label of each line: here, secretary's office, calendar and no minutes. `s3:GetObject` is reading a file. `Resource` carries the full name, and `*` is “anything that follows”. A **role**, such as `role/secretaria`, is an identity that someone uses while they work.

A person with no account asks for three files:

| File | Its access list | Does it reach them? | What decided |
| --- | --- | --- | --- |
| `carreras/marzo.pdf` | Only the club's account | Yes | `Calendario` |
| `carreras/actas/marzo.pdf` | Only the club's account | No | `ActasNo`: it wins even though `Calendario` matches |
| `inscripciones.csv` | `READ` for everyone | **Yes** | The access list |

The third one is where most people slip. The policy names only the secretary's office, and whoever reads the policy alone answers that it is closed. The list opened it.

If tomorrow they turn the general block on, all three are closed to the outside, the calendar too.

Before the check, cover the table and decide all three.

> **Sources:** the general block and its four options, from [Blocking public access to your Amazon S3 storage](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-block-public-access.html); the permissions of a list on a bucket and on a file, from [Access control list (ACL) overview](https://docs.aws.amazon.com/AmazonS3/latest/userguide/acl-overview.html); lists disabled in new buckets, from [Controlling ownership of objects and disabling ACLs for your bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/about-object-ownership.html); that a prohibition in the policy stops the request before the list is looked at, from [How Amazon S3 authorizes a request for an object operation](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-control-auth-workflow-object-operation.html). They are by Amazon Web Services, only linked and explained in our own words. The club is invented.
