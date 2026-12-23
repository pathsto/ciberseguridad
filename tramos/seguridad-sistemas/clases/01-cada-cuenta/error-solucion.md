# Solución: el instructivo de bajas

Las equivocadas son la **3**, la **4** y la **7**.

## Las tres equivocadas

**3. El vencimiento se mira al entrar.** Quien ya entró sigue adentro. **Evidencia y prueba mínima:** abrir una sesión, vencer la cuenta desde otra terminal y escribir `id -un` en la primera: contesta. Es lo que pasó en la parte 3 de la práctica. **Qué hacía falta:** además de vencer, terminar los procesos con `sudo pkill -KILL -u nombre`.

**4. Esa fecha es el primer día cerrado, no el último abierto.** Con la del viernes 12, la persona no puede entrar el viernes. **Evidencia:** `chage(1)` la define como la fecha en que la cuenta ya no se puede usar. **Prueba mínima:** ponerle a la cuenta de prueba la fecha de hoy e intentar entrar: no deja. Con la de mañana, deja. Hacelo antes de las 21 si estás en la Argentina: la fecha se cuenta en UTC. **Qué hacía falta:** poner la del sábado 13.

**7. El número se puede volver a usar.** Los archivos guardan el UID. Si la cuenta nueva recibe el que quedó libre, es la dueña. **Evidencia y prueba mínima:** la parte 4 de la práctica: después de borrar `prueba` y crear `teo`, `ls -l` muestra a `teo` como dueño de `notas.txt`. **Qué hacía falta:** decidir qué pasa con cada archivo antes de borrar.

## Las correctas que se les parecen

- **1 y 2** son correctas y dicen lo mismo de los dos lados: la letra habla de la contraseña, no de la cuenta. En el vivero hay un caso de cada una.
- **5** es correcta: la shell es lo que se abre después de entrar. En la prueba de esta clase, con `nologin` la conexión de SSH se aceptó igual.
- **6** es correcta. Se parece a la 7, pero habla del nombre y no del número: el nombre desaparece, el número queda en el archivo.
- **8** es correcta: `turnos` y `etiquetas` tienen un UID menor que 1000.
- **9** es correcta: `passwd -u` arregla la contraseña, y con la cuenta vencida no alcanza. Es la cuarta fila de la tabla de la parte 3.

Los atajos no sirven acá: el par de la 1 y la 2 es correcto entero, y las equivocadas no son ni las más largas ni las que nombran más comandos.
