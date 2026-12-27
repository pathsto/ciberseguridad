---
original: 3d95909c6bfc
---
# How far a wildcard reaches (8 min)

Nobody writes one line per file. People use **wildcards**:

- `*` is any number of characters, including none, and including slashes `/`;
- `?` is exactly one character.

A wildcard knows nothing about folders or intentions: it compares letters. To find out how far it reaches, write the full name of the resource under the pattern and compare from start to end.

## Three similar forms

**Fictional case.** A music school has three buckets: `musica-ejemplo-partituras` (sheet music), `musica-ejemplo-partituras-privadas` (private sheet music) and `musica-ejemplo-sueldos` (salaries).

| `Resource`, after `arn:aws:s3:::` | Reaches | Doesn't reach |
| --- | --- | --- |
| `musica-ejemplo-partituras` | The bucket itself: for example, to list what is in it | Its objects |
| `musica-ejemplo-partituras/*` | Its objects, in any folder | The bucket itself, and everything in `-privadas` |
| `musica-ejemplo-partituras*` | The bucket, its objects **and all of `musica-ejemplo-partituras-privadas`** | `musica-ejemplo-sueldos` |

People write the third one to avoid two entries, and it works: everything that had to work does. The excess gives no error. A bucket created tomorrow whose name starts the same gets in too.

That is why listing what is there (`s3:ListBucket`) is asked of the bucket, with no slash, and reading an object (`s3:GetObject`), of what is inside.

## In a `Deny` too

A broad wildcard in a `Deny` cuts too much. If the head of the school is forbidden `*sueldos*`, she can't open `musica-ejemplo-partituras/cancion-de-los-sueldos.pdf` either. And since the `Deny` always wins, adding an `Allow` with that file's exact name doesn't fix it. The `Deny` has to change.

## A case to complete

The school has these two lines in the policy of `user/hilda`, who teaches piano:

| Line | Effect | Action | Resource |
| --- | --- | --- | --- |
| `VerPartituras` | `Allow` | `s3:GetObject` | `musica-ejemplo-partituras/*` |
| `ExamenesNo` | `Deny` | `s3:*` | `musica-ejemplo-partituras/202?/examen*` |

| Hilda's request | Does `VerPartituras` match? | Does `ExamenesNo` match? | Result |
| --- | --- | --- | --- |
| Read `musica-ejemplo-partituras/2026/vals.pdf` | Yes | No: after `2026/`, `examen` doesn't follow | Allowed |
| Read `musica-ejemplo-partituras/2026/examen-final.pdf` | Yes | Yes: `?` is the `6`, and `*` is `-final.pdf` | It is forbidden |
| Read `musica-ejemplo-partituras/2026-bis/examen-final.pdf` | … | … | … |

Complete the last one on your sheet: “`VerPartituras`… because… `ExamenesNo`… because after `202` and one character the pattern asks for…”.

To compare: it is allowed. `VerPartituras` matches. `ExamenesNo` doesn't, because after the `6` it asks for a slash and there is a hyphen. If the school wanted to cover every exam, that line let one slip by.

> **Source:** what `*` and `?` do in a resource, and that `*` goes past slashes, from [IAM JSON policy elements: Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html), by Amazon Web Services. Link only, in our own words. The school and its buckets are invented.
