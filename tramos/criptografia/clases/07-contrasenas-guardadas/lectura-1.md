# Quien se lleva la tabla prueba en su casa (8 min)

Caso ficticio. En un taller de vitrales, quienes estudian reservan turnos para el horno con una aplicación chica. La aplicación guarda una tabla de cuentas. Hoy tiene tres: `irma`, `tobias` y `lena`.

¿Qué se guarda para reconocer a cada persona? Lo primero que se le ocurre a cualquiera es guardar la contraseña. Pero una tabla la puede ver más gente de la que parece: quien hace las copias, quien arregla la base, quien entra sin permiso. Con la contraseña a la vista, cualquiera de ellos entra como `irma`, acá y en cada sitio donde ella la haya repetido.

¿Y si se guarda cifrada? El programa necesita la clave para comprobar cada ingreso, así que la clave está cerca. Quien se lleva las dos cosas lee todo.

La salida es otra: el programa **no necesita leer** la contraseña. Le alcanza con saber si lo que se escribió hoy es lo mismo que se escribió el primer día.

## Guardar un resultado, no la contraseña

Un **hash** es una cuenta que convierte cualquier texto en un resultado de largo fijo. El mismo texto da siempre el mismo resultado, y no hay una manera práctica de volver del resultado al texto. SHA-256 es uno muy usado. Así quedaría la tabla, con el comienzo de cada resultado:

| Cuenta | SHA-256 de la contraseña |
| --- | --- |
| irma | `724599b0f5917cbb…` |
| tobias | `630184e3df0a4681…` |
| lena | `724599b0f5917cbb…` |

Al ingresar, el programa calcula el hash de lo que se escribió y lo compara con el guardado. Nadie puede leer la contraseña ahí. Parece resuelto, y no lo está.

## No hace falta leer: alcanza con probar

Quien copió la tabla hace esto en su propia máquina:

1. Toma una contraseña de una lista de las más usadas.
2. Calcula su hash.
3. Lo busca en la tabla. Si está, ya sabe la contraseña de esa cuenta.
4. Pasa a la siguiente.

Esto se llama ataque **fuera de línea** (*offline*). La aplicación del taller no participa: no ve los intentos, no puede contarlos ni frenarlos.

La tabla de arriba, además, regala dos cosas. Sin calcular nada se ve que `irma` y `lena` tienen la misma contraseña. Y cada cálculo sirve para las tres cuentas a la vez; incluso se puede traer hecho de antes.

## Un salt distinto por cuenta

Un **salt** es un valor al azar que se genera en cada alta y entra en la cuenta junto con la contraseña. Se guarda al lado del resultado, a la vista, porque hace falta para repetir la cuenta en cada ingreso. Tiene que salir de un generador que no se pueda predecir: en Python, el módulo `secrets`.

Esta es la contraseña de `irma` y `lena` con dos salts de ejemplo:

| Salt | SHA-256 del salt y la contraseña |
| --- | --- |
| `a1a1…a1` | `32cc483b7b37f726…` |
| `b2b2…b2` | `98d673c817aa55be…` |

Son 16 bytes repetidos, para que puedas rehacer la cuenta. Uno de verdad sale al azar.

Qué cambia:

- Dos contraseñas iguales ya no se ven iguales.
- Lo que alguien traía calculado de antes no sirve.
- Cada prueba vale para una sola cuenta. Diez millones de candidatas contra tres cuentas son treinta millones de cálculos, no diez.

Qué **no** cambia: contra una cuenta sola, siguen siendo diez millones de cálculos. El salt no hace más lento ninguno. Y SHA-256 está hecho para ser rápido: a dos millones por segundo, la lista entera se termina en cinco segundos.

Falta la otra mitad.

> **Fuente:** adaptado de [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), «Hashing vs Encryption», «When Password Hashes Can Be Cracked» y «Salting», del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen, caso y cuentas propias. Que en un ataque *offline* nadie limita los intentos, de [NIST SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), apéndice A. Los hashes se calcularon para esta clase con contraseñas inventadas.
