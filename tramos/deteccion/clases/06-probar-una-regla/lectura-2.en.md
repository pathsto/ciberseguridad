---
original: 8382ba74a7aa
---
# A rule someone else can read (8 min)

The club’s rule can be written in SQL and it runs. But another place may keep its logs in another system, with another search language. **Sigma** is an open format for writing the rule once, in a way people can understand, and then turning it into each system’s language with a converter. It’s written in YAML: text made of `field: value` lines, where the indentation says what is inside what.

## One piece per event

This piece says what creating a card is:

```yaml
title: Alta de una tarjeta
name: alta_de_tarjeta
logsource:
    product: club
    service: cuentas
detection:
    seleccion:
        accion: alta
        resultado: éxito
    excepcion:
        actor: carga-anual
    condition: seleccion and not excepcion
```

The values are the ones in the club’s table, in Spanish: `alta` is a creation and `éxito`, success.

- **`logsource`** says which logs to search. `product` and `service` are labels: whoever installs the rule links them to their tables.
- **`detection`** has groups of conditions, with whatever names you like. Inside a group, everything has to be met: it’s an “and”.
- **`condition`** combines the groups with `and`, `or` and `not`.

## Joining two events

The second piece, `apertura_del_galpon` (boathouse opening), is written the same way. To say that one followed the other you add a **correlation rule**:

```yaml
title: Tarjeta recién dada de alta que abre el galpón
correlation:
    type: temporal_ordered
    rules:
        - alta_de_tarjeta
        - apertura_del_galpon
    group-by:
        - tarjeta
    timespan: 5m
```

`temporal_ordered` asks for both things to happen, in the order of the list. `group-by` says which piece of data they have to share, here the card (`tarjeta`), and `timespan`, within what time limit.

## The same one in SQL

```sql
SELECT p.id
FROM eventos AS p
WHERE p.fuente = 'puerta' AND p.accion = 'apertura' AND p.resultado = 'éxito'
  AND EXISTS (
      SELECT 1 FROM eventos AS a
      WHERE a.fuente = 'cuentas' AND a.accion = 'alta' AND a.resultado = 'éxito'
        AND a.tarjeta = p.tarjeta
        AND strftime('%s', p.hora) - strftime('%s', a.hora) BETWEEN 0 AND 300
  );
```

- **`EXISTS (...)`** is true if the inner query finds at least one row. That way each opening comes out once, even if the card was created twice. With a `JOIN` there would be one row per creation.
- **`strftime('%s', hora)`** turns a time into seconds, so you can subtract.
- **`BETWEEN 0 AND 300`** includes both edges. The 0 also stops a later creation from counting, as it would give a negative number.

## To complete

This SQL version is missing one of the five parts, which the Sigma piece does have. Which one is it, and in which of the two queries would you put it, the outer one or the inner one? Write down your reason before going on. The answer is at the end of the practice solution.

## What Sigma leaves open

The two versions say almost the same thing. On three points, the system where the rule runs, or its converter, decides:

- **The edge.** `5m` doesn’t make clear whether exactly 300 seconds counts.
- **The missing piece of data.** The specification warns that the effect of an empty value or of `null` depends on the target system, and asks for care with `null`.
- **Upper and lower case.** In Sigma, `Alta` and `alta` are the same, unless you ask otherwise. In SQLite, `=` tells them apart.

That’s why you test the version that runs, with the cases. The Sigma one is for reading it, discussing it and taking it elsewhere.

> **Source:** adapted from [Sigma Rules Specification](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html) and [Sigma Correlation Rules Specification](https://sigmahq.io/sigma-specification/specification/sigma-correlation-rules-specification.html), version 2.1.0, by the Sigma Project, in the public domain. Changes: summary, translation and our own examples. `EXISTS`, `BETWEEN` and `=`, in [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), and `strftime`, in [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html), by the SQLite Project, in the public domain.
