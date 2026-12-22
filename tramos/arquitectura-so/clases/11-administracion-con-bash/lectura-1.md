# De los comandos a un script

## El informe de cada mañana

Caso ficticio. Marta quiere saber cada mañana cómo están los permisos de `/srv/ferreteria`, el árbol de la clase 9: quién es dueño de cada cosa y qué puede hacer cada clase de cuenta. El sobrino lo resolvía escribiendo a mano el mismo comando:

```sh
stat -c '%A %a %U %G %n' /srv/ferreteria /srv/ferreteria/*
```

Un día se equivocó en una letra y no lo notó. Decide guardar el comando en un **script** (*script*): un archivo de texto con comandos que Bash lee y ejecuta en orden, igual que si los escribieras vos. Así el comando se escribe bien una vez y se repite igual todos los días.

## Un caso resuelto: `estado.sh`

El sobrino escribe este archivo, `estado.sh`, en su carpeta personal de la máquina virtual:

```bash
#!/bin/bash
# estado.sh: permisos y dueños de una carpeta y de lo que tiene adentro
carpeta="$1"
echo "Estado de $carpeta"
stat -c '%A %a %U %G %n' "$carpeta" "$carpeta"/*
```

Línea por línea:

1. **`#!/bin/bash`** es la línea del intérprete (*shebang*). Cuando le pedís al núcleo que ejecute el archivo, con la llamada `execve` de la clase 7, el núcleo ve que empieza con `#!` y lanza `/bin/bash` pasándole el archivo. Sin esa línea, quién lo interpreta depende de desde dónde se lance.
2. **`#`** empieza un comentario: Bash ignora el resto de la línea. Sirve para que quien lo lea después sepa qué hace.
3. **`carpeta="$1"`** guarda en la variable `carpeta` el primer argumento. Los argumentos de un script se llaman **parámetros posicionales** (*positional parameters*): `$1` es el primero, `$2` el segundo, y así; `$0` es el nombre con que se lanzó el script y `$#`, cuántos argumentos recibió, sin contar `$0`. Alrededor del `=` no va ningún espacio: `carpeta = "$1"` haría que Bash buscara un programa llamado `carpeta`.
4. **`echo`** escribe una línea de encabezado. Entre comillas dobles, `$carpeta` se reemplaza por su valor; entre comillas simples, no.
5. **`"$carpeta"/*`** es una **expansión de nombres** (*globbing*): Bash reemplaza el `*` por los nombres de lo que hay en la carpeta, en orden alfabético, **antes** de llamar a `stat`. Si hay coincidencias, `stat` no ve el asterisco: recibe la lista ya armada. Los nombres que empiezan con un punto no entran en `*`, y si ningún nombre coincide, Bash deja el `*` tal cual y `stat` recibe la ruta con el asterisco literal.

## Correrlo

El sobrino lo prueba. Las salidas de esta clase son de pruebas propias, en una copia del árbol de la clase 9 con Bash 5.3 y GNU coreutils 9.7, la versión de coreutils de Debian 13. Se observaron con **una sola cuenta sin privilegios, dueña de toda la copia**; acá se muestran con la ruta, el dueño y el grupo de la clase 9. Lo que dependa de root o de otras cuentas no se observó: se dice aparte, como deducción.

```text
$ ./estado.sh /srv/ferreteria
bash: ./estado.sh: Permission denied
$ echo $?
126
$ bash estado.sh /srv/ferreteria
Estado de /srv/ferreteria
drwxr-x--x 751 marta ferreteria /srv/ferreteria
drwxrwx--- 770 marta ferreteria /srv/ferreteria/pedidos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios
-rw-rw-r-- 664 marta ferreteria /srv/ferreteria/stock.txt
-rw------- 600 marta ferreteria /srv/ferreteria/sueldos.txt
```

¿Por qué una forma falla y la otra no? Es lo de la clase 9, ahora con un script:

- **`./estado.sh`** le pide al núcleo que *ejecute* el archivo, y para eso el núcleo exige la `x`. El archivo se creó con `-rw-r--r--`, sin `x` para nadie: el núcleo lo rechaza y Bash informa el código 126, que quiere decir «lo encontré, pero no lo puedo ejecutar». Con la `x`, el núcleo lanza `/bin/bash`, que después tiene que abrir el archivo para leerlo: para ejecutar un script con `./` hacen falta la `x` y también la `r`. En una prueba propia, un script en `--x------` dio «Permission denied» y 126.
- **`bash estado.sh`** ejecuta `/bin/bash`, que sí tiene `x`, y Bash *abre el archivo para leerlo*. Para eso alcanza con la `r`.

Con `chmod u+x estado.sh` el dueño puede ejecutarlo, y `./estado.sh /srv/ferreteria` da lo mismo que `bash estado.sh`.

## Las comillas

Caso ficticio. Marta, dueña de `/srv/ferreteria`, crea una carpeta nueva, `/srv/ferreteria/precios viejos`, con un espacio en el nombre. Tomás no podría: en esa carpeta, `drwxr-x--x`, el grupo no tiene `w`. El sobrino había escrito una primera versión sin comillas, con `carpeta=$1` y `stat ... $carpeta`:

```text
$ ./estado.sh "/srv/ferreteria/precios viejos"
Estado de /srv/ferreteria/precios viejos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios
stat: cannot statx 'viejos': No such file or directory
```

Al usar `$carpeta` sin comillas, Bash corta el valor en cada espacio, lo que se llama **separación en palabras** (*word splitting*), y `stat` recibe dos argumentos: `/srv/ferreteria/precios` y `viejos`. El primero existe, así que el informe muestra los permisos **de otra carpeta**, sin ningún aviso, y el error que sí aparece habla de un `viejos` que nadie pidió. Con las comillas de `estado.sh`, `"$carpeta"` llega entero:

```text
$ ./estado.sh "/srv/ferreteria/precios viejos"
Estado de /srv/ferreteria/precios viejos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios viejos
-rw-rw-r-- 664 marta ferreteria /srv/ferreteria/precios viejos/lista.txt
```

La regla práctica: **toda variable que contiene una ruta va entre comillas dobles**, `"$1"`, `"$carpeta"`. Las comillas no frenan la expansión de `*` si el asterisco queda afuera, como en `"$carpeta"/*`.

> **Fuente:** los parámetros posicionales, `$#`, `"$@"` y el `#!/bin/bash` con `chmod +x`, adaptado de [Bash Shell Scripting/Positional Parameters](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Positional_Parameters), de los autores de Wikilibros, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: traducción, resumen y ejemplo propio. Que `foo = bar` llama a un programa `foo` y la lista de variables especiales, de «Shell Scripting» en [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester (MIT), que solo se enlaza (CC BY-NC-SA 4.0). El código 126, la separación en palabras y que `*` no incluye los nombres que empiezan con punto, de las secciones «EXIT STATUS», «Word Splitting» y «Pathname Expansion» de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), que solo se enlaza. Que el núcleo reconoce `#!` y lanza el intérprete, de [execve(2)](https://man7.org/linux/man-pages/man2/execve.2.html), que solo se enlaza. El caso, el script y las salidas (de pruebas propias) son propios.
