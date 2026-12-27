---
original: 14580bfe2a7a
---
# Ten requests and an evaluator (155 min)

The practice adds up to 155 minutes in six parts. You can stop at the end of any of them: everything stays in `trabajo/` (work). The best place is after part 3.

**Help allowed: documentation** in parts 1, 3, 4 and 5: the readings, the lab's README, the Python documentation and the linked pages. It is for looking up how something is used, not for being given the result. In parts 2 and 6, **no help**: only your notes and these instructions. Everything is free and needs no account. Only part 1 and the download use the internet.

You need Python 3.9 or later. **If a step fails, don't go on to the next one:** write down the command and the message, and look at “If something fails” in the README.

**All the cases are fictional.** The policies are files on your computer: nothing connects to AWS. Don't look for those buckets on the internet.

## 1. Three AWS pages (25 min)

1. In [How AWS enforcement code logic evaluates requests](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-denyallow.html), read the beginning and the “Deny evaluation” point.
   - What is an *implicit deny*? And an *explicit deny*?
   - What happens if a single *explicit deny* that applies is found?
2. In [Policy evaluation for requests within a single account](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic_policy-eval-basics.html), read the “Important” box and the Carlos example.
   - Carlos saves a file in the bucket that ends in `-logs`. Which line decides?
   - Then he saves it in the other one. How many of the two policies allow it? How many were needed?
   - Carlos's `Deny` says `*log*`. Would it reach a bucket called `red-calafate-catalogo`?
3. In [Condition operators](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html), read the “Important” box at the beginning.
   - If the request doesn't carry the key, what does the condition give? And if the operator is a negated one, such as `StringNotLike`?

Copy the short sentence you rely on. If a page doesn't open, go on with the others and the readings, and write down which one was missing.

**To resume:** keep the answers.

## 2. Ten requests on paper (30 min)

The **Red de Bibliotecas Populares Calafate**, an invented network of community libraries (“the Red” from here on), keeps files in the cloud. Celia Brizuela coordinates and Nahuel Ortiz looks after the systems. They use a single account, with five identities: `user/celia`, `user/nahuel` and three programs. `role/catalogo-web` is the catalogue website, `role/copias` makes the nightly backup and `role/asistente-consultas` is an agent that answers questions with what is published.

The names are in Spanish, and so are the `Sid` labels. These are the ones you will see:

| Name | Meaning |
| --- | --- |
| `copias`, `copias-viejas` | backups, old backups |
| `planillas`, `prestamos`, `turnos`, `socios` | spreadsheets, loans, shifts, members |
| `fichas`, `estado`, `publicado` | catalogue records, status, published |
| `GuardarCopias` | store backups |
| `LeerPublicado`, `ListarFichas` | read what is published, list the records |
| `TodoElAlmacenamiento`, `NoVerPrestamos` | all the storage, don't see loans |
| `LeeElCatalogoWeb`, `SinRevisarNoSale` | the catalogue website reads, nothing unreviewed goes out |
| `CeliaAdministra`, `NadieBorra` | Celia manages, nobody deletes |

These are **all** the policies in the account. `Resource` and `Principal` carry the full name.

**`identidad-copias`** (identity), attached to `role/copias`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "GuardarCopias",
      "Effect": "Allow",
      "Action": [
        "s3:PutObject",
        "s3:GetObject"
      ],
      "Resource": "arn:aws:s3:::red-calafate-copias*"
    }
  ]
}
```

**`identidad-asistente-consultas`**, attached to `role/asistente-consultas`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerPublicado",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/*",
      "Condition": {
        "StringEquals": { "s3:ExistingObjectTag/estado": "publicado" }
      }
    },
    {
      "Sid": "ListarFichas",
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::red-calafate-catalogo",
      "Condition": {
        "StringLike": { "s3:prefix": "fichas/*" }
      }
    }
  ]
}
```

`s3:prefix` is the start of the name you ask to list.

**`identidad-nahuel`**, attached to `user/nahuel`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "TodoElAlmacenamiento",
      "Effect": "Allow",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::red-calafate-*"
    },
    {
      "Sid": "NoVerPrestamos",
      "Effect": "Deny",
      "Action": "s3:*",
      "Resource": "arn:aws:s3:::*prestamos*"
    }
  ]
}
```

**`deposito-catalogo`** (bucket), attached to the bucket `red-calafate-catalogo`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeeElCatalogoWeb",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/catalogo-web" },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/*"
    },
    {
      "Sid": "SinRevisarNoSale",
      "Effect": "Deny",
      "Principal": { "AWS": "arn:aws:iam::111122223333:role/catalogo-web" },
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::red-calafate-catalogo/*",
      "Condition": {
        "StringNotEquals": { "s3:ExistingObjectTag/estado": "publicado" }
      }
    }
  ]
}
```

**`deposito-planillas`**, attached to the bucket `red-calafate-planillas`:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CeliaAdministra",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/celia" },
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::red-calafate-planillas",
        "arn:aws:s3:::red-calafate-planillas/*"
      ]
    },
    {
      "Sid": "NadieBorra",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:DeleteObject",
      "Resource": "arn:aws:s3:::red-calafate-planillas/*"
    }
  ]
}
```

And these are the requests. “Read” is `s3:GetObject`; “store”, `s3:PutObject`; “delete”, `s3:DeleteObject`; “list”, `s3:ListBucket`.

| No. | Who | Asks to | Values it carries |
| --- | --- | --- | --- |
| 1 | `role/copias` | Store `red-calafate-copias/2027-03-14.db` | — |
| 2 | `role/asistente-consultas` | Read `red-calafate-catalogo/fichas/0457.json` | `s3:ExistingObjectTag/estado` = `publicado` |
| 3 | `role/asistente-consultas` | Read `red-calafate-planillas/prestamos/2027-02.csv` | — |
| 4 | `role/copias` | Read `red-calafate-copias-viejas/2019/socios.db` | — |
| 5 | `user/nahuel` | Read `red-calafate-nahuel/manual-prestamos.pdf` | — |
| 6 | `role/catalogo-web` | Read `red-calafate-catalogo/fichas/0458.json` | None: the record has no tag |
| 7 | `role/asistente-consultas` | Read `red-calafate-catalogo/fichas/0458.json` | None: the record has no tag |
| 8 | `user/celia` | Delete `red-calafate-planillas/turnos/2026.csv` | — |
| 9 | `role/asistente-consultas` | List `red-calafate-catalogo` | `s3:prefix` = `fichas/` |
| 10 | `role/catalogo-web` | Read `red-calafate-catalogo/fichas/0457.json` | `s3:ExistingObjectTag/estado` = `publicado` |

For each one, on paper:

1. which policies touch it: the one on whoever is asking and the one on the bucket, if there are any;
2. the result: **allowed**, **it is forbidden**, **there is no permission** or **I can't evaluate this**;
3. the line that decided, by its `Sid`. Just one. If there is no permission, “none”, and beside it the line that came closest and what it was missing.

Decide by what is written, not by what you think the Red would want. **Mark the two you are least sure of.**

**To resume:** keep the sheet. Don't correct it yet.

## 3. Completing the evaluator (45 min)

1. Get the lab, if you don't have it: [download the repository as a .zip](https://github.com/pathsto/ciberseguridad/archive/refs/heads/main.zip) and unzip it. Open the terminal and go into its folder:

   ```sh
   cd ciberseguridad-main/tramos/nube/labs/02-leer-una-politica
   python3 evaluar.py preparar en
   ```

   `preparar en` (prepare, in English) creates `trabajo/`, with `evaluador.py` and three tables to complete. On Windows the command may be `py` instead of `python3`; we haven't tested it there.
2. Copy your sheet into `trabajo/diez.csv` (ten), with a text editor: in `predicted`, the result; in `line`, a single `Sid`, or “none”. Leave `explanation` empty. **Do it before programming.**
3. Open `trabajo/evaluador.py`. It answers the same question as you, and four parts are missing. Each one says `raise NotImplementedError`: replace that line with your code. Look first at `accion_coincide` (action matches), which is done and resembles gap 1.

   | Gap | Function | What it returns |
   | --- | --- | --- |
   | 1 | `recurso_coincide(sentencia, pedido)`, resource matches | `True` if any pattern in `Resource` matches `pedido["recurso"]`. Here upper and lower case matter |
   | 2 | `desconocido(sentencia)`, unknown | The name of the first element that isn't in `ELEMENTOS`, or of the first `Condition` operator that isn't in `OPERADORES`. If there is none, `None`. `sentencia` is a dictionary: `for elemento in sentencia` goes through the names. `Condition` may not be there |
   | 3 | `comparacion_cumple(operador, valores, valor)`, comparison is met | `True` or `False`. `valores` is the list in the policy; `valor`, the request's value, or `None` if it didn't come |
   | 4 | The end of `decidir(pedido, politicas)`, decide | The result and the `Sid` that decided; `SIN_PERMISO, None` if there was none |

   `sentencia` is a statement, and `pedido`, a request. These come ready made, in `piezas.py` (parts): `coincide(patron, texto)`, which understands `*` and `?`; `como_lista(valor)`, because a single value can be written without a list; and `sentencias(politicas)`, which goes through every line. The subset rule is in place too: if a policy that touches the request has something unknown, the answer is `NO_SE`, even if another line were enough to decide. That is more cautious than AWS, which does know how to read it.
4. **Before testing it**, write on paper what `StringEquals`, `StringLike` and `StringNotEquals` have to give when `valor` is `None`.
5. With all four completed, check:

   ```sh
   python3 revisar.py evaluador
   ```

   It tests it with 36 small cases. Each `FAIL` says what was expected and, if it belongs to gaps 1 to 3, which one to look at. Fix them one at a time. Any program that gives those results is valid.

   If a failure holds you up for more than 15 minutes, go back to the reading for that part: gap 1 comes from the second; gaps 2 and 3, from the third; gap 4, from the first.

**To resume:** keep `trabajo/`. **You can stop here.**

## 4. What you predicted and what you got (15 min)

1. **Predict** how many of your ten answers will match, and run:

   ```sh
   python3 evaluar.py tabla diez
   ```

   The table is also left in `trabajo/tabla-diez.txt`.
2. Where it differs, don't change `predicted`: go back to the policy, find the line and write in `explanation` what you had missed. If it has commas, it goes in double quotes.
3. Look at requests 6 and 7: it is the same record. Write why one is forbidden and the other has no permission.
4. Which answers are what the policy says and **not** what the Red would want? There may be more than one, and there is no single list. Write down which ones and what in the case makes you think so. Don't fix them.

**To resume:** keep `trabajo/`.

## 5. Four traps (20 min)

In the folder `trampas/` (traps) there are five other policies: they are proposals for the Red, and they replace the ones in part 2. Open them with the editor. `adjuntas.json` (attached) says where each one is attached.

| No. | Who | Asks to | Values it carries |
| --- | --- | --- | --- |
| 1a | `user/celia` | Read `red-calafate-celia/notas.txt` | — |
| 1b | `user/celia` | Store `red-calafate-celia/carta-a-socios.txt` | — |
| 2a | `role/copias` | Read `red-calafate-copias-viejas/2019/socios.db` | — |
| 2b | `role/catalogo-web` | Read `red-calafate-catalogo-privado/precios.csv` | — |
| 3a | `role/asistente-consultas` | Read `red-calafate-fichas/0460.json` | None: it has no tag |
| 3b | `role/asistente-consultas` | Read `red-calafate-fotos/0460.jpg` | None: it has no tag |
| 4a | `role/copias` | Read `red-calafate-planillas/prestamos/2027-02.csv` | — |
| 4b | `role/asistente-consultas` | Read `red-calafate-planillas/prestamos/2027-02.csv` | — |
| 4c | `role/copias` | The same as 4a, **tomorrow** | — |
| 4d | `role/asistente-consultas` | The same as 4b, **tomorrow** | — |

`borrador` means draft; `notas`, notes; `carta-a-socios`, letter to members; `privado`, private; `precios`, prices; `fotos`, photos.

“Tomorrow” means that a line was added to that identity's policy, `PermisoDeManana` (tomorrow's permission), which allows exactly that request.

1. Complete `trabajo/trampas.csv` before running anything.
2. Compare:

   ```sh
   python3 evaluar.py tabla trampas
   ```

3. Explain each difference on its line. Then write, on paper, one sentence per trap: what changes between `a` and `b`, and between today and tomorrow.

**To resume:** keep `trabajo/`.

## 6. The print shop (20 min)

On paper and with **no help**. A new, fictional case. These are all the policies in the account of a cooperative print shop.

**`identidad-presupuestos`**, attached to `role/presupuestos` (quotes), a program. `LeerPedidos` means “read orders”, and `SalvoReservadas`, “except restricted ones”:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "LeerPedidos",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::imprenta-ejemplo-pedidos/202?/*"
    },
    {
      "Sid": "SalvoReservadas",
      "Effect": "Allow",
      "Action": "s3:GetObject",
      "Resource": "arn:aws:s3:::imprenta-ejemplo-facturas/*",
      "Condition": {
        "StringNotEquals": { "s3:ExistingObjectTag/tipo": "reservada" }
      }
    }
  ]
}
```

**`identidad-ramiro`**, attached to `user/ramiro`. `CasiTodo` means “almost everything”:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "CasiTodo",
      "Effect": "Allow",
      "NotAction": "s3:DeleteObject",
      "Resource": "*"
    }
  ]
}
```

**`deposito-pedidos`**, attached to the bucket `imprenta-ejemplo-pedidos` (orders). `OlgaTrabaja` means “Olga works”, and `CerradosNoCambian`, “closed ones don't change”:

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "OlgaTrabaja",
      "Effect": "Allow",
      "Principal": { "AWS": "arn:aws:iam::111122223333:user/olga" },
      "Action": [
        "s3:GetObject",
        "s3:PutObject"
      ],
      "Resource": "arn:aws:s3:::imprenta-ejemplo-pedidos/*"
    },
    {
      "Sid": "CerradosNoCambian",
      "Effect": "Deny",
      "Principal": "*",
      "Action": "s3:PutObject",
      "Resource": "arn:aws:s3:::imprenta-ejemplo-pedidos/2025/*"
    }
  ]
}
```

The print shop wants `role/presupuestos` to read the current orders and **only the invoices marked as ordinary**, with the `tipo` (type) tag set to `comun`.

| No. | Who | Asks to | Values it carries |
| --- | --- | --- | --- |
| a | `role/presupuestos` | Read `imprenta-ejemplo-pedidos/2026/0031.json` | — |
| b | `role/presupuestos` | Read `imprenta-ejemplo-facturas/0088.pdf`, an invoice | None: it has no tag |
| c | `user/olga` | Store `imprenta-ejemplo-pedidos/2025/0912.json` | — |
| d | `user/ramiro` | Read `imprenta-ejemplo-pedidos/2026/0031.json` | — |
| e | `user/olga` | Read `imprenta-ejemplo-facturas/0088.pdf` | — |
| f | `role/presupuestos` | Read `imprenta-ejemplo-pedidos/2026-anulados/0004.json` | — |

1. Decide the six with the rules and the subset of the class, and copy them into `trabajo/caso.csv` (case).
2. Of the ones that are rejected, which would still be rejected if tomorrow that identity were given an `Allow` for that same request? Say why.
3. One of the six answers is not the one the print shop wants. Which one is it, and which line causes it? Write how you would change it.

Only then, compare:

```sh
python3 evaluar.py tabla caso
python3 revisar.py
```

The second command checks your evaluator and the three tables. It doesn't read whether your explanations are good, or your answers on paper: you compare those with the solution.

**To resume:** save everything before opening the solution.
