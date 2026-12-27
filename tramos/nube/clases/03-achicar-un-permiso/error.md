# Las notas sobre las miniaturas

Caso ficticio. Un museo chico achicó el permiso de «miniaturas», el programa que hace versiones pequeñas de sus fotos. Le pidió a un asistente unas notas para aprobar el cambio. Las notas están escritas para esta clase. **Tres de las nueve afirmaciones están equivocadas.**

**La ficha**, que describe toda la tarea:

> - **M1.** Cada noche lee las fotos nuevas de `fotos/` y guarda la versión chica de cada una en `miniaturas/`.
> - **M2.** En enero rehace todas las del año: vuelve a leer `fotos/` y guarda otra vez en `miniaturas/`, con los mismos nombres.
> - **M3.** Otro programa le pasa los nombres. No pide listas y no borra.

**El depósito** `museo-colecciones` tiene `fotos/`, con una carpeta por año; `fotos-donantes/`, con retratos de familias que piden reserva; `inventario/` y `miniaturas/`.

**La política nueva**, la única que toca a «miniaturas»:

| Regla | Permite | Sobre | Condición |
| --- | --- | --- | --- |
| **P1** | `s3:GetObject` | `museo-colecciones/fotos*` | |
| **P2** | `s3:PutObject` | `museo-colecciones/miniaturas/*` | |
| **P3** | `s3:ListBucket` | `museo-colecciones` | `StringEquals`, `s3:prefix` igual a `fotos/` |

**La tabla que corrieron.** Las cinco filas dieron lo esperado:

| Fila | Pedido | Espero |
| --- | --- | --- |
| **T1** | Leer `fotos/2026/anfora.jpg` | permitido |
| **T2** | Guardar `miniaturas/2026/anfora.jpg` | permitido |
| **T3** | Leer `inventario/2026.csv` | rechazado |
| **T4** | Borrar `fotos/2026/anfora.jpg` | rechazado |
| **T5** | Pedir la lista del depósito, sin prefijo | rechazado |

**El registro** de noviembre tiene 412 lecturas en `fotos/`, 412 archivos guardados en `miniaturas/` y ninguna lista.

> **Notas para aprobar el cambio**
>
> 1. El programa puede leer una foto de `fotos/2019/`, aunque P1 no nombre esa carpeta.
> 2. Los retratos de `fotos-donantes/` quedan fuera de su alcance: están en otra carpeta.
> 3. El programa no puede reemplazar una foto original, porque la única regla que guarda apunta a `miniaturas/`.
> 4. P3 está de más, y lo que lo muestra es la ficha, no el cero del registro.
> 5. Si el programa pide la lista sin prefijo, se rechaza porque falta el dato que mira P3.
> 6. Como las cinco filas dieron bien, la política no permite nada fuera de la ficha.
> 7. Si alguien cambia la acción de P2 a `s3:*`, T4 lo va a notar, porque prueba un borrado.
> 8. En enero va a poder guardar arriba de las miniaturas que ya existen, sin otro permiso.
> 9. Que la tabla dé bien no dice si las miniaturas salen con buena calidad, ni si salen todas las de la noche.

Para cada una que marques como equivocada, escribí **la línea que la refuta** (M, P o T) y **la prueba mínima** que lo muestra: qué fila agregarías o qué cambio harías, y qué esperás ver. Para las otras, escribí qué las sostiene. No hace falta correr nada.
