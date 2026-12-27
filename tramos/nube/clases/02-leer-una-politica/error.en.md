---
original: f2f261af4fea
---
# The plant nursery's report

Fictional case. A plant nursery keeps photos and salaries in the cloud, in a single account. They asked an assistant for a report on who can do what. The report was written for this class: it is tidy and sounds sure. **Three of the nine statements are wrong:** the policies contradict them.

These are **all** the policies in the account. There are three buckets: `vivero-ejemplo-fotos` (photos), `vivero-ejemplo-fotos-familia` (family photos) and `vivero-ejemplo-sueldos` (salaries).

**`identidad-pagina`**, attached to `role/pagina`, the website. `LeerFotos` means “read photos”, and `NoBorradores`, “no drafts”:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerFotos",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::vivero-ejemplo-fotos*"
    },
    {
      "Sid": "NoBorradores",
      "Effect": "Deny",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::vivero-ejemplo-fotos/*",
      "Condition": {
        "StringEquals": { "s3:ExistingObjectTag/estado": "borrador" }
      }
    }
  ]
}
```

**`deposito-fotos`**, attached to `vivero-ejemplo-fotos`. `BrunoSube` means “Bruno uploads”:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "BrunoSube",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/bruno" },
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::vivero-ejemplo-fotos/*"
    }
  ]
}
```

**`deposito-sueldos`**, attached to `vivero-ejemplo-sueldos`. `SoloAdela` means “only Adela”, and `LaPaginaNo`, “not the website”:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "SoloAdela",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/adela" },
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::vivero-ejemplo-sueldos/*"
    },
    {
      "Sid": "LaPaginaNo",
      "Effect": "Deny",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/pagina" },
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::vivero-ejemplo-sueldos",
        "arn:aws:s3:::vivero-ejemplo-sueldos/*"
      ]
    }
  ]
}
```

“Today” is with these policies. “Tomorrow” is the same, plus a new line in that identity's policy.

> **Report**
>
> 1. The website can read a photo in `vivero-ejemplo-fotos` with the `estado` (status) tag set to `publicada` (published).
> 2. A photo in `vivero-ejemplo-fotos` with no tag can't be read by the website.
> 3. The website can also read `vivero-ejemplo-fotos-familia/cumple.jpg`.
> 4. Adela can read the salaries, even though no policy is attached to her user.
> 5. Bruno can download again the photos Bruno uploaded to `vivero-ejemplo-fotos`.
> 6. Adela can't delete a salaries file.
> 7. If tomorrow the website is given an `Allow` to read the salaries, it will be able to read them.
> 8. If tomorrow Bruno is given an `Allow` to read the salaries, he will be able to read them.
> 9. If `LaPaginaNo` were deleted today, the website would still be unable to read the salaries.

For each statement you mark, write **the line that refutes it**, or the one that is missing, **why**, and **how you would write it correctly**. For the others, what supports them.

Decide on paper first. Then, if you did the practice, look for **the smallest test** of each mistake with your evaluator. For example, for number 1:

```sh
python3 evaluar.py pedir vivero role/pagina s3:GetObject \
  vivero-ejemplo-fotos/rosal.jpg s3:ExistingObjectTag/estado=publicada
```

Without the last value, the object has no tag. With `--con-permiso` at the end, it is “tomorrow”. Number 9 would need a file to be changed: paper is enough.
