# Solución: el informe de las doce alertas

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Un cambio previsto en ese equipo no explica todo lo que pasó en ese equipo.** **Evidencia:** C1 es la copia semanal **a cargo de `copias`**, y la cuenta de AL-03 es `irene`. **Prueba mínima:** poner la columna `actor` de la alerta al lado de la columna `cuenta` del cambio. En AL-02 coinciden; en AL-03, no. Irene pudo estar mirando la copia, pero eso hay que preguntarlo. **Qué hacía falta:** recordar que la unión compara el equipo y la hora, y que la cuenta y la acción se miran después.

**5. La fecha en que se anotó no es la fecha desde la que vale.** **Evidencia:** S5 dice que `198.51.100.77` se usaba para repartir un archivo dañino desde el 7 de diciembre, y la alerta es del 8. **Prueba mínima:** `python3 amancay.py ver AL-04`. Se espera ver «señalada», con S5 y la fecha 2026-12-10. **Qué hacía falta:** separar dos preguntas. «¿Se sabía el 8?» No. «¿Estaba en uso para eso el 8, según la lista?» Sí, y es la que importa para decidir hoy.

**7. Que una cuenta falte en la lista no quiere decir que no exista.** **Evidencia:** la alerta misma: `prueba` entró a `archivos`. En `cuentas` no hay ninguna fila con ese nombre, y por eso la consulta dice «sin dato». Lo que muestran los papeles es que a la lista le falta una cuenta. **Prueba mínima:** abrir la línea `ingresos.log:447` y buscar `prueba` entre las cuentas del equipo. Mientras no se haga, tampoco hay nada que apoye un error del registro. **Qué hacía falta:** leer «sin dato» como «no lo sabemos», que acá es un motivo para mirarla y no para cerrarla.

## Las que se sostienen y se les parecen

- **1** es correcta: I5 vale hasta el 9 a las 15:00, y la alerta es del 8. Que la cuenta sea la del dueño de hoy no cambia de quién era ese día.
- **3** es correcta: de las dos filas con esa dirección, a la hora de AL-10 valía S4.
- **4** se parece a la 2, y se queda en lo que muestran los papeles: coinciden tres cosas, y dice cuál falta mirar.
- **6** se parece a la 5, porque las dos hablan de fechas de la lista. S1 venció el 1 de diciembre, y un vencimiento no es una revisión.
- **8** es correcta: «desde» entra. I6 empieza a las 15:00:00, la hora exacta del ingreso.
- **9** es correcta: C2 es de `catalogo` y aparecía en AL-07, que es de `archivos`. Las tres filas de más de la heredada eran de AL-06, AL-09 y AL-10, por otras condiciones que faltaban.
