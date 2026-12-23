# Leer y reservar

## Cuando hay que mirar antes de decidir

La condición adentro del `UPDATE` alcanza si la decisión entra en una condición. A veces no entra: hay que mostrarle el dato a alguien, hacer una cuenta en el programa o consultar otra tabla antes de saber qué cambiar.

Para eso, `SELECT` acepta un agregado: `FOR UPDATE`, «para cambiarla». Lee la fila y además la **reserva** hasta que termine la transacción. Mientras tanto, otra sesión que quiera cambiarla, o leerla también con `FOR UPDATE`, espera.

Las dos ventanas quieren una cuerda:

```text
--- paso 1, ventana A
A> BEGIN;
BEGIN
--- paso 2, ventana A
A*> SELECT disponibles FROM equipos WHERE id = 3 FOR UPDATE;
 disponibles
-------------
           3
(1 row)
--- paso 3, ventana B
B> BEGIN;
BEGIN
--- paso 4, ventana B
B*> SELECT disponibles FROM equipos WHERE id = 3 FOR UPDATE;
(no responde: queda esperando)
--- paso 5, ventana A
A*> UPDATE equipos SET disponibles = disponibles - 1 WHERE id = 3;
UPDATE 1
--- paso 6, ventana A
A*> COMMIT;
COMMIT
--- paso 6, ventana B: ahora responde
 disponibles
-------------
           2
(1 row)
--- paso 7, ventana B
B*> ROLLBACK;
ROLLBACK
```

Comparalo con la lectura anterior. Acá B espera **al leer**, en el paso 4. Cuando A confirma, B recibe 2, el número ya actualizado, y no el 3 que había cuando preguntó. Decide con un dato que no va a cambiar hasta que ella misma termine.

## Tres límites

- **Vale si todos reservan.** Un `SELECT` común no espera a nadie: muestra el último número confirmado, aunque la fila esté reservada. Si un programa reserva y otro mira sin reservar, el segundo decide con una foto.
- **Reserva las filas que trajo, y nada más.** Quien quiera otro equipo sigue sin esperar. Y no reserva las filas que todavía no existen. Al terminar la espera, trae al día las filas que ya había encontrado, pero no busca otras nuevas.
- **Frena a los demás mientras dura.** La espera no tiene un límite de tiempo por defecto. Si alguien reserva una fila y se va a almorzar con la transacción abierta, los que la necesitan esperan. Se reserva tarde y se termina pronto. Y si dos sesiones reservan varias filas en distinto orden, pueden quedar esperándose una a la otra: eso es un **deadlock**, y PostgreSQL lo corta cancelando una de las dos.

## Cómo elegir

Antes de escribir, contestá tres preguntas:

1. ¿Qué número o qué fila hace válida mi decisión?
2. ¿Quién más puede cambiarla entre que la miro y que confirmo?
3. ¿Qué hace que los dos pasemos por el mismo lugar, de a uno?

Ese lugar es una **misma fila** que las dos sesiones cambian o reservan. Si cada una toca una fila distinta, nadie espera a nadie.

## Para llevarte

- Un `SELECT` muestra lo confirmado cuando empezó. Después puede cambiar, aunque tu transacción siga abierta.
- Con la condición adentro del `UPDATE`, la base revisa y cambia en un solo paso. Mirá cuántas filas cambió: cero quiere decir que no alcanzaba.
- `SELECT ... FOR UPDATE` lee y reserva. Sirve si todos los que deciden con esa fila la reservan.
- Que no haya errores no prueba que esté bien. Mirá las dos tablas: disponibles más prestados tiene que dar lo que había, y ningún número puede ser negativo.

> **Fuente:** lo que reserva `FOR UPDATE`, quién espera, el deadlock y el consejo de no dejar transacciones abiertas están adaptados de [PostgreSQL 17, §§13.3.2 y 13.3.4](https://www.postgresql.org/docs/17/explicit-locking.html), Copyright © The PostgreSQL Global Development Group, [PostgreSQL License](https://www.postgresql.org/about/licence/). Cambios: traducción, resumen, ejemplos y preguntas propias. Las salidas son del laboratorio de la clase.
