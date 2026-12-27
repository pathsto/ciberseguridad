---
original: b8d262acae1c
---
# Solution: two permissions, two tables

Your names and your number of rows can be different. What you compare is what is allowed, what is rejected and which line of the task sheet decides it. The output is from a real run, with Python 3.14.4 on Linux, on 27 December 2026.

## 1. Today's policy

It allows any storage action on any bucket and any file: also deleting, changing permissions and reading the loans.

```text
bien   guardar la copia de una noche: permitido · TodoElAlmacenamiento
FALLA  leer los préstamos de noviembre: permitido (esperaba rechazado) · TodoElAlmacenamiento
2 filas, 1 con falla
```

The row that fails, reading the November loans, isn't a mistake in the table: it shows the excess permission.

## 2. The readings

1. Which actions can be taken, on which resources and under which conditions.
2. No. It says you can start with broad permissions while you find out what is needed, and then work to reduce them.
3. It goes straight past. The asterisk stands for slashes too.
4. The slash before `test`. The pattern is `/*/test/*`, and in `1-test/` there is a hyphen in that place.

## 3. The table

```text
61 pedidos, del 2026-11-01 al 2026-11-30
  30  s3:PutObject     red-calafate-interno/copias/  (2026-11-01 a 2026-11-30)
  30  s3:ListBucket    red-calafate-interno, prefijo copias/  (2026-11-01 a 2026-11-30)
   1  s3:DeleteObject  red-calafate-interno/copias/  (2026-11-12)
```

**The two differences:**

- **Downloading backups (`s3:GetObject`) isn't there, and it goes in.** C3 says the program downloads them to restore. In November it wasn't needed. With the count it would have been removed, and the failure would show up on the day the database is damaged.
- **Deleting (`s3:DeleteObject`) is there once, and it doesn't go in.** C4 says it doesn't delete, and the changes explain that request: it was a mistake in 1.4. With the count, the permission that allowed a backup to be lost would have stayed.

A zero and a one are decided in the same way: with the task sheet.

A possible table, in `tabla-copias.json`. Its rows are, in order: saving one night's backup; saving a backup next year; listing the backups; downloading a backup to restore it; deleting a backup; changing who can see a backup; reading the November loans; reading a member's document; overwriting a catalogue file; listing the whole bucket; and listing the loans.

```json
[
  {"pedido": "guardar la copia de una noche", "accion": "s3:PutObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-12-01.dump", "espero": "permitido", "porque": "C1"},
  {"pedido": "guardar una copia del año que viene", "accion": "s3:PutObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2027-01-04.dump", "espero": "permitido", "porque": "C1"},
  {"pedido": "listar las copias", "accion": "s3:ListBucket", "recurso": "arn:aws:s3:::red-calafate-interno", "datos": {"s3:prefix": "copias/"}, "espero": "permitido", "porque": "C2"},
  {"pedido": "bajar una copia para restaurar", "accion": "s3:GetObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-11-03.dump", "espero": "permitido", "porque": "C3"},
  {"pedido": "borrar una copia", "accion": "s3:DeleteObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-11-03.dump", "espero": "rechazado", "porque": "C4"},
  {"pedido": "cambiar quién puede ver una copia", "accion": "s3:PutObjectAcl", "recurso": "arn:aws:s3:::red-calafate-interno/copias/base-2026-11-03.dump", "espero": "rechazado", "porque": "C5"},
  {"pedido": "leer los préstamos de noviembre", "accion": "s3:GetObject", "recurso": "arn:aws:s3:::red-calafate-interno/prestamos/2026-11.csv", "espero": "rechazado", "porque": "C5"},
  {"pedido": "leer el documento de una socia", "accion": "s3:GetObject", "recurso": "arn:aws:s3:::red-calafate-interno/copias-documentos/socia-0412.pdf", "espero": "rechazado", "porque": "C5"},
  {"pedido": "pisar un archivo del catálogo", "accion": "s3:PutObject", "recurso": "arn:aws:s3:::red-calafate-catalogo/publicado/libros.json", "espero": "rechazado", "porque": "C5"},
  {"pedido": "listar el depósito entero", "accion": "s3:ListBucket", "recurso": "arn:aws:s3:::red-calafate-interno", "espero": "rechazado", "porque": "C5"},
  {"pedido": "listar los préstamos", "accion": "s3:ListBucket", "recurso": "arn:aws:s3:::red-calafate-interno", "datos": {"s3:prefix": "prestamos/"}, "espero": "rechazado", "porque": "C5"}
]
```

**It stays open:** the permission to save is enough to overwrite a good backup with a bad one. That is covered with another defence, such as having the storage keep versions, and not with these rules.

## 4. The new policy

In `copias.json`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "GuardarYRestaurar",
      "Effect": "Allow",
      "Action": ["s3:PutObject", "s3:GetObject"],
      "Resource": "arn:aws:s3:::red-calafate-interno/copias/*"
    },
    {
      "Sid": "ListarCopias",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::red-calafate-interno",
      "Condition": { "StringEquals": { "s3:prefix": "copias/" } }
    }
  ]
}
```

`"Version": "2012-10-17"` is the version of the format, not the date of your policy. It was already written there.

```text
bien   guardar la copia de una noche: permitido · GuardarYRestaurar
bien   guardar una copia del año que viene: permitido · GuardarYRestaurar
bien   listar las copias: permitido · ListarCopias
bien   bajar una copia para restaurar: permitido · GuardarYRestaurar
bien   borrar una copia: no hay permiso · ninguna regla lo permite
bien   cambiar quién puede ver una copia: no hay permiso · ninguna regla lo permite
bien   leer los préstamos de noviembre: no hay permiso · ninguna regla lo permite
bien   leer el documento de una socia: no hay permiso · ninguna regla lo permite
bien   pisar un archivo del catálogo: no hay permiso · ninguna regla lo permite
bien   listar el depósito entero: no hay permiso · ninguna regla lo permite
bien   listar los préstamos: no hay permiso · ninguna regla lo permite
11 filas, 0 con falla
```

**These are also valid:**

- A tighter resource, such as `copias/base-*` or `copias/base-*.dump`: the names in C1 start and end like that. `copias/base-2026-*` isn't valid: it stops working in January.
- `StringLike` with `copias/*`. It also lets you ask for part of the list, such as `copias/base-2026-11`, which shows names that can already be seen. `copias*`, without the slash, shows the ones in `copias-documentos/`.
- One rule per action, or adding `Deny` rules. A `Deny` can be useful if tomorrow another policy gives too much permission. Here it isn't needed to pass the table.

**It isn't valid** to have a single rule with the three actions and the condition: saving and downloading don't carry `s3:prefix`, and they would be rejected.

## 5. The openings

**The policy by count** fails in two rows, one on each side: downloading a backup to restore it, and deleting a backup.

```text
FALLA  bajar una copia para restaurar: no hay permiso (esperaba permitido) · ninguna regla lo permite
FALLA  borrar una copia: permitido (esperaba rechazado) · LoQueUso
11 filas, 2 con falla
```

That night neither is noticed: saving and listing work. The restore one shows up when the database is damaged. The delete one may never show up, or may show up with another version that deletes. That's why “it worked last night” isn't enough.

**Your policy, opened one change at a time**, with this table:

| Change | Rows that fail |
| --- | --- |
| **a.** `s3:*` | deleting a backup; changing who can see a backup |
| **b.** The whole storage | reading the loans; reading a member's document; overwriting a catalogue file |
| **c.** `copias*` | reading a member's document |
| **d.** No condition | listing the whole bucket; listing the loans |

**The old policy** fails in seven rows, all of them “rejected” ones. The four “allowed” ones come out fine: on their own, they wouldn't have noticed anything.

**The only one to notice an opening**, in this table, is “reading a member's document”, with **c**. In yours there may be others: if you didn't add the row about changing permissions, “deleting a backup” is the only one that notices **a**. The document one looks like “reading the loans”, and it tests something else: the slash. If someone deletes it, `copias*` passes the whole table. It helps if the name of the row says so.

**What it shows and what it doesn't.** It shows that the table notices those four changes. It doesn't show that it notices any other, or that the provider decides the same way with other policies in play.

## 6. The agent

**The sentence.** “Read-only” doesn't say **what** is read. With that policy, the agent can read `prestamos/2026-11.csv`, with what each person borrowed, and put it in an answer to the public.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerLoPublicado",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/publicado/*"
    }
  ]
}
```

**It has no condition:** it doesn't ask for lists, and the action with the resource already leave everything else out. Naming only `libros.json` and `horarios.json` doesn't meet A1, because files will be added.

The old policy, with a possible table. Its rows are: reading the published books; reading a file that is added; reading the November loans; reading an unchecked record; changing what is published; and listing the internal bucket.

```text
bien   leer los libros publicados: permitido · SoloLectura
bien   leer un archivo que se sume: permitido · SoloLectura
FALLA  leer los préstamos de noviembre: permitido (esperaba rechazado) · SoloLectura
FALLA  leer una ficha sin revisar: permitido (esperaba rechazado) · SoloLectura
bien   cambiar lo publicado: no hay permiso · ninguna regla lo permite
FALLA  listar el depósito interno: permitido (esperaba rechazado) · SoloLectura
6 filas, 3 con falla
```

With the new one, all six come out fine. “Changing what is published” was already rejected before, and the row is needed anyway: it's the one that notices an `s3:*` on `publicado/`.

If the model gets a strange request from the public, this policy doesn't stop it from trying. It stops the storage from handing a loan to its identity.

## 7. The radio station

**The proposal is right** to stop allowing everything and to save in `programas/` (R1). **It's wrong twice:**

- **Reading `socios/correos.csv` doesn't go in**, even though it's used every night. R4: the newsletter no longer goes out and the program doesn't use what it reads. Removing it breaks nothing, because if it fails it notes that down and carries on.
- **Downloading from `programas/` and saving in `resumenes/` go in**, even though they aren't there. R2 asks for them in January, and the log is from October.

In «copias», the excess had been used once. Here it's used 31 times. The number doesn't decide in either case.

| Request | I expect | Why |
| --- | --- | --- |
| Save `programas/2026-12-28.mp3` | allowed | R1 |
| Download `programas/2026-03-02.mp3` | allowed | R2 |
| Save `resumenes/2026.mp3` | allowed | R2 |
| Read `socios/correos.csv` | rejected | R4 |
| Delete `programas/2026-03-02.mp3` | rejected | R3 |
| List the bucket | rejected | R3 |
| Download `resumenes/2025.mp3` | rejected | R2: it saves them, it doesn't download them |

**The policy**, in words: allow `s3:PutObject` on `radio-audios/programas/*` and `radio-audios/resumenes/*`; allow `s3:GetObject` on `radio-audios/programas/*`. No condition: it doesn't ask for lists.

**An opening:** in January something fails and someone puts `radio-audios/*` in the resource for downloading. The `socios/correos.csv` row notices it.

**Before January:** run the summary task by hand with a few shows and a test name in `resumenes/`. The day after the change, check that the night's show is saved and that the rejection of `socios/correos.csv` appears, which is what you expect. It remains unproven that the summary works with the whole year, and that the task sheet is complete.

Your answer is also valid if the program is first fixed so that it doesn't read the members, as long as the permission is removed. Waiting for the fix before removing it is more cautious than necessary: R4 says the program carries on.

> **Sources**, linked only, by Amazon Web Services: [Security best practices in IAM](https://docs.aws.amazon.com/IAM/latest/UserGuide/best-practices.html), [Resource](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_resource.html), [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html) and [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html). The cases and the policies are our own.
