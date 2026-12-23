---
original: f22288fba179
---
# The note about the recipe rule

Fictional case. A pastry school keeps its recipes in a database. Someone wrote a rule that raises an alert when recipes are deleted shortly after a permission change on the same host. This is the rule, exactly as it runs in SQLite. In the table, `borrar` is delete, `recetas` is recipes and `cambiar permiso` is change permission:

```sql
SELECT b.id
FROM eventos AS b
WHERE b.accion = 'borrar' AND b.objeto = 'recetas' AND b.repite IS NULL
  AND b.actor NOT IN ('limpieza', 'copias')
  AND EXISTS (
      SELECT 1 FROM eventos AS p
      WHERE p.accion = 'cambiar permiso'
        AND p.equipo = b.equipo
        AND strftime('%s', b.hora) - strftime('%s', p.hora) BETWEEN 1 AND 300
  );
```

A missing piece of data is stored as `NULL`. The rule has six tests, and all six pass. Each one starts from a permission change at 10:00:00 on the host `cocina` and adds a single deletion:

| Test | Time | Host | Actor | Object | Alert? |
| --- | --- | --- | --- | --- | --- |
| P1 | 10:04:00 | cocina | vera | recetas | Yes |
| P2 | 10:15:00 | cocina | vera | recetas | No |
| P3 | 10:04:00 | oficina | vera | recetas | No |
| P4 | 10:04:00 | cocina | limpieza | recetas | No |
| P5 | 10:04:00 | cocina | vera | turnos | No |
| P6 | 9:58:00 | cocina | vera | recetas | No |

The note that comes with the rule sounds confident. **Three of its nine statements are wrong.**

> 1. A deletion exactly 300 seconds after the permission change raises an alert.
> 2. A deletion in the same second as the permission change raises no alert.
> 3. A deletion with no actor recorded raises an alert, because it isn’t by either of the two excepted accounts.
> 4. If a deletion’s line arrives twice and the second one has `repite`, a single alert comes out.
> 5. If there were two permission changes in the previous five minutes, the deletion comes out twice.
> 6. If someone removes the host condition, P3 starts raising an alert and the tests uncover it.
> 7. If someone changes the 300 to 120, one of the six tests fails.
> 8. If someone changes the 300 to 600, one of the six tests fails.
> 9. All six tests passing doesn’t say how many alerts it will raise in a week.

For each statement, decide whether it holds. For each wrong one, write down **the evidence that refutes it** (a part of the query or a row of the table) and **the smallest test** that would show it: which event you’d load and what you expect to see. For the others, write down what supports them.
