# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. La guía y la tabla de un equipo

- **La ventaja.** Puede notar amenazas que nadie había descrito todavía: «very effective at detecting previously unknown threats». Una firma, en cambio, busca algo ya conocido.
- **Lo que puede salir mal al armar el perfil.** Una: que adentro ya haya actividad dañina, y quede como normal («Inadvertently including malicious activity as part of a profile is a common problem»). Otra: que falte algo legítimo que pasa cada tanto. La guía da el ejemplo de un mantenimiento que «occurs only once a month».
- **Fijo o móvil.** El fijo queda viejo porque la red cambia: «will eventually become inaccurate». El que se ajusta solo puede acostumbrarse a algo que crece de a poco.
- **La predicción.** El promedio da más abajo que la mediana. Lo tiran los cuatro días de fin de semana, con unos 7 a 11 mil bytes.

**Lo que esto no demuestra:** que en esta red pase alguna de esas cosas. La guía dice qué buscar.

## 2. La línea de base, a mano

| | Mediana | Mínimo | Máximo |
| --- | --- | --- | --- |
| `oficina` bytes | 2.430.906 | 7.172 | 2.914.946 |
| `oficina` destinos | 4 | 1 | 5 |
| `grabadora` bytes | 206.183.754 | 193.133.726 | 223.487.264 |
| `grabadora` destinos | 2 | 2 | 2 |

- **Horas de `oficina`:** 12 a 20. Las 12 aparecen los catorce días; las demás, diez, y diez es más que siete.
- **Horas de `grabadora`:** 13 a 20.
- **La mediana de `oficina`, paso a paso.** El séptimo valor es 2.416.694 y el octavo, 2.445.118. Suman 4.861.812, y la mitad es 2.430.906.

Los errores más comunes:

- **Tomar el séptimo o el octavo** en lugar de promediarlos.
- **No ordenar.** El medio de la lista por fecha no es la mediana.
- **Dejar afuera los fines de semana** porque «no cuentan». Puede ser una buena idea, y la parte 3 lo prueba, pero es otra línea y hay que decirlo.

**Lo que esto no demuestra:** que esos catorce días representen bien a la red.

## 3. La misma cuenta con Python, y el día 15

- `median` da 2430906.0 y `mean`, 1866531. El promedio cae 564 mil bytes más abajo.
- El renglón que decide las horas es `"horas": {h for h, n in cuantos.items() if n * 2 >= len(dias)}`: la cantidad de días con esa hora, por dos, tiene que llegar al total de días.
- **Solo días hábiles.** La mediana de bytes de `oficina` pasa a 2.614.245 y el mínimo, a 2.334.938. En destinos, el mínimo pasa de 1 a 4. En los otros equipos casi no se mueve nada, porque trabajan todos los días.
- **Un martes con un millón de bytes** quedaría dentro de la línea de catorce días y fuera de la de días hábiles. Es menos de la mitad de lo que manda un martes común, y la primera línea no lo nota. Para un martes conviene la segunda. El costo es que tiene diez días en lugar de catorce.
- **El día 15:** `mostrador` queda dentro en todo. `oficina`, fuera en destinos: 16, con un máximo de 5. `grabadora`, fuera en las tres medidas. `secado`, fuera por abajo en bytes, y le faltan las 15 y las 18. `agente` no tiene historia.

**Lo que esto no demuestra:** nada sobre las causas. El programa compara números.

## 4. De un desvío a una pregunta

| | Qué cambió | Explicación habitual | Registro | Cómo queda |
| --- | --- | --- | --- | --- |
| `grabadora` | 6.428.759.884 bytes, unas 31 veces la mediana; un destino más, `copias`; actividad a las 05 | Una copia completa programada | `tareas.txt` y `copias.log` | **Explicado** |
| `oficina` | 12 direcciones nuevas en el puerto 443, de unos 2.000 bytes cada una, a las 14 | Una actualización de programas | `actualizaciones.txt` | **Abierto** |
| `secado` | 6.580 bytes, con un mínimo de 8.050; faltan las 15 y las 18 | Estuvo apagado | `tareas.txt` | **Explicado**, según lo previsto |

Tus explicaciones pueden ser otras. Lo que importa es que el registro que elegiste pueda contradecirlas.

- **`grabadora`.** La tarea dice «día 1 de cada mes, 05:00», hacia `copias`. El registro del servidor muestra esa copia de 05:00:47 a 05:40:41, terminada bien, con 5.978.204.160 bytes de archivos. El flujo tiene 6.214.508.320 porque cuenta paquetes enteros, con sus cabeceras. Quedan cubiertos la hora, el destino y el tamaño. Además, el 1 de noviembre hubo una parecida.
- **`oficina`.** Las actualizaciones salen los miércoles a las 18, desde una sola dirección, y el 1 de diciembre no hay ninguna anotada. Esa explicación cae, y ninguna de las doce direcciones está en `destinos.txt`. No es prueba de un ataque: una página web también puede pedir cosas a muchas direcciones. Lo que sigue es mirar qué nombres consultó `oficina` alrededor de las 14 y qué programa abrió esas conexiones.
- **`secado`.** El apagado previsto, de 14 a 20, cubre justo las dos horas que faltan. La tabla dice qué estaba **previsto**. Para confirmar que ocurrió, se puede mirar si el filtro está cambiado o si el equipo anotó que se apagó. Si lo dejaste abierto por eso, también está bien.

**`agente`** se compara con su alta: necesita tres destinos y habló con cuatro. El que sobra es `copias`, a las 13:05. `copias.log` muestra que ese servidor lo rechazó por falta de permiso. Es un intento **no deseado**: su alta no pide ese destino y el servidor no le dio permiso. La causa sigue abierta: puede ser una configuración de más, un pedido mal entendido o un texto ajeno que el agente obedeció. Se mira el registro del agente a esa hora. Si lo dejaste **abierto** porque falta la causa, también está bien.

**Lo que nadie marcó.** `mostrador` manda unos 41.500 bytes todos los días, a las 06 UTC, las 3 de la mañana en el taller, a `198.51.100.77:443`. `destinos.txt` lo tiene dado de baja: es la ayuda remota de un proveedor anterior, y falta quitar el programa. Es **no deseado**. La comparación no lo mostró porque estaba en los catorce días: suma en la mediana, en los destinos y en las horas. El 1 de diciembre no cambió nada.

**Las tres trampas:**

1. `grabadora`: parecía el desvío más grave y era la copia mensual. Los catorce días van del 17 al 30, y nunca tocó un día 1.
2. `mostrador`: parecía el equipo más tranquilo y todos los días usa una conexión que está dada de baja.
3. `agente`: no se puede decir si 4,8 MB es mucho o poco, porque llegó ese día.

**El arreglo.** Una versión posible:

- **Cuándo recalcular.** `mostrador`, después de quitar el programa viejo, con días posteriores. `agente`, cuando junte dos semanas, y sin dar por bueno el pedido a `copias`. `oficina`, cuando se cierre lo del 1 de diciembre. Los otros dos, en una fecha fija o si cambia su trabajo.
- **El día 15 no se suma.** Con él, el rango de destinos de `oficina` pasaría a ser de 1 a 16, y el de bytes de `grabadora`, hasta 6.428.759.884. La próxima vez no avisaría.
- **Quién decide.** Nadia, que responde por `mostrador`, con un renglón por destino: para qué, desde cuándo y cuándo se revisa. El programa no lo decide, y que esté hace catorce días tampoco.
- **La copia del mes que viene.** Anotar qué se espera: día 1, 05 UTC, hacia `copias`, puerto 445, unos 6.200 millones de bytes. Ese día se compara contra eso, y lo demás que haga `grabadora`, contra su línea. Exceptuar al equipo entero taparía cualquier otra cosa.

**Lo que esto no demuestra:** que no haya otra conexión no deseada. La lista de destinos también puede estar equivocada o vieja.

## 5. Una ronda nueva

La ronda 5:

| | Respuesta | Qué lo decide |
| --- | --- | --- |
| A | `sin-historia` | No aparece en `historia.csv` |
| B | `bytes horas` | 3.325.046 bytes, con un mínimo de 6.650.094, y actividad a las 07, que nunca se vio |
| C | `dentro` | Bytes y destinos dentro del rango; las horas, las de siempre |
| D | `bytes destinos` | 304.263.450 bytes, con un máximo de 89.489.250; 10 destinos, con un máximo de 4 |

Las 22 de B y de C se vieron solo tres días de catorce: no son habituales, y el día 15 no estuvieron. Si `check.sh` dice «Ronda: todo coincide», tu decisión es correcta.

## 6. La fábrica de paraguas

1. **Equivocado.** 1.150 está dentro del rango solo porque el 9 hubo un envío único de 1.400. Es casi diez veces la mediana, y para el 17 no hay ninguna tarea anotada. Queda abierto.
2. **Se sostiene.** 46 supera el máximo, 44.
3. **Falta evidencia.** Una medida quedó fuera por poco, y destinos y horas están dentro. Eso también pasa sin que haya cambiado nada. Los datos no dicen si hay un problema.
4. **Equivocado.** El servidor de existencias recibió las dos cargas del 17. Lo que cambió es el camino: desde el 16 los dos están en la misma subred, y ese tráfico ya no pasa por el router, donde está el sensor.
5. **Se sostiene.** Dice solo que las medidas no cambiaron, y es así.
6. **Equivocado.** La lista le pide un solo destino, y `192.0.2.50` no es ese. Estar desde el primer día lo hace habitual, no necesario.
7. **Se sostiene.** Habló con cinco y necesita tres. No hace falta historia para decirlo: se compara con lo que necesita.

**`corte`:**

- **Qué cambió:** mandó 1.150 MB, con una mediana de 120, a tres destinos, la cantidad de siempre, y en las horas de siempre.
- **Qué hay que descartar:** que se haya vuelto a mandar el catálogo, o una parte.
- **Qué registro lo hace:** los flujos del 17 separados por destino. Si lo que sobra fue a la imprenta, sigue el registro de la imprenta o del programa que manda el catálogo. Si fue a otro destino, esa explicación cae.

**`deposito`.** Con días nuevos, la línea daría cero y diría que lo habitual es no ver nada. Sería cierto y no serviría para notar una falla. Hace falta otro lugar desde donde mirar: el registro del servidor de existencias, que muestra cada carga, o un sensor que vea esa subred.

**El orden.** Uno defendible: primero `192.0.2.50`, porque lleva por lo menos quince días, sale a internet y nadie lo pidió. Después los dos destinos de más de `corte-2`, que recién empieza y se corrige fácil, y después `corte`. `ventas`, al final. Poner primero `corte`, por la cantidad de datos, también se defiende si lo explicás.
