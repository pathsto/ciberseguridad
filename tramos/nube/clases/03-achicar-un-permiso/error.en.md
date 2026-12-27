---
original: cc929dbcb494
---
# The notes about the thumbnails

Fictional case. A small museum cut down the permission of «miniaturas» (thumbnails), the program that makes small versions of its photos. It asked an assistant for some notes to approve the change. The notes were written for this class. **Three of the nine statements are wrong.**

**The task sheet**, which describes the whole task:

> - **M1.** Every night it reads the new photos in `fotos/` and saves the small version of each one in `miniaturas/`.
> - **M2.** In January it redoes all of the year's: it reads `fotos/` again and saves again in `miniaturas/`, with the same names.
> - **M3.** Another program gives it the names. It doesn't ask for lists and doesn't delete.

**The bucket** `museo-colecciones` has `fotos/`, with one folder per year; `fotos-donantes/`, with portraits of donor families who ask for privacy; `inventario/` and `miniaturas/`.

**The new policy**, the only one that affects «miniaturas»:

| Rule | Allows | On | Condition |
| --- | --- | --- | --- |
| **P1** | `s3:GetObject` | `museo-colecciones/fotos*` | |
| **P2** | `s3:PutObject` | `museo-colecciones/miniaturas/*` | |
| **P3** | `s3:ListBucket` | `museo-colecciones` | `StringEquals`, `s3:prefix` equal to `fotos/` |

**The table they ran.** The five rows gave what was expected:

| Row | Request | Expected |
| --- | --- | --- |
| **T1** | Read `fotos/2026/anfora.jpg` | allowed |
| **T2** | Save `miniaturas/2026/anfora.jpg` | allowed |
| **T3** | Read `inventario/2026.csv` | rejected |
| **T4** | Delete `fotos/2026/anfora.jpg` | rejected |
| **T5** | Ask for the bucket's list, with no prefix | rejected |

**The November log** has 412 reads in `fotos/`, 412 files saved in `miniaturas/` and no lists.

> **Notes for approving the change**
>
> 1. The program can read a photo in `fotos/2019/`, even though P1 doesn't name that folder.
> 2. The portraits in `fotos-donantes/` are out of its reach: they are in another folder.
> 3. The program can't replace an original photo, because the only rule that saves points to `miniaturas/`.
> 4. P3 is unnecessary, and what shows it is the task sheet, not the zero in the log.
> 5. If the program asks for the list with no prefix, it is rejected because the value P3 looks at is missing.
> 6. As the five rows came out fine, the policy allows nothing outside the task sheet.
> 7. If someone changes the action of P2 to `s3:*`, T4 will notice, because it tests a deletion.
> 8. In January it will be able to save on top of the thumbnails that already exist, with no other permission.
> 9. The table coming out fine doesn't say whether the thumbnails have good quality, or whether all of the night's come out.

For each one you mark as wrong, write **the line that refutes it** (M, P or T) and **the smallest test** that shows it: which row you would add or which change you would make, and what you expect to see. For the others, write what supports them. You don't need to run anything.
