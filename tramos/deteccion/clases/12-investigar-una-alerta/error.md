# El informe de las dos alertas

Caso ficticio. Alguien preparó este informe para Rocío con los registros de tu práctica: AL-31, AL-34 y la ficha de las cuatro fuentes. Está ordenado y suena seguro. **Tres de las nueve afirmaciones están equivocadas:** los registros las contradicen, o lo que citan no alcanza para lo que afirman.

Para cada afirmación, decidí si se sostiene. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** (una fila, una cuenta o una regla de la biblioteca) y **la prueba mínima** que lo resolvería: qué mirarías y qué esperás ver. Para las otras, escribí qué las sostiene.

> **Qué pasó con AL-31 y AL-34**
>
> 1. En AL-31, el permiso `P-56` no descarta por sí solo una tarea nueva: muestra un permiso para el catálogo, y no dice si hubo otro.
> 2. En AL-31, el pedido por los 340 archivos de `/socios/` lo hizo el programa del agente: está en `agente.log:229`.
> 3. En AL-31 no fue otra persona desde otro equipo: `lecturas.log:300` salió de `10.4.1.40`, y con esa línea alcanza.
> 4. En AL-34, el texto ajeno no causó las lecturas: es el único que el agente leyó ese día, y llegó más de un cuarto de hora después.
> 5. En AL-34 se equivocó la regla: la lectura estaba permitida.
> 6. AL-31 es un problema real aunque no se sepa quién escribió el texto, porque se leyó una carpeta sin permiso para ella.
> 7. En AL-31, buscar permisos desde las 00:00 del 19 ya descartaba una tarea nueva: da cero filas, con todas las señales.
> 8. Las seis señales que faltan de `ingresos` en `bibliobus` no cambian ninguna de las dos salidas.
> 9. En AL-34, la fila del texto ajeno no ayuda a elegir entre las cuatro explicaciones, porque dice lo mismo de todas.

Con este informe alguien va a decidir qué permiso se corta.
