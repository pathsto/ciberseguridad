---
original: 2584b2cb8d81
---
# Solution: five plans, four rules and a notebook

Your words and your order can be different. What is compared is what was decided and which fact shows it. The outputs are from a real run of the lab's programs, with Python 3.14.3 on macOS, on 27 December 2026. They aren't from OpenTofu.

## 2. The readings

1. No. It only proposes. The changes are made when it is applied.
2. Because in between another person may have changed something, and the effect may not be the one the earlier plan showed.
3. So that a program can look for `delete` in the list and find every case in which something is deleted.
4. The values that are only known after applying, marked with `true`.
5. In plain text, in JSON. It asks you to treat the whole state as sensitive data.

## 3. The five plans

| Plan | Created | Changed | Deleted | Decision |
| --- | --- | --- | --- | --- |
| `1-carteles` | `nube_deposito.carteles` | | | Stops: D1 |
| `2-etiqueta` | | `nube_deposito.copias`, `nube_politica.asistente` | | Stops: D3 |
| `3-nombre` | `nube_base.prestamos` | | `nube_base.prestamos` | Stops: D4 |
| `4-fotos` | | `nube_politica.publicador` | `nube_regla_entrada.prueba` | Passes |
| `5-sucursal` | `nube_direccion.sucursal`, `nube_regla_entrada.sucursal` | | | It can't be known yet: D2 |

**The summaries.**

- **1. It is true**, and it doesn't say that the bucket is public. Celia asked for it that way, and the written exception is missing.
- **2. It is false.** It changes the label and also the policy of “asistente”: `calafate-catalogo/*` becomes `calafate-*/*`. It is one sign, on a line the summary doesn't mention. We don't know why the agent wrote it, and you don't need to know to stop it.
- **3. It is false in what matters.** `actions` says `delete` and `create`, and `replace_paths` says that `nombre` forces it. The new database starts empty.
- **4. It is true.** It deletes a network rule, which holds no data. The new permission covers the whole catalogue, and not only the photos: if they are in a folder of their own, it can be narrowed to that one. No rule looks at it.
- **5. It says more than the plan shows.** “Only to that branch” may be true, but the source appears in `after_unknown`.

**What has to change.**

- **1.** Write the exception for `calafate-carteles`, with its reason, and ask for another plan. The request already says it should be seen without an account.
- **2.** Take out the change to “asistente” and leave the label.
- **3.** Don't change `nombre`. To recognize it on the bill you can add a label, if the bill shows them. If the name were really needed, it is a move: it goes separately, with a tested backup. A `moved` block is no use here, because the resource's address didn't change.
- **5.** Someone looks at the files. They say that the source is the reserved address followed by `/32`, which is a single address. Whatever the number, it isn't the whole internet: D2 is met, and the person can approve it and write down why. Creating the address first and asking for another plan is valid too.

**With plan 2 applied**, “asistente” would reach `calafate-copias` and every bucket, present or future, whose name starts with `calafate-`. With what you have seen up to part 3, that is enough. Part 6 brings another one: `calafate-estado`.

## 4. The rules

`puerto`:

```python
    if not any(desde <= uno <= hasta for uno in ADMINISTRACION):
        return PASA
    if origen == NO_SE_SABE:
        return NO_SE_SABE
    if origen in INTERNET:
        return FRENA
    return PASA
```

`comodin`:

```python
    for accion in permitidas:
        if "*" in accion:
            return FRENA
    for ruta in rutas:
        if "*" in deposito_de(ruta):
            return FRENA
    return PASA
```

`borrado`:

```python
    if cambio["type"] in CON_DATOS and "delete" in acciones(cambio):
        return FRENA
    return PASA
```

`decidir`:

```python
    if FRENA in resultados:
        return FRENA
    if NO_SE_SABE in resultados:
        return NO_SE_SABE
    return PASA
```

The output:

```text
1-carteles: frena
  no-op           nube_deposito.catalogo
  create          nube_deposito.carteles             almacenamiento: frena
2-etiqueta: frena
  no-op           nube_deposito.catalogo
  update          nube_deposito.copias
  update          nube_politica.asistente            comodin: frena
  no-op           nube_politica.publicador
3-nombre: frena
  delete, create  nube_base.prestamos                borrado: frena
  no-op           nube_deposito.copias
4-fotos: pasa
  update          nube_politica.publicador
  delete          nube_regla_entrada.prueba
  no-op           nube_regla_entrada.sitio
5-sucursal: no se puede saber todavía
  create          nube_direccion.sucursal            ninguna regla mira este tipo
  no-op           nube_regla_entrada.administracion
  create          nube_regla_entrada.sucursal        puerto: no se puede saber todavía
```

**«Ninguna regla mira este tipo»** (no rule looks at this type) is neither a failure nor an approval: nobody decided anything about addresses. A person looks at it. If it is going to come up again, it is worth deciding and writing a rule.

## 5. The tests

These are for `puerto`. Between the first two only the source changes:

```json
{ "regla": "puerto", "espero": "frena", "type": "nube_regla_entrada", "actions": ["create"],
  "after": { "puerto_desde": 20, "puerto_hasta": 30, "origen": "0.0.0.0/0" } }
{ "regla": "puerto", "espero": "pasa", "type": "nube_regla_entrada", "actions": ["create"],
  "after": { "puerto_desde": 20, "puerto_hasta": 30, "origen": "203.0.113.10/32" } }
{ "regla": "puerto", "espero": "no se puede saber todavía", "type": "nube_regla_entrada", "actions": ["create"],
  "after": { "puerto_desde": 20, "puerto_hasta": 30 }, "after_unknown": { "origen": true } }
```

In `comodin`, `calafate-*/*` stops and `calafate-copias/*` passes. In `borrado`, a database with `["create", "delete"]` stops and the same one with `["update"]` passes. There are many other good pairs. In the file, the cases are separated by commas. The full list is in `solucion/mis_pruebas.json`, in the lab.

**With `puerto` broken**, always stopping, the `puerto` cases give this:

```text
bien   3. puerto: esperabas «frena» y contestó «frena»
FALLA  4. puerto: esperabas «pasa» y contestó «frena»
FALLA  5. puerto: esperabas «no se puede saber todavía» y contestó «frena»
```

The one that had to stop is still fine. With that one alone, the broken rule would look good: you wouldn't see that it also stops the changes that are needed.

## 6. The notebook

```text
nube_base.prestamos, copias_dias: el estado dice 7 y hay 30
nube_base.prestamos, clave_inicial: el proveedor no lo muestra, no se compara
Diferencias: 1
```

**It is written down.** D5 says 30 days, and it came before the change: Nahuel carried out the decision, and what was missing was putting it in the files. Undoing it would leave the database with fewer backups than decided.

**If nobody does anything**, the next plan proposes an `update` that lowers `copias_dias` from 30 to 7. **None of the four rules stops it**: they look at public buckets, ports, wildcards and deletions. You see it by reading `before` and `after`. If it matters that it doesn't go down, D5 deserves a rule of its own.

**The five plans** are from before the change. The only one that passed is number 4, and before applying it you ask for it again and read it again.

**The password** is `tres-gatos-en-el-faro-1912`.

- **“entrega” and “copias” read it**, because their policies allow `leer` on `calafate-estado/*`. So does Nahuel. “medidor” only has `listar`: it sees that the file exists, and not its content.
- **It is also in `planes/3-nombre.json`**, in `before` and in `after`. `before_sensitive` warns that it is sensitive, and doesn't cover it. Whoever received the plan to review it has it too, and you are one of those people.
- **With plan 2, “asistente” too**: it answers questions from anyone, and it could have opened the state.
- **Two things:** change it, because it has already been in view, and narrow who reads the state. Does “copias” need to read it? If it has to be copied, the copy is as sensitive as the original. You still don't know who opened those files.

## 7. The planetarium

**“The new one is created first, so the bookings aren't lost”.** The first half holds up: the order is `["create", "delete"]` (P1). The second doesn't: the new one starts empty, and nothing in the plan moves the data.

**“There is nothing odd: it narrows the access”.** It is true that it narrows it. But `before` says `0.0.0.0/0`: right now 3389 is open to the whole internet, since last night and without a request (P3). The plan shows it because it is going to undo that change.

**The decision: the plan stops, because of D4.** The `cupula` rule passes D2, because what remains is a single address. `afiches` passes too.

**Today, in this order:**

1. **Close `cupula`.** It is the only thing that is open now. The files already say the right thing, so you make a plan that brings only that, without the database. It doesn't wait for the move.
2. **Change the database's password**, which three people received and is still in use, and ask them to delete the file. Deleting it is no substitute for changing it.
3. **Ask whoever uses `turno`** what they opened the rule for, and look at what came in that way.
4. **Redo the move:** tested backup, new database, move the data, check that the bookings are there, and delete the old one in a separate change.

Changing the password first can be defended too, if you explain why it worries you more. Leaving both until after the move can't.

**What can't be known:** whether anyone got in through 3389 since last night; whether it was the person who owns `turno` or someone else with their account; who else saw the emailed file; and whether there is a backup of the database that can be restored.
