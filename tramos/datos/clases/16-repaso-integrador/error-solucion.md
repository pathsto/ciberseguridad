# Solución: el informe de los barriletes

Las equivocadas son la **2**, la **5** y la **7**.

## Las tres equivocadas

**2. Los totales coinciden y las filas no.** Los devueltos son 1, 2, **4** y 5. Las devoluciones son de 1, 2, 5 y **6**. El 4 figura devuelto y no tiene devolución; el 6 figura afuera y tiene una. Son dos fallas, y en la suma se tapan. **Prueba mínima:** buscar los devueltos sin pareja en `devoluciones` y las devoluciones de un alquiler que está `afuera`. Se espera una fila en cada una. **Qué hacía falta:** comparar fila por fila.

**5. Puede.** `\dp` dice que corrige `estado`, y el intento terminó en `00000`: la base lo aceptó. Cambió 0 filas porque no hay ningún alquiler 99. Una falta de permiso habría dado `42501`. **Prueba mínima:** el mismo intento con el alquiler 3, dentro de una transacción que se deshace. Se espera `UPDATE 1`. **Qué hacía falta:** probar con una fila que existe y leer el código.

**7. El 0 no dice eso.** Dice que lo que estaba en la copia entró sin errores. Si a la copia le falta una tabla, no hay nada que falle. **La evidencia que refuta el «así que»** es esa: el mismo código saldría con una copia incompleta. La base original puede tener solo esas tres tablas, y entonces la copia estaría completa; con estos datos no se sabe. **Prueba mínima:** pedir la lista de tablas de la original y buscarlas una por una en la restaurada.

## Las correctas que se les parecen

- **1** es correcta: 71, 72, 73 y 74 aparecen una vez. Los `NULL` son de pedidos por mensaje, que la primera regla no alcanza.
- **3** es correcta. Las tablas se contradicen: una dice que volvió y la otra no lo tiene. Hay que mirar el estante o preguntar. Anotar la devolución y pasarlo a `afuera` apagan la misma alarma.
- **4** es correcta. Son permisos distintos, sobre columnas distintas. Se comprueba repitiendo el alta después del `REVOKE`.
- **6** es correcta y se parece a la 5: las dos hablan de un intento que no probó lo que quería. La 6 no saca nada del intento y se apoya en otra evidencia. La tabla se llama `clientes`: con ese nombre se espera `42501`.
- **8** es correcta: hoy ninguna boleta se repite, y `UNIQUE` deja entrar varios `NULL`.
- **9** es correcta y se parece a la 5 dada vuelta: el agente puede, y eso no dice que lo haya hecho.

La **2** es la que más conviene recordar. Un total que coincide es lo primero que tranquiliza y puede tapar dos fallas a la vez.
