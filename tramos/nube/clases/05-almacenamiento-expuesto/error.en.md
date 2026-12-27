---
original: b03459e247e0
---
# The radio station's report

Fictional case. A community radio station keeps files in the cloud. They asked an assistant for a report on what reaches someone outside. The report was written for this class: it is tidy and sounds confident. **Three of the nine statements are wrong:** the station's rules or the class's rules contradict them.

The station has two accounts with the same provider: **sitio** (site), with the general block **off**, and **archivo** (archive), with the block **on**. These are **all** the rules of each bucket. All the lines are about reading (`s3:GetObject`) any file in the bucket.

| Bucket and account | File and tags | Policy | The file's access list |
| --- | --- | --- | --- |
| `radio-ejemplo-programas` (shows), sitio | `2027/03-01.mp3`, `estado` (status) set to `emitido` (aired) | `LoEmitido` (what has aired): `Allow`, `"*"`, if `estado` is equal to `emitido` (`StringEquals`) | Only the account itself |
| `radio-ejemplo-notas` (features), sitio | `entrevista.mp3` (interview), no tag | `Edicion` (editing): `Allow`, `role/edicion` | The account itself, and `READ` for `AuthenticatedUsers` |
| `radio-ejemplo-musica` (music), sitio | `cesiones.pdf` (rights transfers), no tag | `Escuchar` (listen): `Allow`, `"*"`. `SoloLibre` (only free): `Deny`, `"*"`, if `tipo` (type) is different from `libre` (free) (`StringNotEquals`) | Only the account itself |
| `radio-ejemplo-oyentes` (listeners), archivo | `telefonos.csv` (phone numbers), no tag | `Edicion`: `Allow`, `role/edicion` | The account itself, and `READ` for `AllUsers` |
| `radio-ejemplo-facturas` (invoices), archivo | `2027-02.pdf`, no tag | `Edicion`: `Allow`, `role/edicion` | Only the account itself |

> **Report**
>
> 1. Anyone can open the 1 March show, with or without an account, because it has the tag the line asks for.
> 2. Today nobody outside reaches `cesiones.pdf`: one line allows it and another forbids it.
> 3. Outside the station, nobody can open `entrevista.mp3`, because the list asks people to identify themselves.
> 4. If they turn off the block of the archivo account, `telefonos.csv` and `2027-02.pdf` are left open.
> 5. If tomorrow they upload to `radio-ejemplo-programas` a show with no tag and with the list only for the account itself, it won't reach anyone outside.
> 6. Today `telefonos.csv` doesn't reach anyone outside, even though its access list gives `READ` to `AllUsers`.
> 7. If they give `cesiones.pdf` the tag `tipo` set to `libre`, anyone will be able to open it.
> 8. A signed URL to `2027-02.pdf` that is in force, made by someone in editing, is no use to a listener with no account: the block stops it.
> 9. The service encrypting `telefonos.csv` on the disk, with its own keys, doesn't change who it reaches.

For each statement you mark, write **the rule that refutes it**, **why**, and **how you would write it correctly**. For the others, what supports them.

Decide on paper first. Then, if you did the practice, look for **the smallest test** of each mistake that can be tested with your program. The buckets are in the `radio/` folder. For example, for number 1:

```sh
python3 evaluar.py mirar radio radio-ejemplo-programas
```

With `--sin-bloqueo`, it answers as if the block were off. With `--sin-etiqueta` or `--etiqueta tipo=libre`, as if the file had those tags.
