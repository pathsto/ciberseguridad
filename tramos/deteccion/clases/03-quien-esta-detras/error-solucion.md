# Solución: el informe de los tres días

Las equivocadas son la **2**, la **6** y la **8**.

## Las tres equivocadas

**2. Una misma identidad no siempre es una misma persona.** **Evidencia:** la fila `mostrador (compartida)`, y la nota de `M3` en `altas.csv`: la usan Irene, Tomás y Rocío, sin anotar cuándo. Los dos eventos pueden ser de la misma persona o de dos. **Prueba mínima:** buscar otro registro que nombre a la persona en esos dos momentos. En estos datos no hay ninguno, así que lo que se espera es que sigan dudosos. **Qué hacía falta:** leer la marca, y la columna `grupo`, que dice «dudoso».

**6. La cuenta de control cuenta eventos, no comprueba identidades.** **Evidencia:** la parte 5 de la práctica. Con la hora del cambio de `fichas` mal convertida, `ingresos.log:115` pasó de Rocío a Tomás, y la cuenta siguió dando 20 filas y 20 eventos. **Prueba mínima:** repetir ese cambio, o comparar cada fila de la tabla con su papel. **Qué hacía falta:** preguntarse si la cuenta habría salido distinta de haber un error de ese tipo.

**8. Ser la última dueña no es ser la dueña a esa hora.** **Evidencia:** `M12`. La cuenta se dio de baja el 2 de diciembre a las 18:00, hora local, que son las 21:00 UTC. `base.csv:64` es del 3 a las 11:15 UTC, más de catorce horas después. Que nadie más la haya tenido es verdad, y no alcanza. **Prueba mínima:** preguntar si la baja se hizo de verdad en la base, y a qué hora. Si la cuenta quedó funcionando, cualquiera que supiera la contraseña pudo usarla. **Qué hacía falta:** mirar «hasta» también cuando el nombre tuvo un solo dueño.

## Las que se sostienen y se les parecen

- **1** es correcta: Rocío y Tomás en los ingresos (`M7`, `M10` y `M11`) y el agente en la base (`M8`).
- **3** es correcta: «desde» entra y «hasta» no, así que las 13:00:00 ya son del período de Tomás. Dice a quién se le había dado la cuenta, no quién escribió la contraseña.
- **4** se parece a la 8, porque las dos hablan de un evento fuera de período. La 4 lo deja sin unir: `D1` terminó a las 21:00 y `D2` empezó a las 22:30.
- **5** se parece a la 2. Las dos líneas son iguales, y `repite` lleva de la segunda a la primera. Puede ser una línea que se guardó dos veces, y la afirmación se queda ahí.
- **7** es correcta: `P-22` valía hasta las 14:00:00, y esa hora no entra. Quién actuó sí se sabe.
- **9** se parece a la 6 y se queda en lo que la cuenta muestra: ningún evento perdido y ninguno repetido.
