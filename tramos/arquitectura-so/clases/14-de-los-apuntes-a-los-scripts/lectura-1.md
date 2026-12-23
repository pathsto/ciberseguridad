# De la entrada del registro al script

## Repetir a mano no alcanza

Caso ficticio. El sobrino de Marta ya tiene el registro que armaste en la clase 13. La entrada 3 dice cómo se publicó la lista de precios: un archivo de cuatro líneas, un enlace que lo activa y otro que se borra. Marta le pide que cambie el puerto, y él vuelve a escribir todo a mano. Se saltea una línea y no lo nota.

El registro cuenta qué se hizo. Un **script** lo hace: los mismos pasos, en el mismo orden, sin olvidos. Para pasar de uno al otro hay que separar cuatro cosas que en el registro están mezcladas:

| En el registro | En el script | En la entrada 3 |
| --- | --- | --- |
| Lo que va a cambiar de una corrida a otra | Un **parámetro**: lo escribe quien lo corre | El puerto |
| Lo que es siempre igual | Un valor fijo, escrito una sola vez, arriba | `ferreteria`, `root /srv/ferreteria/precios` |
| Lo que tiene que estar antes | Un **requisito**: el script lo comprueba y no lo inventa | nginx instalado, `/srv/ferreteria/precios` con su lista |
| Lo que decidió una persona | Queda en la documentación | Por qué solo `127.0.0.1` |

Todo lo que está en la primera fila y no se vuelve parámetro obliga a editar el script para usarlo. Todo lo que se vuelve parámetro sin necesidad es una cosa más que se puede escribir mal.

## Una carpeta de ensayo

Un script que escribe en `/etc` no se prueba por primera vez en `/etc`. El sobrino suma un segundo parámetro, la **raíz**: la carpeta de la que cuelga todo. En el servidor va a ser `/`. Para probar es `/tmp/ensayo`, una carpeta que tiene adentro su propio `etc/nginx` y su propio `srv`. El script es el mismo; cambia dónde escribe.

El ensayo no necesita Debian, ni nginx, ni `sudo`: son carpetas, archivos y enlaces. Mientras se ensaya, la raíz nunca es `/` y el script nunca se corre con `sudo`.

## Un caso resuelto: la entrada 3

Esta es la traducción directa:

```bash
#!/bin/bash
# sitio-v1.sh: la entrada 3 del registro, en el mismo orden
raiz="${1%/}"
puerto="$2"
sitio="$raiz/etc/nginx/sites-available/ferreteria"
echo "server {
    listen 127.0.0.1:$puerto;
    root /srv/ferreteria/precios;
}" > "$sitio"
ln -s "$sitio" "$raiz/etc/nginx/sites-enabled/ferreteria"
rm "$raiz/etc/nginx/sites-enabled/default"
```

1. **`raiz="${1%/}"`** toma el primer argumento y, si termina en `/`, le saca esa barra. Así `/tmp/ensayo/` y `/tmp/ensayo` dan lo mismo, y `/` queda vacío: `"$raiz/etc"` es `/etc`, y no `//etc`.
2. **`puerto="$2"`** es el segundo argumento. Entra en el texto del archivo porque las comillas son dobles.
3. **El `echo` con cuatro líneas** reemplaza a `nano`. Un editor espera a una persona; un script no puede. El `>` crea el archivo o, si ya estaba, lo reemplaza entero.
4. **`ln -s` y `rm`** son los de la entrada, con la raíz adelante.

Dos valores que en el registro eran texto, el puerto y la raíz, ahora se eligen al llamarlo:

```text
$ ./sitio-v1.sh /tmp/ensayo 8080
$ echo $?
0
```

El archivo que escribe es idéntico, byte por byte, al que se escribía a mano: el hash SHA-256 empieza con `a3dba4b84748`, el mismo que figura en la clase 13. Esa es la primera prueba de una traducción: que llegue al mismo resultado, no que se parezca al original.

## La segunda vez

Al otro día, el sobrino no recuerda si lo había corrido. Lo corre de nuevo, por las dudas:

```text
$ ./sitio-v1.sh /tmp/ensayo 8080
ln: failed to create symbolic link '/tmp/ensayo/etc/nginx/sites-enabled/ferreteria': File exists
rm: cannot remove '/tmp/ensayo/etc/nginx/sites-enabled/default': No such file or directory
$ echo $?
1
```

Dos errores y un código 1. ¿Se rompió algo? El registro no contesta eso, porque cuenta un camino que empezaba en una máquina sin el sitio. El script repite el camino aunque ya haya llegado. Antes de seguir, escribí qué hay ahora en esas dos carpetas y si el sitio quedó bien o mal.

Las salidas de esta clase son de pruebas propias con Bash 5.2.37 y GNU coreutils 9.5, en una carpeta de ensayo, sin máquina virtual ni nginx. Se repitieron con el Bash 3.2.57 y las herramientas de macOS: dan los mismos códigos, y los mensajes de `ln`, `rm` y `mkdir` cambian un poco.

> **Fuente:** los parámetros posicionales, adaptado de [Bash Shell Scripting/Positional Parameters](https://en.wikibooks.org/wiki/Bash_Shell_Scripting/Positional_Parameters), de los autores de Wikilibros, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: resumen y ejemplo propio. Que `$1` es el primer argumento de un script o de una función, de «Shell Scripting» en [Shell Tools and Scripting](https://missing.csail.mit.edu/2020/shell-tools/), de The Missing Semester (MIT), que solo se enlaza (CC BY-NC-SA 4.0). `${1%/}`, de «Parameter Expansion» en [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html), que solo se enlaza. El caso, el script, la tabla y las salidas son propios.
