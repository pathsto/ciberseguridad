# Cerrar, cortar y recién después borrar

## Lo que vencer no hace

Vencer una cuenta cierra las puertas de entrada. Deja tres cosas como estaban:

- **Lo que ya está adentro.** El vencimiento se mira al entrar. Una sesión abierta sigue contestando y los programas de esa cuenta siguen corriendo. En la prueba de esta clase, una sesión de SSH contestó con normalidad después de vencer la cuenta. Para cortarla hay que terminar sus procesos: `sudo pkill -KILL -u nombre` termina todos los de esa cuenta.
- **A root.** Quien administra puede correr un comando como cualquier cuenta sin pasar por la entrada, con `sudo runuser -u nombre -- comando`. Cerrar una cuenta frena a quien la usaba, no a quien ya es root.
- **Los archivos.** Siguen en su lugar y con el mismo dueño.

Tampoco mira para qué estaba la cuenta. Si una máquina entra cada noche con una clave para dejar una copia, vencer su cuenta corta la copia. Antes de cerrar, preguntá qué deja de andar.

## Un archivo guarda un número

En el inode de un archivo no dice `nahuel`: dice el UID. Cuando `ls -l` muestra un nombre, lo busca en la lista de cuentas. Si la cuenta se borra, no lo encuentra y muestra el número pelado. Eso es un archivo **sin dueño**.

El riesgo no es que se vea feo. El número queda libre, y el sistema se lo puede dar a la próxima cuenta que se cree. Esa persona pasa a ser la dueña de los archivos de la anterior, con todo lo que un dueño puede hacer, y nadie lo decidió.

Los archivos se buscan **antes** de borrar, cuando el nombre todavía existe:

```sh
sudo find / -path /proc -prune -o -user prueba -printf '%U %u %p\n'
```

`find` recorre las carpetas desde `/`. `-path /proc -prune` saltea `/proc`, donde no hay archivos guardados sino procesos. `-user prueba` elige los de esa cuenta, y `-printf` muestra el UID, el nombre y la ruta. Después de borrarla, `-user prueba` ya no sirve, porque ese nombre no existe: queda `-nouser`, que encuentra todos los que no tienen dueño, de quien hayan sido.

Con el resultado se decide, archivo por archivo: pasa a otra persona con `chown`, se guarda en otro lado o se borra.

## El orden de una baja

1. **Preguntar** qué usa esa cuenta y quién responde ahora.
2. **Cerrar**: bloquear la contraseña y vencer la cuenta, con `sudo usermod -L -e 1 nombre`.
3. **Cortar** lo que quedó abierto.
4. **Buscar** sus archivos y sus tareas programadas, y decidir qué pasa con cada uno.
5. **Borrar**, si corresponde. Se puede esperar: una cuenta cerrada no molesta, y cerrar se deshace. Borrar no se deshace del todo, porque una cuenta nueva con el mismo nombre no trae ni la contraseña ni los grupos.

Los pasos 2 y 3 son para hoy. El 5 puede esperar semanas.

## Para llevarte

- Cada cuenta tiene alguien que responde por ella y un motivo que vale hoy.
- La contraseña y la cuenta se miran con dos comandos distintos, porque son dos estados.
- Vencer cierra la entrada. Lo que ya estaba adentro se corta aparte.
- Los archivos guardan un número: se buscan antes de borrar la cuenta.

> **Fuente:** qué hace `userdel` y que los archivos fuera de la carpeta personal se buscan a mano, de [userdel(8)](https://manpages.debian.org/trixie/passwd/userdel.8.en.html); `-user`, `-nouser` y `-printf`, de [find(1)](https://manpages.debian.org/trixie/findutils/find.1.en.html); `-L` y `-e`, de [usermod(8)](https://manpages.debian.org/trixie/passwd/usermod.8.en.html). Solo se enlazan. Lo de la sesión abierta, `runuser` y el UID que se vuelve a usar sale de pruebas propias en Debian 13. El caso es propio.
