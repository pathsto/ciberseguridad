# Con qué cuenta corre el script

## «Puedo leer», ¿quién?

Caso ficticio. Marta le pide al sobrino algo más: que el informe diga qué archivos se pueden leer. Él agrega este script, `legibles.sh`:

```bash
#!/bin/bash
carpeta="$1"
for f in "$carpeta"/*; do
  if [ -r "$f" ]; then
    echo "puedo leer:    $f"
  else
    echo "no puedo leer: $f"
  fi
done
```

`for f in "$carpeta"/*` repite el bloque una vez por cada nombre que da la expansión, con ese nombre en `f`. `-r` pregunta si el archivo se puede leer. Pero ¿leer **quién**? `test` no mira los permisos por su cuenta: Bash le pregunta al kernel, con una llamada al sistema de la familia de `access`, si **el proceso que pregunta** puede leer ese archivo. La respuesta depende de la cuenta con la que corre el script, con las mismas reglas de la clase 9.

En la prueba, corrido con la única cuenta de la copia, sin privilegios y dueña de todo el árbol, que es el lugar de Marta (se muestra con la ruta de la clase 9):

```text
$ ./legibles.sh /srv/ferreteria
puedo leer:    /srv/ferreteria/pedidos
puedo leer:    /srv/ferreteria/precios
puedo leer:    /srv/ferreteria/stock.txt
puedo leer:    /srv/ferreteria/sueldos.txt
```

Esa salida es la observada. Que Marta vería lo mismo es una deducción: ella también es dueña de todo. El informe no dice nada de Tomás ni de Lucía.

## La misma pregunta, tres cuentas

Con lo que sabés de la clase 9 podés prever qué diría el script con otras cuentas. Estas tres son deducciones, no salidas observadas: la práctica te pide comprobarlas.

- **Con `sudo`, como root.** El kernel le saltea a root los controles de permisos de dueño, grupo y demás (los de la clase 9): para root, `-r` da verdadero en un archivo aunque sea `---------`. El informe diría «puedo leer» en todo, también en `sueldos.txt`, y eso no prueba que alguien más pueda leerlo. Ese salto tiene límites: no vale contra un montaje en solo lectura (clase 10), y para ejecutar, root necesita que el archivo tenga al menos una `x`.
- **Como Tomás**, con `sudo -u tomas`, que es del grupo `ferreteria`. En `sueldos.txt`, `-rw-------`, le toca la clase del grupo, `---`: diría «no puedo leer». Pero antes de eso, Tomás tiene que poder ejecutar el script: necesita la `r` del archivo si lo lanza con `bash`, la `x` y la `r` si lo lanza con `./` (el kernel pide la `x` y Bash después lo lee), y la `x` en cada carpeta del camino hasta él. Si el script está en la carpeta personal del sobrino y esa carpeta no le da `x` a Tomás, no llega a correr; y si el script solo recibió `chmod u+x`, la `x` es de la dueña y a Tomás le falta la del archivo.
- **Como Lucía**, que no es del grupo. En `/srv/ferreteria`, `drwxr-x--x`, le toca `--x`: puede pasar, pero no listar. Y la expansión de `*` necesita leer la lista de la carpeta. En una prueba propia, con una carpeta que le daba `x` y no `r` a la cuenta que corría el script, el resultado fue una sola línea, con el asterisco sin reemplazar:

  ```text
  no puedo leer: prueba-x/*
  ```

  Cuando `*` no encuentra nada, Bash lo deja como está, y el script le pregunta al kernel por un archivo llamado literalmente `*`. La misma línea saldría si la carpeta estuviera vacía o solo tuviera nombres que empiezan con punto. El informe no dice qué hay adentro ni por qué.

En los tres casos el script es el mismo; lo que cambia es la cuenta del proceso. Por eso `estado.sh` escribe en el encabezado con qué cuenta corrió: un informe sin ese dato no se puede interpretar.

## Leer los permisos o probarlos

Hay dos maneras de saber qué puede hacer una cuenta con un archivo:

| Manera | Qué hace | Qué necesita | Qué no muestra |
| --- | --- | --- | --- |
| **Probar** con esa cuenta (`sudo -u tomas ./legibles.sh`) | El kernel contesta por Tomás, con todas las reglas | Que Tomás pueda llegar al script y ejecutarlo | Nada de las otras cuentas |
| **Leer** los permisos con `stat` y deducir, como en la clase 9 | Vos aplicás las reglas a dueño, grupo y permisos de cada carpeta del camino | Poder ver cada componente del camino | Lo que no está en los permisos, como un montaje en solo lectura |

Ninguna de las dos necesita cambiar nada. Un script de informe **solo lee**: no corrige permisos por su cuenta. Si encuentra algo raro, lo informa, y la decisión de cambiarlo la toma una persona.

## Para decidir sin ayuda

Caso ficticio. El sobrino propone tres maneras de armar el informe diario de «qué puede leer cada cuenta» en `/srv/ferreteria`:

1. Correr `legibles.sh` con `sudo` una vez por día y mandarle la salida a Marta.
2. Copiar los scripts a `/usr/local/bin` con `sudo install -m 755` y correr `legibles.sh` una vez por cuenta, con `sudo -u marta`, `sudo -u tomas` y `sudo -u lucia`.
3. Correr `estado.sh` con `sudo` y que Marta deduzca qué puede cada cuenta a partir de dueño, grupo y permisos.

Antes del chequeo, decidí cuál firmarías, cuál descartarías y qué le falta a la tercera para ser completa. La lectura no lo resuelve.

## Para llevarte

- Un script es un archivo de comandos: para lanzarlo con `./` hacen falta la `x`, que pide el kernel, y la `r`, para que Bash lo lea; con `bash script`, alcanza con la `r`.
- Toda variable con una ruta va entre comillas dobles: sin ellas, un espacio parte la ruta y el script puede mirar otra carpeta sin avisar.
- Un script de administración comprueba sus argumentos, manda los errores a la salida de errores y devuelve un código de salida que diga la verdad.
- Lo que informa `-r`, `-w` o `-d` es para la cuenta que corre el script; con `sudo`, para root, que pasa los controles de permisos de dueño, grupo y demás, pero no un montaje en solo lectura.

> **Fuente:** que `-r` es verdadero si el archivo existe y se puede leer, y que un `*` sin coincidencias queda como está, de «CONDITIONAL EXPRESSIONS» y «Pathname Expansion» de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), que solo se enlaza. Que `access` contesta por la cuenta del proceso que pregunta, de [access(2)](https://man7.org/linux/man-pages/man2/access.2.html), y que root pasa los controles de permisos de archivos y para ejecutar necesita al menos una `x`, de «Bypassing permission checks» en [path_resolution(7)](https://man7.org/linux/man-pages/man7/path_resolution.7.html); las páginas de manual solo se enlazan. El caso, los scripts, la tabla y la salida (de pruebas propias, con la ruta y la cuenta cambiadas por las de la clase 9) son propios.
