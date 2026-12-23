# Lo que el registro no cuenta

## Silencios

El registro de la guardería está bien hecho: ni `app` ni `agente` lo pueden tocar. Igual hay cosas que no cuenta:

| Qué pasó | ¿Queda anotado? | Por qué |
| --- | --- | --- |
| Alguien leyó los teléfonos | No | El trigger salta con `INSERT`, `UPDATE` y `DELETE`. Una lectura es un `SELECT` |
| Un cambio que terminó en `ROLLBACK` | No | `ROLLBACK` deshace todo lo hecho desde `BEGIN`, también la anotación |
| `duena` vació la tabla con `TRUNCATE` | No | `TRUNCATE` borra todo junto y no hace saltar un trigger por fila |
| `duena` apagó el trigger, cambió un riego y lo prendió | No | Es su tabla: puede apagarlo |
| `duena` corrigió una fila de `cambios` | No | También es suya |
| Olga cambió un riego desde la página | A medias | Dice `app`. Ramiro entra por la misma página y también es `app` |

Las filas de `duena` valen también para el **superusuario**, el rol que administra PostgreSQL y no pasa por los permisos. No hay registro dentro de una base que frene a quien manda en esa base.

## Un número que falta

En la primera lectura, los números de `cambios` saltaban del 2 al 4. ¿Alguien borró la 3? Puede ser. Pero hay otra explicación: un cambio que terminó en `ROLLBACK`. La anotación se deshace y su número no se vuelve a usar.

**Un número que falta no prueba que se haya borrado algo.** Y una lista sin saltos no prueba que esté completa: con el trigger apagado no se gasta ningún número.

## Un cambio que no encaja

Hay una señal mejor. Mirá las anotaciones de otro árbol, en otro momento:

```text
 id |  rol   | arbol | riego_antes | riego_despues 
----+--------+-------+-------------+---------------
 14 | app    |     1 |           2 |             5
 19 | agente |     1 |           9 |             4
```

La 14 lo dejó en 5 y la 19 lo encontró en 9. Entre las dos, alguien lo cambió de 5 a 9 y el registro no lo cuenta. Eso sí queda probado: hubo al menos un cambio sin anotar, o alguien tocó el registro. No queda probado quién fue, ni cuándo exactamente, ni que haya sido con mala intención. Sí se achica la lista: `app` y `agente` no pueden apagar el trigger ni tocar `cambios`.

Al revés no vale. Que todo encaje no prueba que no falte nada: quien puede apagar el trigger puede cambiar un valor y volver a dejarlo como estaba, y quien puede escribir en `cambios` puede hacer que encaje.

## Qué se hace con eso

- **Que nadie trabaje con el rol dueño.** Los programas entran con roles que solo pueden lo necesario.
- **Una copia del registro fuera del alcance de quien administra la base.** Si alguien cambia uno, no coinciden.
- **Que el programa sepa quién es quién.** La base ve `app`; la página sabe si entró Olga o Ramiro, y es ella la que tiene que anotarlo.
- **Que nadie entre con el rol de otro.** Si `app` y `agente` comparten una contraseña, `rol` ya no dice mucho.
- **Si hace falta saber qué se leyó,** se busca en otro lado. El servidor puede anotar las órdenes que recibe, con la opción `log_statement`, pero la documentación avisa que ahí pueden quedar datos sensibles y hasta contraseñas.

## Para llevarte

- Una tabla dice cómo están las cosas. Un registro dice cómo llegaron ahí: cuándo, quién, qué fila, qué había antes y qué quedó.
- Un registro sirve en la medida en que quien cambia los datos no lo pueda cambiar. Siempre queda alguien que puede: decí quién es.
- Para reconstruir un valor, retrocedé desde hoy y controlá que cada «después» sea el «antes» de la siguiente. Después comparalo con algo que no salga del registro.
- Antes de concluir «no pasó», preguntate si, de haber pasado, habría quedado anotado.

> **Fuentes:** qué hace saltar un trigger, de [CREATE TRIGGER](https://www.postgresql.org/docs/17/sql-createtrigger.html); lo que puede el dueño, de [Privileges](https://www.postgresql.org/docs/17/ddl-priv.html) y de «DISABLE/ENABLE TRIGGER» en [ALTER TABLE](https://www.postgresql.org/docs/17/sql-altertable.html); los números que no se reutilizan, de [Sequence Manipulation Functions](https://www.postgresql.org/docs/17/functions-sequence.html); `log_statement`, del §19.8 en [Error Reporting and Logging](https://www.postgresql.org/docs/17/runtime-config-logging.html). Es documentación de PostgreSQL 17, en inglés, © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: síntesis y caso propio. Proteger el registro y cuidar quién llega a él, de «Protection» en [Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción y síntesis.
