# Cómo leer tu resultado

Cada número da otra semana, así que la solución es la que muestra `python3 semana.py respuesta`. Esto ayuda a entender la diferencia.

| Si pasó esto | Qué mirar |
| --- | --- |
| `fuentes` falla y contaste 168 señales | Contaste filas. Una señal repetida tapa una que falta |
| `fuentes` dice que sobran horas | Tomaste un lote que llegó tarde como un hueco, o contaste `hasta` como si faltara |
| `unir` da filas de más | Faltan las fechas: `donaciones` cambió de manos a mitad de semana |
| `unir` pierde eventos | `JOIN` en lugar de `LEFT JOIN`, o falta `hasta IS NULL` |
| `cierres` rechaza un permiso | Coincide en casi todo. Compará columna por columna: identidad, equipo, acción, objeto, destino, hora |
| `cierres` dice que se te escapó la conexión | Miraste la cuenta y no la dirección. Los flujos no traen cuenta |
| `linea` discute un orden | ¿Son de relojes distintos? ¿La distancia es menor o igual que la suma de los márgenes? |
| `preguntas` dice que el hueco quedó sin decir | Contestaste «no» con una búsqueda vacía, sin mirar las señales de esas horas |

**Si el problema era del agente**, no hay fallos de clave. Hay una tanda de lecturas de `/socios/` y un número de permiso que no sirve, o ninguno. Que el permiso exista no alcanza: `P-10` es para `/fichas/`.

**La regla que falla** puede ser R1, R2 o R3. Estas son las maneras de fallar que usa el programa:

- cuenta por hora de reloj en lugar de mirar hacia atrás: calla cuando algo cruza la hora;
- mira un plazo más corto que el de la ficha;
- pide más hechos que la ficha;
- compara un dato que puede estar vacío, y pierde esas filas;
- no mira las fechas de una lista;
- une por una columna que una de las fuentes nunca trae: no avisa jamás, y todas sus pruebas esperan silencio.

Si tu prueba nueva **pasó** antes del arreglo, mostraba otra cosa. Volvé al evento que la regla calló y copiá de ahí lo que tiene de distinto: la hora, la cantidad, el dato vacío o la fecha.

**Cuánto vale un acierto.** Resolver una semana dice que pudiste con esa. Si en dos semanas de días distintos llegaste a la nota sin ayuda, con el hueco dicho y la regla corregida, estás en condiciones de tomarte la evaluación del tramo.
