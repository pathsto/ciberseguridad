# Solución de referencia: un informe del servidor de prueba

Las salidas que se muestran son de pruebas propias, con Bash 5.3, GNU coreutils 9.7 y GNU findutils 4.10, en una copia del árbol de la clase 9 hecha con **una sola cuenta sin privilegios, dueña de toda la copia**; la ruta y los nombres de dueño, grupo y cuenta se cambiaron por los de la clase 9. Los permisos no se cambiaron: cuando la prueba necesitó otro modo, se muestra el modo real y se dice aparte qué daría el de la clase 9. Cada salida dice cómo se obtuvo. Debian 13 trae Bash 5.2, con los mismos mensajes para estos casos. Lo que depende de root o de otras cuentas (Marta como cuenta distinta, Tomás, Lucía) no se observó y no se muestra como salida: se deduce con las reglas de la clase 9 y de la lectura 3, y tenés que compararlo con lo que te dio a vos. Si algo tuyo no coincide, buscá primero qué cambió: un nombre creado en otra clase, otro número de cuenta o un grupo que no se sumó.

## 1. Lo que dicen los textos

- `$0` es el nombre con que se lanzó el script; `$1` a `$9`, los argumentos; `$@`, todos; `$#`, cuántos, sin contar `$0`; `$?`, el código del último comando; `$$`, el PID del proceso del script.
- El ejemplo de The Missing Semester recorre sus argumentos, busca `foobar` en cada archivo y, si `grep` no sale con 0, **le agrega** `# foobar` al final con `>>`. Modifica los archivos que recibe, y, como trata el error de un archivo inexistente igual que «no encontrado», también puede crear archivos nuevos.
- «EXIT STATUS»: 127 si no encuentra el programa, 126 si lo encuentra y no lo puede ejecutar. `exit` sin número deja el código del último comando.
- «Pathname Expansion»: si un patrón no coincide con nada y `nullglob` está apagada, la palabra queda como está, con el asterisco.

Lo que esto no demuestra: que tu Bash se comporte así. Eso lo dicen los tramos siguientes.

## 2. El script a mano

Recién creado, el script es `-rw-r--r--` (con la máscara `0022`; con `0002`, `-rw-rw-r--`). Con la ruta sola da `Permission denied` y código 126; con `bash ~/scripts/estado.sh` corre, porque Bash solo necesita leerlo. Después de `chmod u+x`, las dos formas dan lo mismo.

**Sin `sudo`.** Tu cuenta no es Marta ni del grupo `ferreteria`: en `/srv/ferreteria`, `drwxr-x--x`, le toca `--x`. Puede pasar, así que `stat` de la carpeta misma funciona, pero no puede leer su lista, y el `*` queda sin reemplazar. Observado en una prueba con una carpeta que le daba `x` y no `r` a la cuenta que corría el script. Como esa cuenta era la dueña, la carpeta tenía modo 100, `d--x------`, que le deja a la dueña solo la `x`; se muestra con la ruta y el dueño de la clase 9, y con el modo real:

```text
Estado de /srv/ferreteria
d--x------ 100 marta ferreteria /srv/ferreteria
stat: cannot statx '/srv/ferreteria/*': No such file or directory
```

El error dice «No such file or directory» porque `stat` buscó un archivo que se llama literalmente `*`. No dice que la carpeta esté vacía. En tu máquina, la segunda línea va a decir `drwxr-x--x 751 marta ferreteria /srv/ferreteria` (deducido): cambia el modo que se muestra, pero no lo que le toca a tu cuenta, `--x`, ni el error.

**Con `sudo`** (deducido, no observado), root lee la lista y aparecen las cuatro entradas, como las que se vieron en la lectura 1 con la cuenta dueña.

**Las comillas.** En la versión sin comillas, la línea `stat -c '%A %a %U %G %n' $carpeta $carpeta/*` le pasa a `stat` **cuatro** operandos: `$carpeta` se parte en `.../prueba-estado/precios` y `viejos`, y `$carpeta/*` en `.../prueba-estado/precios` y `viejos/*`, que no coincide con nada y queda con el asterisco. Observado con una copia en una carpeta de prueba (`bash -x` mostró `+ stat -c '%A %a %U %G %n' pe/precios viejos pe/precios 'viejos/*'`):

```text
Estado de pe/precios viejos
stat: cannot statx 'pe/precios': No such file or directory
stat: cannot statx 'viejos': No such file or directory
stat: cannot statx 'pe/precios': No such file or directory
stat: cannot statx 'viejos/*': No such file or directory
```

Si existiera una carpeta `precios` al lado, el informe mostraría sus permisos sin ningún aviso, como en la lectura 1. La versión con comillas muestra la carpeta pedida y su `lista.txt`.

Lo que no demuestra: que el script esté bien para cualquier nombre. Un nombre que empieza con `-` o tiene un salto de línea necesita más cuidado, y no se probó.

## 3. Argumentos y códigos de salida

| Caso | Pantalla | `informe.txt` | Código |
| --- | --- | --- | --- |
| Sin argumento | `Uso: ... CARPETA` | vacío | 2 |
| Dos argumentos | `Uso: ... CARPETA` | vacío | 2 |
| `stock.txt` | `... no es una carpeta o no la puedo ver` | vacío | 1 |
| `/srv/ferretería` | `... no es una carpeta o no la puedo ver` | vacío | 1 |
| `precios viejos` | nada | encabezado, carpeta, `lista.txt`, fin | 0 |
| Carpeta vacía | `stat: cannot statx '.../vacia/*': No such file or directory` | encabezado, carpeta, fin | 1 |
| `pedidos`, sin `sudo` | `stat: cannot statx '/srv/ferreteria/pedidos/*': Permission denied` | encabezado, carpeta, fin | 1 |

`informe.txt` queda vacío en las filas en las que el script sale antes del encabezado: el `>` lo crea, o lo vacía, antes de que el script empiece.

**La carpeta vacía y `pedidos`.** En las dos, el `*` no encontró nombres y quedó como está. En la vacía, el kernel buscó un archivo llamado `*` y no lo encontró. En `pedidos`, `drwxrwx---`, a tu cuenta le toca `---`: no puede leer la lista ni pasar, y el kernel frena la búsqueda con `EACCES` antes de saber si `*` existe. El código es 1 porque es el de `stat`, guardado en `resultado`. El script no te dice si `pedidos` está vacía: lo diría `sudo ls -A /srv/ferreteria/pedidos`, o la misma consulta con `sudo -u tomas`, que es del grupo.

**`nullglob`.** Con `shopt -s nullglob`, un patrón sin coincidencias desaparece en vez de quedar con el asterisco. En la carpeta vacía, el informe muestra solo la carpeta y sale con 0, que es lo correcto. Pero en `pedidos` también desaparece, y el informe sale con 0 sin avisar que no pudo mirar adentro: se pierde justamente la señal que querías. Una respuesta razonable es usarla y agregar una comprobación aparte de si la cuenta puede leer la lista, por ejemplo `[ -r "$carpeta" ] && [ -x "$carpeta" ] || echo "$0: no puedo listar $carpeta" >&2`, o no usarla y documentar qué quiere decir el asterisco en el error. Las dos se defienden; lo que no se defiende es usarla sin pensar en `pedidos`.

**Sin `if`:** `~/scripts/estado.sh /srv/ferreteria > informe.txt || echo "revisar el informe"`. Con `/srv/ferreteria` y `sudo` no escribe nada; con `pedidos` sin `sudo`, escribe «revisar el informe».

## 4. Quién lo corre

**`sudo -u tomas ~/scripts/legibles.sh`** da `Permission denied` (deducido, no observado), y hay dos obstáculos posibles. El primero es tu carpeta personal: en Debian 13, `adduser` la crea con 0700 salvo que se cambie `DIR_MODE` en su configuración, según [adduser.conf(5)](https://manpages.debian.org/trixie/adduser/adduser.conf.5.en.html), y a Tomás le toca la clase de las demás, sin `x`. El segundo es el script mismo, aunque todas las carpetas le dieran paso: `chmod u+x` solo le agrega la `x` a la dueña. Observado con la cuenta de prueba: desde 0644 queda 0744, `-rwxr--r--`, y desde 0664, 0764. En los dos casos a Tomás le toca `r--`, y para lanzarlo con su ruta el kernel le exige la `x`. En `namei -l` hay que mirar todas las líneas, también la última, la del script. La copia en `/usr/local/bin`, de root con 755, resuelve los dos obstáculos: la carpeta y el archivo dan `r-x` a las demás. La pueden ejecutar todas las cuentas y modificar solo root: las demás tienen `r-x`, sin `w`, en el archivo y en la carpeta.

**La tabla esperada**, deducida y no observada, con el árbol de la clase 9 sin cambios:

| Nombre | Tu cuenta | `sudo` | `-u marta` | `-u tomas` | `-u lucia` |
| --- | --- | --- | --- | --- | --- |
| `pedidos` | — | puedo leer | puedo leer | puedo leer | — |
| `precios` | — | puedo leer | puedo leer | puedo leer | — |
| `stock.txt` | — | puedo leer | puedo leer | puedo leer | — |
| `sueldos.txt` | — | puedo leer | puedo leer | **no puedo leer** | — |

La raya quiere decir que el script no llega a ver ese nombre: para tu cuenta y para Lucía, `/srv/ferreteria` da `--x`, y el script escribe una sola línea, `no puedo leer: /srv/ferreteria/*`. Tomás, del grupo, tiene `r-x` en la carpeta y `---` en `sueldos.txt`. La columna de `sudo` dice «puedo leer» en todo porque root pasa los controles de lectura, como dice «Bypassing permission checks»: es la misma columna que la de Marta, pero por otra razón.

**`find`.** Con `sudo`, en el árbol de la clase 9 sin cambios no aparece nada y sale con 0: nada tiene la `w` para las demás. Con `sudo -u lucia`, tampoco aparece nada, pero sale con 1 y escribe `find: '/srv/ferreteria': Permission denied`, como en esta prueba con una carpeta sin `r` para la cuenta:

```text
find: 'prueba-x': Permission denied
```

La salida vacía de Lucía no demuestra nada sobre lo que hay adentro: `find` no pudo entrar. Lo que lo dice es el código 1 y el mensaje.

Lo que no demuestra: lo que pasa con un montaje en solo lectura o con otras reglas que no están en los permisos; ninguna columna lo mira.

## 5. El informe de hoy

**La predicción esperada:** `estado.sh` con `sudo` muestra `fotos de productos` en 777 y no muestra `.sueldos.bak`, porque `*` no incluye los nombres que empiezan con punto. `find -perm -o=w` muestra `fotos de productos` y tampoco `.sueldos.bak`, que no tiene la `w` para las demás. Es decir: los scripts de los tramos 3 y 4 avisan de lo menos grave y no del problema serio.

```text
Estado de /srv/ferreteria, con la cuenta marta
drwxr-x--x 751 marta ferreteria /srv/ferreteria
drwxrwxrwx 777 marta ferreteria /srv/ferreteria/fotos de productos
drwxrwx--- 770 marta ferreteria /srv/ferreteria/pedidos
drwxr-xr-x 755 marta ferreteria /srv/ferreteria/precios
-rw-rw-r-- 664 marta ferreteria /srv/ferreteria/stock.txt
-rw------- 600 marta ferreteria /srv/ferreteria/sueldos.txt
Fin del informe
```

Esa salida es la observada con la cuenta dueña de la copia, mostrada como `marta`. Con `sudo`, el encabezado va a decir `root`, y la lista, por deducción, va a ser la misma, porque root también puede leer la carpeta.

**Lo que hay que encontrar.** `.sueldos.bak` es una copia de los sueldos con `-rw-r--r--`. Lucía no puede listar `/srv/ferreteria`, pero tiene la `x`: si conoce o adivina el nombre, `cat /srv/ferreteria/.sueldos.bak` le funciona, porque para abrir un archivo cuyo nombre se conoce alcanza con la `x` de cada carpeta y la `r` del archivo. Es la misma información que `sueldos.txt` protege con 600, ahora abierta para todas las cuentas. `fotos de productos` en 777, sin la `t`, deja que cualquier cuenta cree, borre o renombre lo que hay adentro, aunque no sea suyo (clase 9).

**El cambio en los scripts**, con su prueba. Para que los nombres con punto entren, `shopt -s dotglob` antes del `stat`; y para buscar lo que se puede leer sin ser dueño ni del grupo, no solo lo que se puede escribir, un `find` más:

```sh
find "$carpeta" -type f -perm -o=r -exec stat -c '%A %a %U %G %n' {} +
```

En la prueba, ese `find` mostró `.sueldos.bak` junto con `stock.txt` y `precios/lista.txt`, que deben ser legibles. El script no puede saber cuál es un problema: el informe tiene que mostrarlos y la persona decide. Una mejora es que el informe compare con una lista de lo esperado y marque lo nuevo.

**La recomendación**, que hace Marta o quien administre el servidor, no el script: borrar `.sueldos.bak` (o, si hace falta un backup, guardarlo en 600 fuera de la carpeta compartida), y pasar `fotos de productos` a 770, o a 1770 si varias cuentas del grupo van a subir fotos y no deberían poder borrar las de otras.

**Lo que no se puede saber.** Si alguien ya leyó `.sueldos.bak`: los permisos no guardan quién abrió un archivo, y la fecha de último acceso de `stat` no es confiable para eso (Linux monta por defecto con `relatime`, que no la actualiza en cada lectura, según [mount(8)](https://man7.org/linux/man-pages/man8/mount.8.html)). Tampoco quién creó los dos nombres: dicen `marta` porque `install -o marta` los dejó así, y el dueño de un archivo no prueba quién lo hizo. Para saberlo haría falta un log (archivo de registro) de lo que se corrió con `sudo`, que no está en los permisos.
