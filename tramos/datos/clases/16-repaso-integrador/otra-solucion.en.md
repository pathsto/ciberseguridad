---
original: a1222fd890c2
---
# Solution: another database, another day

This is the solution for database number **2**. With another number, `check.sh` says which field is wrong but doesn’t explain why.

## The data

**The repeated slip** is 238, on orders 3 and 6. Order 3 is made and has its withdrawal; 6 is pending. The extra is **6**. It’s the opposite of last time: the extra one has the higher number. Whoever learned “delete the first one” gets refused by the database: order 3 has a withdrawal that names it. The three without a slip are 2, 5 and 8. Orders 11 and 12 are identical and have different slips: they’re fine.

**The operation left half done.** No made order lacks its withdrawal and no pending order has one. The one that speaks up is the count per felt:

```text
codigo|compradas|quedan|salieron|tendrian_que_quedar
F1|7|7|NULL|NULL
F2|5|5|NULL|NULL
F3|24|8|18|6
F4|9|9|NULL|NULL
F5|5|5|NULL|NULL
F6|11|11|NULL|NULL
(6 filas)
```

**F3** shows 8 left, and 18 of 24 went out: there should be 6. Renata counted 6. The withdrawals are right and what is missing is the **subtraction** (`descuento`) of 2 pieces.

```sql
BEGIN;
DELETE FROM encargos WHERE id = 6 AND talon = 238 RETURNING *;
UPDATE fieltros SET quedan = quedan - 2 WHERE codigo = 'F3' AND quedan = 8 RETURNING *;
CREATE UNIQUE INDEX un_encargo_por_talon ON encargos (talon);
COMMIT;
```

The condition `quedan = 8` makes sure it isn’t subtracted twice: the second time it changes 0 rows. Writing `quedan = 6` directly is fine too.

**What can’t be known:** which order the missing subtraction belongs to. Four have a withdrawal of 2 pieces of that felt: 1, 4, 11 and 12. If you wrote one down, look for what shows it: nothing does. The repair is the same anyway.

## The permission

`informe` can delete from `salidas`: in `\dp` it has `rd` where it should have `r`. This time it’s on the table and not on a column. `bash intentar.sh informe "DELETE FROM salidas"` gives `00000`; as `agente` it gives `42501`.

```sql
REVOKE DELETE ON salidas FROM informe;
```

Does it explain the missing subtraction? No. `informe` can’t touch `fieltros`, and the withdrawals are complete.

## The copy

The **`clientes`** table is missing, and the view with it. This time there **is** an error: `encargos` has a foreign key to `clientes`, and that table doesn’t exist when restoring. `psql` exits with code 3. Because it runs with `-1`, everything is undone and `ensayo` is left empty. Without `ON_ERROR_STOP` or `-1`, the three tables would have gone in, with a message that is easy to overlook.

The difference from the first database is that nothing pointed to `salidas`, so its absence made no noise. **Whether an incomplete copy warns you depends on what is missing.** With an error you know something is wrong; without one, you don’t know anything yet.

The new copy, of the whole database, gives code `0`, and `check.sh postgres` ends with `Está todo.` (everything is there).

## Dictamen

```text
talon_repetido=238
encargo_que_sobra=6
fieltro_a_medias=F3
cambio_que_falta=descuento
rol_con_permiso_de_mas=informe
tabla_de_ese_permiso=salidas
permiso_de_mas=DELETE
tabla_que_falta_en_la_copia=clientes
```
