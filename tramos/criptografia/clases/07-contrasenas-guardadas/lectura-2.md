# Que cada intento cueste (8 min)

Para dejar entrar a `irma`, el taller hace **un** cálculo. Para encontrar su contraseña, quien copió la tabla hace **uno por candidata**. Si cada cálculo es más caro, `irma` no lo nota y la lista se vuelve larguísima.

Para eso hay funciones pensadas para guardar contraseñas (*password hashing functions*): lentas a propósito y con un **costo** que se elige (*work factor*). Con números redondos, parecidos a los que vas a medir, y una lista de diez millones contra una cuenta:

| Función | Cálculos por segundo | Lista entera |
| --- | --- | --- |
| SHA-256 | 2.000.000 | 10.000.000 ÷ 2.000.000 = 5 segundos |
| Argon2id | 50 | 10.000.000 ÷ 50 = 200.000 segundos, unas 56 horas |

Un ingreso con la segunda tarda un cincuentavo de segundo.

## Qué se elige

**Argon2id** es la que recomienda la guía de OWASP. Tiene tres números:

- **memoria**, en KiB (1 KiB son 1024 bytes; 1 MiB, 1024 KiB; 1 GiB, 1024 MiB): cuánto espacio ocupa cada cálculo mientras corre;
- **pasadas**: cuántas veces recorre esa memoria;
- **carriles** (*lanes*): en cuántas partes se reparte para trabajar a la vez.

La memoria importa porque quien ataca quiere hacer miles de cálculos al mismo tiempo, por ejemplo en una placa gráfica. Si cada uno ocupa 19 MiB, mil a la vez necesitan unos 19 GiB.

El 23 de diciembre de 2026, la guía daba como mínimo 19 MiB, 2 pasadas y 1 carril, y otras cuatro combinaciones que considera equivalentes: con menos memoria pide más pasadas. Si no hay Argon2id, propone **scrypt**, que viene con Python. Estos valores cambian con los años: se miran en la guía, no en una clase vieja.

## Tres límites

**Lo que medís no es lo que tarda otro.** Tu número sale de un programa, en tu máquina, haciendo un cálculo por vez. Quien ataca puede usar más máquinas y programas más rápidos. La medición sirve para comparar dos funciones en iguales condiciones. No sirve para prometer «aguanta 56 horas».

**El orden de la lista pesa más que su largo.** Se empieza por las más usadas. A 50 por segundo, la candidata número 1.000 llega a los 20 segundos. Una función lenta multiplica el trabajo; no salva a una contraseña que está entre las primeras. Por eso, además, conviene rechazar las más comunes en el alta.

**El costo también lo pagás vos.** Cada ingreso hace la misma cuenta. Si cuarenta personas entran en el mismo instante y cada cálculo ocupa 19 MiB, hacen falta 760 MiB libres. Con un costo desmedido, alguien puede voltear la aplicación con solo mandar muchos ingresos, aunque sean errados. La guía da una regla general: que un cálculo tarde menos de un segundo. Y pide probar en el equipo donde va a correr.

## Completá la razón

Caso ficticio, con mediciones inventadas. El taller prueba tres costos de Argon2id en su servidor, con un carril. Le quedan 2 GiB libres, y los lunes a las ocho, cuando se abre la reserva del horno, entran hasta cuarenta personas juntas.

| Costo | Un cálculo | Memoria por cálculo |
| --- | --- | --- |
| A: 7 MiB, 1 pasada | 3 ms | 7 MiB |
| B: 19 MiB, 2 pasadas | 20 ms | 19 MiB |
| C: 1 GiB, 3 pasadas | 1.600 ms | 1 GiB |

Copiá y completá: «Elegiría ____ porque ____. Descarto ____ porque, con cuarenta ingresos juntos, ____. Descarto ____ porque la guía, para esa memoria, pide ____». El último dato está en la sección «Argon2id» de la guía, que se lee en una parte optativa de la práctica: si no lo tenés, dejalo en blanco.

> **Fuente:** adaptado de [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), «Using Work Factors», «Argon2id» y «scrypt», del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, caso, tablas y cuentas propias. Rechazar las contraseñas más comunes, de [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), §3.1.1.2.
