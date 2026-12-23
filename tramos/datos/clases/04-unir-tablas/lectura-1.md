# Dos tablas y una condición

## Dos listas que no se conocen

Caso ficticio. Una agrupación de aficionados a la astronomía les presta telescopios a sus socios. Guarda dos **tablas** en una base de datos. Una tabla es una lista con columnas fijas, donde cada fila dice un hecho. Esta es `socios`, tal como la muestra la consola de SQLite:

```text
┌────────┬────────┐
│ numero │ nombre │
├────────┼────────┤
│ 11     │ Nadia  │
│ 12     │ Bruno  │
│ 13     │ Inés   │
└────────┴────────┘
```

Y esta es `prestamos`:

```text
┌────┬───────────────┬───────┐
│ id │    equipo     │ socio │
├────┼───────────────┼───────┤
│ 1  │ Reflector 114 │ 11    │
│ 2  │ Refractor 70  │ 12    │
│ 3  │ Binoculares   │ 11    │
│ 4  │ Trípode       │ NULL  │
│ 5  │ Refractor 90  │ 19    │
└────┴───────────────┴───────┘
```

La columna `socio` dice **a quién** se le prestó, con su número. El nombre está en la otra tabla. En dos filas hay algo raro:

- El préstamo 4 tiene `NULL`: nadie anotó a quién. `NULL` quiere decir «no se sabe».
- El préstamo 5 dice 19, y en `socios` no hay ningún 19. Esta base no tiene una regla que lo impida.

La pregunta de hoy parece simple: ¿quién tiene cada equipo?

## Primero, todas las parejas

Para contestar hay que juntar filas de las dos tablas. Una **unión** (*join*) hace eso. La forma más fácil de entenderla es en dos tiempos: armar todas las parejas posibles y quedarse con las que cumplen una condición.

Una consulta se escribe con `SELECT`, que dice qué columnas querés, y `FROM`, que dice de dónde salen:

```sql
SELECT p.id, p.equipo, p.socio, s.numero, s.nombre
FROM prestamos AS p
JOIN socios AS s;
```

`AS p` le pone un nombre corto a la tabla, y `p.id` es la columna `id` de esa tabla. Esta consulta no tiene condición, así que cada préstamo sale con cada socio: 5 × 3 = 15 filas. Estas son las tres primeras:

```text
│ 1  │ Reflector 114 │ 11    │ 11     │ Nadia  │
│ 1  │ Reflector 114 │ 11    │ 12     │ Bruno  │
│ 1  │ Reflector 114 │ 11    │ 13     │ Inés   │
```

Solo la primera dice algo cierto. SQLite no sabe qué significa cada columna: hay que decirle qué parejas valen.

## Después, la condición

`ON` lleva la condición. Quedan solo las parejas donde es verdadera:

```sql
SELECT p.id, p.equipo, p.socio, s.numero, s.nombre
FROM prestamos AS p
JOIN socios AS s ON p.socio = s.numero;
```

```text
┌────┬───────────────┬───────┬────────┬────────┐
│ id │    equipo     │ socio │ numero │ nombre │
├────┼───────────────┼───────┼────────┼────────┤
│ 1  │ Reflector 114 │ 11    │ 11     │ Nadia  │
│ 2  │ Refractor 70  │ 12    │ 12     │ Bruno  │
│ 3  │ Binoculares   │ 11    │ 11     │ Nadia  │
└────┴───────────────┴───────┴────────┴────────┘
```

Esto es un **INNER JOIN**. Se puede escribir `INNER JOIN` o `JOIN` a secas: es lo mismo.

## Contar con flechas

En papel no hace falta escribir las 15 parejas. Dibujá una **flecha** de cada préstamo a cada socio que cumple la condición:

| Préstamo | `socio` | Flechas |
| --- | --- | --- |
| 1 | 11 | una, a Nadia |
| 2 | 12 | una, a Bruno |
| 3 | 11 | una, a Nadia |
| 4 | `NULL` | ninguna |
| 5 | 19 | ninguna |

**Cada flecha es una fila del INNER JOIN.** Tres flechas, tres filas.

Mirá qué pasó con los otros dos:

- **El 4 no tiene flecha** porque `NULL = 11` no es verdadero ni falso: no se sabe. `ON` deja pasar solo lo verdadero.
- **El 5 no tiene flecha** porque ningún socio tiene el 19.
- **Inés tampoco aparece**, porque ninguna flecha llega a ella.

La consulta no avisó nada de esto. No hubo un error ni un mensaje: el resultado se ve completo. Las filas siguen en sus tablas, pero quien lea solo este resultado va a creer que hay tres préstamos.

> **Fuente:** la idea de empezar por todas las combinaciones y filtrar con `ON` está adaptada de [Combining Data](https://swcarpentry.github.io/sql-novice-survey/07-join.html), de Software Carpentry, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: otro caso, flechas para contar y filas sin pareja. Que `JOIN` e `INNER JOIN` son lo mismo y que `ON` deja solo lo verdadero, de los §§2.1 y 2.2 de [SELECT](https://www.sqlite.org/lang_select.html), documentación de SQLite, dominio público. El caso y las tablas son propios.
