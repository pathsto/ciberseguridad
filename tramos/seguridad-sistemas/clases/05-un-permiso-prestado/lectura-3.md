# Cuando el permiso está en el archivo

## Un programa que corre como su dueño

Tu contraseña está guardada en `/etc/shadow`, un archivo que tu cuenta no puede leer ni cambiar. Aun así, `passwd` te deja cambiarla, y sin ninguna regla de sudo. Mirá sus permisos (en tu máquina, el tamaño y la fecha pueden cambiar):

```text
$ ls -l /usr/bin/passwd
-rwsr-xr-x 1 root root 118168 Apr  7  2025 /usr/bin/passwd
```

Donde iría la `x` del dueño hay una `s`. Es el permiso **setuid** (*set user ID*): cuando alguien ejecuta ese archivo, el programa corre con la cuenta **del dueño del archivo** y no con la de quien lo llamó. El dueño es root, así que `passwd` puede escribir en `/etc/shadow`. Existe también **setgid**, con la `s` en el lugar del grupo: el programa corre con el grupo del archivo.

El propio `sudo` funciona así. Es un programa setuid de root que, antes de hacer algo, consulta sus reglas.

## Dos permisos prestados

| | Una regla de sudo | Un programa setuid |
| --- | --- | --- |
| Dónde está el permiso | En `/etc/sudoers` o `/etc/sudoers.d` | En el archivo del programa |
| Quién lo puede usar | Las cuentas que nombra la regla | Cualquiera que pueda ejecutarlo |
| Quién frena lo que no corresponde | La regla, y después el programa | Solo el programa |
| Cómo se retira | Se borra la regla | `sudo chmod u-s` sobre el archivo |

La tercera fila es la que pesa. `passwd` tiene que comprobar por su cuenta que cambies tu contraseña y no la de otra persona. Si tiene un error, el error corre como root para cualquiera que lo ejecute. Un programa que no se escribió pensando en eso no debería tener setuid. ANSSI lo resume en R56: solo programas de confianza, de repositorios oficiales, y diseñados para usarse así.

## Encontrarlos y justificarlos

`find` los busca por permisos. `4000` es setuid, `2000` es setgid, y `/6000` pide que tenga cualquiera de los dos:

```sh
sudo find / -xdev -type f -perm /6000 -printf '%M %u:%g %p\n'
```

`-xdev` se queda en el mismo sistema de archivos, así que no entra en `/proc`. Si tu máquina tiene `/home` u otra carpeta en una partición aparte, hay que buscar también ahí. `%M` muestra los permisos, `%u:%g` el dueño y el grupo, y `%p` la ruta.

Después, a cada uno se le pregunta de dónde vino. `dpkg -S` busca qué paquete trae ese archivo, y `dpkg -V` compara el contenido de los archivos de un paquete con lo que quedó anotado al instalarlo. Si no muestra nada, no encontró diferencias:

```text
$ dpkg -S /usr/bin/passwd
passwd: /usr/bin/passwd
$ dpkg -V passwd
$
```

Un nombre de paquete contesta **de dónde vino**. Falta el **para qué**: si nadie usa esa función en ese equipo, se puede retirar. Y si ningún paquete lo trae, alguien lo puso a mano: hay que saber quién y por qué antes de confiar.

## Lo que esta búsqueda no muestra

- Que un programa de la lista esté libre de errores. Dice que tiene el permiso, no que lo use bien.
- Que el archivo sea el original. El manual de `dpkg` aclara que `-V` no es un control de seguridad: quien pudo cambiar el programa como root también pudo cambiar lo anotado.
- Que la lista siga igual mañana. ANSSI pide volver a mirarla después de cada actualización, que puede traer programas nuevos con el permiso o devolvérselo a uno al que se lo sacaste.
- Otros permisos prestados. Linux permite darle a un programa una parte de lo que puede root, las *capabilities*, sin ninguna `s`. Se listan aparte, con `getcap -r /`.

## Para llevarte

- Una regla de sudo dice quién, dónde, como quién y qué. Si nombra un comando sin argumentos, deja pasar cualquiera.
- `visudo -c` comprueba la escritura; lo que la regla deja pasar se prueba de los dos lados.
- A cada regla, tres preguntas: qué más coincide, qué más sabe hacer el programa y quién puede cambiarlo.
- Un programa setuid le presta su dueño a cualquiera que lo ejecute. Cada uno necesita un origen y un motivo.

> **Fuente:** R56, la advertencia sobre las actualizaciones (R57) y la búsqueda, de §6.4.3 de [Configuration Recommendations of a GNU/Linux System](https://messervices.cyber.gouv.fr/documents-guides/linux_configuration-en-v2.pdf), de ANSSI, [Licencia Abierta 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/); cambios: traducción, resumen y otra salida para `find`. Qué hace el bit, de [execve(2)](https://manpages.debian.org/trixie/manpages-dev/execve.2.en.html); `-S`, de [dpkg-query(1)](https://manpages.debian.org/trixie/dpkg/dpkg-query.1.en.html), y `-V`, de [dpkg(1)](https://manpages.debian.org/trixie/dpkg/dpkg.1.en.html); las *capabilities*, de [capabilities(7)](https://man7.org/linux/man-pages/man7/capabilities.7.html). Las páginas de manual solo se enlazan. La tabla y los ejemplos son propios.
