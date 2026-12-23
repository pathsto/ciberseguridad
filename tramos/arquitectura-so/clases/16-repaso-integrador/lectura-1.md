# ¿De qué es el problema?

## Hoy nadie te dice el tema

En cada clase del tramo sabías de qué iba el caso antes de leerlo. Si era la de permisos, buscabas permisos. Una falla de verdad no trae título: dice «no anda», y lo primero es decidir **dónde buscar**.

Para eso sirve agrupar lo que viste en cuatro unidades, según quién contesta:

| Unidad | Clases | Quién contesta | Preguntas típicas |
| --- | --- | --- | --- |
| **La máquina** | 1 a 3 | CPU, caché, memoria, hipervisor | ¿Está lento todo o una sola cosa? ¿También el host, la computadora real? |
| **Procesos** | 4 a 7 | El kernel (el núcleo del sistema operativo), cuando un programa corre o le pide algo | ¿Corre o espera? ¿Un proceso o varios? ¿Qué pidió y qué le devolvieron? |
| **Archivos y scripts** | 8 a 12 | El sistema de archivos, los permisos, el código de salida | ¿Qué ruta? ¿Con qué cuenta? ¿Quién escribió ese mensaje? |
| **El servidor** | 13 a 15 | Un servicio y su configuración | ¿Está escrito, cargado, habilitado? ¿Es lo mío lo que contesta? |

Son una ayuda para empezar, no cajones cerrados: un mismo problema puede cruzar dos.

## El mismo síntoma, dos unidades

Un síntoma casi nunca señala una sola causa. Lo que las separa es una prueba:

| Lo que se ve | Puede ser | O puede ser | Qué los separa |
| --- | --- | --- | --- |
| `Permission denied` | Le falta un permiso al archivo | No se puede pasar por una carpeta | Quién lo dice, qué ruta nombra, `namei -l` |
| `No such file or directory` | No está | Está, y es un enlace que lleva a otro lado | `ls -l` |
| Un número repetido | Dos hilos sobre la misma variable | Dos procesos, cada uno con la suya | `ps -L`, y repetirlo: ¿pasa siempre o a veces? |
| La página muestra algo viejo | El cambio está escrito y no cargado | El archivo nuevo quedó en otra carpeta | Comparar el archivo que publica con la respuesta |

Fijate en la última columna: ninguna prueba **arregla** nada. Solo miran.

## Un caso resuelto

Caso ficticio. Inés colabora con un refugio de animales. Corre un script que copia fotos a la página:

```text
$ ./copiar-fotos.sh; echo "salida: $?"
cp: cannot stat '/srv/refugio/fotos/luna.jpg': Permission denied
salida: 1
```

«Le falta la `r` a la foto», dice alguien, y propone `chmod 777 luna.jpg`. Antes de tocar nada:

1. **¿Quién habla?** El renglón empieza con `cp`, no con `bash`. El script arrancó y llegó hasta el `cp`: no es la `x` del script.
2. **¿Qué quiso hacer?** `cannot stat`: `cp` no pudo ni preguntar por los datos del archivo. Para eso no hace falta la `r` de la foto, sino la `x` de cada carpeta del camino. Si hubiera pasado las carpetas y le faltara la `r`, diría `cannot open … for reading`.
3. **¿De qué unidad es?** Archivos y scripts. Ni la máquina ni el servidor: nadie llegó a pedir la página.
4. **¿Qué prueba separa «el archivo» de «una carpeta»?** Mirar el camino, con la cuenta que falló:

```text
$ id
uid=1004(ines) gid=1004(ines) groups=1004(ines),100(users)
$ namei -l /srv/refugio/fotos/luna.jpg
f: /srv/refugio/fotos/luna.jpg
drwxr-xr-x root root    /
drwxr-xr-x root root    srv
drwxr-xr-x ana  refugio refugio
drwxr-x--- ana  refugio fotos
                        luna.jpg - Permission denied
```

(Salidas preparadas para el caso.) Inés no es Ana ni está en el grupo `refugio`: en `fotos` le toca la clase de las demás, `---`. Ahí se corta. El `chmod` propuesto no cambia nada, porque nadie llega hasta la foto. La reparación es otra decisión, y no es técnica: ¿Inés tiene que ver esa carpeta? Si la respuesta es sí, se la suma al grupo y abre una sesión nueva.

Las cuatro preguntas llevan un minuto. Lo que ahorran es una tarde de arreglos en el lugar equivocado.

> **Fuente:** la `x` de cada carpeta para resolver una ruta, de [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html); los dos mensajes de `cp`, de [copy.c](https://github.com/coreutils/coreutils/blob/v9.7/src/copy.c), de GNU coreutils 9.7, la versión de Debian 13. Las dos solo se enlazan. En macOS, `cp` escribe otro texto. El caso, las tablas y las salidas son propios.
