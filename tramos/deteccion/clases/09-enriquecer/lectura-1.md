# El contexto también tiene fuente y fecha (9 min)

**Caso ficticio.** En un taller de bicicletas llegó esta alerta. Hoy es 5 de junio de 2026:

```text
id  hora                  regla                   equipo  cuenta
B7  2026-06-03T14:20:00Z  ingreso poco habitual   caja    omar
```

¿Es para preocuparse? Con esos datos no se sabe. Falta de quién es `caja`, qué se guarda ahí y qué hace Omar en el taller. Sumarle esos datos a la alerta se llama **enriquecer** (*enrichment*). El NIST, el instituto de estándares de Estados Unidos, lo recomienda al analizar eventos: pone como ejemplo el inventario de equipos.

El inventario del taller dice:

| id | equipo | dueño | importancia | desde | hasta | anotado |
| --- | --- | --- | --- | --- | --- | --- |
| N1 | caja | Nilda | media | 2026-01-10T12:00:00Z | 2026-06-03T18:00:00Z | 2026-01-10 |
| N2 | caja | Omar | alta | 2026-06-03T18:00:00Z | | 2026-06-03 |

## El caso, resuelto

1. **Buscar por el equipo.** Hay dos filas para `caja`.
2. **Elegir la que valía a la hora del evento.** A las 14:20 valía N1. «Desde» entra y «hasta» no; un «hasta» vacío quiere decir que sigue vigente. N2 empieza casi cuatro horas después.
3. **Anotar el dato, de dónde salió y de cuándo es:**

```text
dato         valor  fuente  fecha
dueño        Nilda  N1      2026-01-10
importancia  media  N1      2026-01-10
```

Con el inventario de hoy habría quedado «Omar entró a la computadora de Omar», y nadie la miraría dos veces. Con el dato de ese momento queda «la cuenta de Omar entró a la computadora de Nilda». Puede tener una explicación simple, como que estaba preparando el pase. Pero esa es una pregunta para hacer, y el otro texto la borraba.

El dueño de hoy también sirve, para otra cosa: saber a quién llamar ahora. Si hace falta, va aparte y dicho así.

La **fuente** permite volver al papel y corregirlo. La **fecha** dice cuánto confiar: un dueño anotado en enero puede haber cambiado sin que nadie lo escribiera.

## Lo que no está también se escribe

Otra alerta nombra a `tablet-9`, que no figura en el inventario. ¿Qué importancia lleva?

Lleva **«sin dato»**, y al lado dónde se buscó y hasta qué día está al día ese papel. Poner «baja» sería inventar, y en la peor dirección: un equipo que nadie anotó es uno del que no se sabe quién lo cuida ni qué guarda. Dejarlo vacío tampoco alcanza, porque no se distingue de «nadie lo buscó».

Lo mismo vale si el equipo está y la celda de la importancia quedó en blanco.

## Sumar sin multiplicar

En SQL, cada papel se une con un `LEFT JOIN`, que conserva la alerta aunque no encuentre pareja. Las fechas van en `ON`:

```sql
FROM alertas AS a
LEFT JOIN inventario AS i
    ON i.equipo = a.equipo
    AND i.desde <= a.hora
    AND (i.hasta IS NULL OR a.hora < i.hasta)
```

Sin las dos últimas condiciones, B7 encontraría N1 y N2, y saldría dos veces. Por eso, después de cada unión se cuenta: **si entraron doce alertas, salen doce filas, una por alerta.** Si dos filas de un papel valen a la vez, primero se resuelve eso en el papel, o se juntan en una sola antes de unir.

Contá las filas y también los id distintos: si una alerta se pierde y otra sale dos veces, las filas siguen siendo doce y los id, once. Las dos cuentas juntas encuentran alertas repetidas y perdidas. No dicen si el dato es el correcto: con el inventario de hoy también salen doce.

Antes del chequeo, tapá el texto y decí de memoria qué tres cosas se anotan de cada dato, y qué se escribe cuando no hay ninguno.

> **Fuente:** sumar al análisis información de contexto actualizada, como el inventario de equipos, de la recomendación R1 de DE.AE-07 en la [SP 800-61r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-61r3.pdf) del NIST, dominio público en Estados Unidos. Cambios: resumen en español. Anotar la fuente y la fecha, el «sin dato» y el taller son propios de esta clase.
