# Solución: la revisión que escribió un asistente

Las equivocadas son la **2**, la **4** y la **7**.

## Las tres equivocadas

**2. Lo más viejo que quedó no es lo primero que pasó.** **Evidencia:** el renglón 6 dice que es lo más viejo que hay en el registro, y el 16, que los archivos van del 13 al 20. La aplicación podía leer desde el 31 de octubre. **Prueba mínima:** buscar el archivo del 12 en la copia del registro. No está, así que no se puede mirar si ese día leyó algo. **Qué hacía falta:** preguntarse desde cuándo hay registro antes de escribir «por primera vez». Lo que se puede decir es que el 13 ya leía pedidos.

**4. Usa lo que se supo después.** **Evidencia:** el renglón 7, el de las notas, pasó a las 11:30 y se supo a las 17:45. A las 16:05 Iván veía cambiar las direcciones y no sabía por qué. **Prueba mínima:** comparar las 17:45 de `hora_se_supo` con las 16:05 de la decisión. **Qué hacía falta:** mirar la segunda hora de cada renglón, y no la primera. Con esa frase, Marta leería que Iván dejó seguir algo que entendía.

**7. Ese cambio no toca ese renglón.** **Evidencia:** el aviso fue el llamado de un comprador, en el renglón 10, y salió de un correo que recibió ese día. En `registros.csv`, el registro de la tienda no lo mira nadie, salvo que pase algo. **Prueba mínima:** recorrer la línea con 90 días de registro y buscar el primer renglón distinto. Es el 6 o el 16; el 10 queda igual. **Qué hacía falta:** separar un cambio que deja ver más de uno que acorta una espera. Para que el aviso llegue antes, alguien o algo tiene que mirar.

## Las que se sostienen y se les parecen

- **1** es correcta: es la resta entre los renglones 5 y 10.
- **3** usa el mismo dato que la 2, y no va más allá: habla de los archivos y no de la aplicación. Quedan los siete días anteriores al 20, y faltan el 31 de octubre y del 1 al 12.
- **5** es del mismo momento que la 4. Se sostiene porque el renglón 14 lo dice y la fila no está: la que hay es la de `asistente-programacion`.
- **6** es correcta: el renglón 11 muestra que Lucía buscó el número a esa hora. Dice lo que hubiera podido hacer, y avisa lo que no se sabe.
- **8** es correcta: el renglón 15 dice que el agente siguió, y el 18, cuándo dejaron de cambiar.
- **9** es correcta. Suena a disculpa, y es una descripción: el cartel decía «actualizar la tienda» y «seguimiento de envíos». El permiso figura solo en el registro del agente.

**Para Marta:** con la 7 mal, se gastaría en guardar más registro esperando enterarse antes. Es un buen cambio por otro motivo, y para enterarse antes hace falta otro.
