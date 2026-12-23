# Qué se guarda y qué se mira

## La contraseña no está guardada

Para comparar, `pam_unix.so` necesita algo guardado. No es la contraseña: es un **hash**, el resultado de una cuenta que no tiene vuelta atrás práctica. Está en `/etc/shadow`, un archivo que las cuentas comunes no pueden leer. Cada cuenta ocupa un renglón, con datos separados por dos puntos.

Este es inventado, para una cuenta `aprendiz`:

```text
aprendiz:$y$j9T$W1vQn3ExampleSaltAbcd1$Zk7p…Qm4:20445:0:99999:7:::
```

El segundo dato es el hash. En Debian 13, los signos `$` separan sus partes:

| Parte | Acá | Para qué |
| --- | --- | --- |
| Método | `y` | Qué cuenta se usó: `y` es yescrypt |
| Parámetros | `j9T` | Cuánto trabajo cuesta hacerla |
| Sal (*salt*) | `W1vQn3ExampleSaltAbcd1` | Un valor al azar, propio de esta contraseña guardada |
| Resultado | `Zk7p…Qm4` | Lo que tiene que dar |

Cuando alguien escribe su contraseña, el módulo repite la cuenta con el mismo método, los mismos parámetros y la misma sal, y compara los resultados.

- La **sal** hace que dos contraseñas iguales den resultados distintos. No es un secreto: hace falta para repetir la cuenta.
- El **trabajo** hace lenta cada prueba. Al ingresar casi no se nota. A quien copie el archivo y quiera probar millones, sí.

Por eso el archivo se cuida igual: un hash lento atrasa a quien adivina, y una contraseña fácil se adivina lo mismo.

## Una cuenta vencida y una contraseña bloqueada

En ese renglón, el octavo dato es la **fecha de vencimiento de la cuenta**. Está vacío: no vence. La cuenta `aprendiz` es de una pasantía que termina, y Úrsula le pone una fecha que ya pasó.

El archivo de reglas es el de dos líneas. ¿Qué cambia?

| Quien entra escribe | `auth` | `account` | Resultado | Línea que decidió |
| --- | --- | --- | --- | --- |
| La contraseña correcta | sí | no | Rechazado | La `account` |
| Una incorrecta | no | no se pregunta | Rechazado | La `auth` |

Un programa bien hecho llama primero a `auth` y, si sale bien, a `account`. PAM no puede obligarlo: si el programa no hace la segunda pregunta, la fecha no se mira. Y si la regla `account` falta en el archivo, PAM usa las del servicio `other`, que es el de repuesto.

Vencer la cuenta no es lo mismo que **bloquear la contraseña**. `usermod --lock` pone un `!` delante del hash, y ninguna contraseña vuelve a coincidir. Pero la regla `account` no se entera. Si esa persona tiene otra manera de demostrar quién es, como una clave de SSH, puede seguir entrando.

## Para completar

Ahora una lista de tres líneas para el mismo programa. Una cuenta de mantenimiento está en un archivo de permitidos, que mira el módulo inventado `pam_lista.so`:

```text
1  auth     requisite  pam_lista.so
2  auth     required   pam_unix.so
3  account  required   pam_unix.so
```

Alguien que **no** está en la lista quiere entrar, y sabe su contraseña. La línea 1 dice que no. Como es `requisite`, PAM corta, y la línea 2 no llega a pedir la contraseña. ¿Qué cambiaría para esa persona si la 1 fuera `required`? El resultado no. Completá la frase antes de seguir: con `required`, el programa igual le ____, y después ____.

> **Fuente:** las partes de un hash, para qué sirven la sal y el trabajo, y que `$y$` es yescrypt, de [crypt(5)](https://manpages.debian.org/trixie/libcrypt-dev/crypt.5.en.html). Los campos del archivo y la diferencia entre vencer la cuenta y la contraseña, de [shadow(5)](https://manpages.debian.org/trixie/passwd/shadow.5.en.html). Qué hace `--lock`, y que para cerrar la cuenta hay que ponerle además una fecha, de [usermod(8)](https://manpages.debian.org/trixie/passwd/usermod.8.en.html). Qué mira `pam_unix.so` en `account`, de [pam_unix(8)](https://man7.org/linux/man-pages/man8/pam_unix.8.html). Los cuatro solo se enlazan. Que se guarda un hash lento con sal y no la contraseña, adaptado de [Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html), del equipo de OWASP Cheat Sheet Series, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: traducción, resumen y ejemplo propio. El renglón, las cuentas y `pam_lista.so` son inventados.
