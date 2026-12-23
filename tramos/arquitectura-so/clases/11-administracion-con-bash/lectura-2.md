# Qué avisa el script cuando algo sale mal

## Sin argumento

Caso ficticio. Un lunes, el sobrino lanza `./estado.sh` y se olvida de la carpeta. Esto es lo que aparece, recortado:

```text
$ ./estado.sh
Estado de
stat: cannot statx '': No such file or directory
lrwxrwxrwx 777 root root /bin
drwxr-xr-x 755 root root /boot
...
```

Sin argumento, `$1` está vacío, `carpeta` queda vacía, y `"$carpeta"/*` se convierte en `/*`: el informe muestra todo lo que hay en la raíz del sistema. El script no sabe que le faltó algo; hace lo que dice el texto. En un script que solo lee, el error es molesto. En uno que borra o cambia permisos sería grave: por eso un script de administración **comprueba sus argumentos antes de usarlos**.

## El código de salida

Cada proceso, al terminar, le deja al que lo lanzó un número chico, su **código de salida** (*exit status*). Por convención, `0` quiere decir que salió bien y cualquier otro número, que algo falló. Bash guarda el del último comando en `$?`, y lo pisa con el comando siguiente:

```text
$ stat -c '%n' /srv/ferreteria/stock.tx
stat: cannot statx '/srv/ferreteria/stock.tx': No such file or directory
$ echo "salida de stat: $?"
salida de stat: 1
$ echo "salida: $?"
salida: 0
```

El segundo `echo` muestra `0` porque `$?` ya es el código del primer `echo`, que salió bien. Algunos números tienen un significado fijo: Bash da 126 si encontró el programa pero no lo pudo ejecutar, como viste en la lectura anterior, y 127 si no lo encontró. Y no todo código distinto de 0 es una falla del programa: `grep` sale con 1 cuando no encontró lo que buscaba y con 2 cuando hubo un error de verdad.

Un script también tiene código de salida. Con `exit 2` termina y deja un 2. Si no llama a `exit`, o llama a `exit` sin número, deja el código del **último comando que corrió**.

## Una versión que avisa

El sobrino reescribe `estado.sh`:

```bash
#!/bin/bash
# estado.sh: informa permisos y dueños de una carpeta y de lo que tiene adentro.
# Solo lee: no cambia nada.
if [ "$#" -ne 1 ]; then
  echo "Uso: $0 CARPETA" >&2
  exit 2
fi
carpeta="$1"
if [ ! -d "$carpeta" ]; then
  echo "$0: $carpeta no es una carpeta o no la puedo ver" >&2
  exit 1
fi
echo "Estado de $carpeta, con la cuenta $(id -un)"
stat -c '%A %a %U %G %n' "$carpeta" "$carpeta"/*
resultado=$?
echo "Fin del informe"
exit "$resultado"
```

Lo nuevo:

- **`[ ... ]`** es el comando `test`: no escribe nada, solo sale con 0 si la condición se cumple y con 1 si no. `if` mira ese código. `"$#" -ne 1` compara números (*not equal*); `-d` pregunta si la ruta es una carpeta, y `!` invierte la respuesta.
- **`>&2`** manda el mensaje a la **salida de errores** (*standard error*), no a la salida normal. Así, `./estado.sh /srv/ferreteria > informe.txt` deja en el archivo solo el informe, y los errores siguen apareciendo en la pantalla.
- **`$(id -un)`** se reemplaza por lo que escribe `id -un`: el nombre de la cuenta con la que corre el script. La lectura 3 dice por qué conviene que el informe lo diga.
- **`resultado=$?`** guarda el código de `stat` justo después de que corre, antes de que el `echo` lo pise, y **`exit "$resultado"`** lo devuelve al final. Sin esas dos líneas, el script terminaría con el código del `echo "Fin del informe"`, 0, aunque `stat` hubiera fallado.

## Probarlo con lo que puede salir mal

```text
$ ./estado.sh
Uso: ./estado.sh CARPETA
$ echo $?
2
$ ./estado.sh /srv/ferreteria/stock.txt
./estado.sh: /srv/ferreteria/stock.txt no es una carpeta o no la puedo ver
$ echo $?
1
$ ./estado.sh /srv/ferreteria > informe.txt
$ echo $?
0
```

Cada caso deja un código distinto, y quien lance el script desde otro script puede decidir con ese número sin leer los mensajes: `./estado.sh /srv/ferreteria > informe.txt || echo "revisar el informe"`.

## Para completar: «o no la puedo ver»

El mensaje dice «no es una carpeta **o no la puedo ver**». ¿Por qué no alcanza con «no existe»? Pensá en la clase 9. Para que `-d` diga que `/srv/ferreteria/pedidos/viejos` es una carpeta, el kernel tiene que encontrarla, y para eso la cuenta que corre el script necesita la `x` en cada carpeta del camino. En la prueba, con `pedidos` sin `x` para la cuenta:

```text
$ [ -d /srv/ferreteria/pedidos/viejos ]; echo $?
1
$ stat /srv/ferreteria/pedidos/viejos
stat: cannot statx '/srv/ferreteria/pedidos/viejos': Permission denied
```

La carpeta existe. ¿Qué error devolvió el kernel, y qué dice eso sobre lo que prueba un `-d` falso? El chequeo lo pregunta.

> **Fuente:** el código de salida, `exit` con y sin número, `&&`, `||` y los códigos de `grep`, adaptado de [Bash Shell Scripting/Exit Status](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Exit_Status), de los autores de Wikilibros, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: traducción, resumen y ejemplo propio. `$?`, la salida de errores y las comparaciones de `test`, de «Shell Scripting» en [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester (MIT), que solo se enlaza (CC BY-NC-SA 4.0). Los códigos 126 y 127, `-d` y `-ne`, de las secciones «EXIT STATUS» y «CONDITIONAL EXPRESSIONS» de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), que solo se enlaza. El caso, el script y las salidas (de pruebas propias, con la ruta y la cuenta cambiadas por las de la clase 9) son propios.
