# Solución: las notas del club de planeadores

Las equivocadas son la **3**, la **6** y la **8**.

## Las tres equivocadas

**3. El 8000 escucha en todas las direcciones.** El silencio existió, pero no dice dónde escucha el programa. **Evidencia:** el renglón `*:8000`. Si escuchara solo en la propia máquina diría `127.0.0.1`, como el 3306. Y si el pedido hubiera llegado y nadie escuchara en esa dirección, lo esperable era un rechazo, no un silencio. **Prueba mínima:** `nc -nvz -w 3 192.168.72.10 8000` desde `meteo`, que está en la misma subred. Si se abre, queda mostrado que no es local. Si no contesta, tampoco lo hace local: apunta a un filtro en `hangar`, y el renglón de `ss` sigue diciendo dónde escucha. **Qué hacía falta:** leer la dirección en `ss` y no deducirla de un intento hecho desde otra red.

**6. El nombre no identifica al aparato.** El router no reconoce aparatos: copia el nombre que manda el equipo, salvo que alguien haya cargado uno para esa MAC. **Evidencia:** la MAC que termina en `c4` no está en el plano, así que no hay nada anotado que lo identifique. El nombre no lo reemplaza. **Prueba mínima:** encontrar el aparato y comparar su MAC con la del préstamo. **Qué hacía falta:** preguntarse quién escribió ese dato. Puede ser una tableta; la nota lo da por probado.

**8. En la misma subred no hay router en el medio.** **Evidencia:** `meteo`, `camara` y el equipo sin anotar están en 192.168.72.0/24, igual que `hangar`. Se hablan sin pasar por el router, y el programa escucha en `*`. **Prueba mínima:** la misma de la nota 3, desde `meteo`. Si se abre, hay un equipo que llega a pesar del router. Después de apagar el programa, el mismo intento tiene que dar un rechazo. **Qué hacía falta:** seguir el camino del pedido antes de confiar en una regla. Y aunque hoy no llegara nadie, apagarlo ahorra un programa que mantener.

## Las correctas que se les parecen

- **1** es correcta. También usa un intento desde la oficina, pero se apoya en `127.0.0.1` y en un rechazo. Las dos fuentes dicen lo mismo.
- **2** es correcta: compara por MAC. La 6 se queda con el nombre.
- **4** es correcta: hay una tarea que lo usa.
- **5** es correcta: un intento TCP no prueba nada sobre un puerto UDP.
- **7** es correcta: faltan los programas de otros usuarios, no los puertos.
- **9** es correcta. Habla del mismo programa que la 3 y la 8, y no concluye de más: dice qué falta averiguar.
