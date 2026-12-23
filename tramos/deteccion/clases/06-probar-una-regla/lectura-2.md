# Una regla que otra persona pueda leer (8 min)

La regla del club se puede escribir en SQL y corre. Pero otro lugar puede guardar sus registros en otro sistema, con otro lenguaje de búsqueda. **Sigma** es un formato abierto para escribir la regla una vez, de manera que se entienda, y pasarla después a cada sistema con un conversor. Se escribe en YAML: un texto de renglones `campo: valor`, donde la sangría dice qué está adentro de qué.

## Una pieza por hecho

Esta pieza dice qué es un alta de tarjeta:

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

- **`logsource`** dice en qué registros buscar. `product` y `service` son etiquetas: quien instala la regla las enlaza con sus tablas.
- **`detection`** tiene grupos de condiciones con el nombre que quieras. Adentro de un grupo, todo se tiene que cumplir: es un «y».
- **`condition`** combina los grupos con `and`, `or` y `not`.

## Unir dos hechos

La segunda pieza, `apertura_del_galpon`, se escribe igual. Para decir que una siguió a la otra se agrega una **regla de correlación**:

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

`temporal_ordered` pide que pasen las dos cosas, en el orden de la lista. `group-by` dice qué dato tienen que compartir y `timespan`, en qué plazo.

## La misma en SQL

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

- **`EXISTS (...)`** es verdadero si la consulta de adentro encuentra al menos una fila. Así cada apertura sale una vez, aunque haya habido dos altas. Con un `JOIN` saldría una fila por cada alta.
- **`strftime('%s', hora)`** pasa una hora a segundos, para poder restar.
- **`BETWEEN 0 AND 300`** incluye los dos bordes. El 0 también impide que cuente un alta posterior, que daría un número negativo.

## Para completar

A esta versión en SQL le falta una de las cinco partes, que la pieza de Sigma sí tiene. ¿Cuál es, y en cuál de las dos consultas la pondrías, en la de afuera o en la de adentro? Escribí tu razón antes de seguir. La respuesta está al final de la solución de la práctica.

## Lo que Sigma deja abierto

Las dos versiones dicen casi lo mismo. En tres puntos decide el sistema donde corre la regla, o su conversor:

- **El borde.** `5m` no aclara si los 300 segundos justos entran.
- **El dato que falta.** La especificación avisa que el efecto de un valor vacío o de `null` depende del sistema de destino, y pide cuidado con `null`.
- **Las mayúsculas.** En Sigma, `Alta` y `alta` son lo mismo, salvo que se pida otra cosa. En SQLite, `=` las distingue.

Por eso se prueba la versión que corre, con los casos. La de Sigma sirve para leerla, discutirla y llevarla a otro lado.

> **Fuente:** adaptado de [Sigma Rules Specification](https://sigmahq.io/sigma-specification/specification/sigma-rules-specification.html) y [Sigma Correlation Rules Specification](https://sigmahq.io/sigma-specification/specification/sigma-correlation-rules-specification.html), versión 2.1.0, del Proyecto Sigma, de dominio público. Cambios: resumen, traducción y ejemplos propios. `EXISTS`, `BETWEEN` y `=`, en [SQL Language Expressions](https://www.sqlite.org/lang_expr.html), y `strftime`, en [Date And Time Functions](https://www.sqlite.org/lang_datefunc.html), del Proyecto SQLite, de dominio público.
