# Solución: las notas para quien siga

Las equivocadas son la **2**, la **6** y la **9**.

## Las tres equivocadas

**2. La huella cuida la tabla, no la cookie.** Quien copió la cookie tiene el identificador entero. Lo presenta, el servidor calcula su huella y encuentra la fila. **Evidencia:** en `reglas.txt`, la fila «recién entró»: la copia entra con todas las reglas puestas. **Prueba mínima:** entrar con Ana, copiar el navegador y pedir la lista con la copia: contesta 200. **Qué hacía falta para darse cuenta:** preguntarse quién tiene qué. Lo que no sirve para entrar es lo que se lee en la base.

**6. Borrar la cookie le habla a un solo navegador.** Es lo que hacía la tabla como venía. **Evidencia:** en `tabla.txt`, en la fila «salió», el navegador de Ana no entra y la copia sí. **Prueba mínima:** sacar el `DELETE` de `salir`, copiar la cookie, salir y pedir la lista con la copia: entra. Con el `DELETE`, no. **Qué hacía falta:** mirar la copia además del navegador que salió. Borrar la cookie está bien; lo equivocado es que alcance.

**9. A las 9 horas sin uso vencen los dos plazos.** Aunque falte el total, la sesión no entra por falta de uso, y la prueba sigue pasando. **Evidencia:** la regla de los 30 minutos, que está en el propio enunciado. **Prueba mínima:** sacar de la consulta la condición sobre `creada` y correr esa prueba: pasa igual. La que avanza de a 20 minutos, con un pedido cada vez, falla. **Qué hacía falta:** preguntarse qué otra regla podría dar el mismo resultado.

## Las correctas que se les parecen

- **1** sale de la tabla de reglas. La fila «salió en el teléfono» de `reglas.txt` lo muestra. Otra aplicación podría decidir lo contrario.
- **3** es la fila que cambió entre `firmada.txt` y `tabla.txt`. En la firmada, los datos de la copia no se enteran del ingreso.
- **4** es correcta: cada pedido vuelve a empezar la cuenta. Se parece a la 9 porque habla del total, y acá la sesión está en uso.
- **5** es correcta. El cliente de prueba no aplica ese atributo.
- **7** aplica al cambio de contraseña lo mismo que al ingreso. Borrar «todas menos esta» dejaría entrar a la copia de ese navegador.
- **8** también habla de una fila que queda, como la 6. La diferencia es que acá la consulta la rechaza. En la 6, nada la rechaza.
