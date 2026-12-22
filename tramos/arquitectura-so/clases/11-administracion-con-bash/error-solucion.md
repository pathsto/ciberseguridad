# Solución: la guía rápida del sobrino

Las equivocadas son la **4**, la **7** y la **9**.

## Las tres equivocadas

**4. `for f in $(ls /srv/ferreteria)` no es seguro.** Es verdad que `ls`, cuando su salida va a otro programa, escribe un nombre por línea. Pero `$(...)` sin comillas pasa por la separación en palabras, y Bash corta en espacios, tabulaciones y saltos de línea, no solo en saltos de línea. En una prueba propia, con una carpeta `lista de precios` en el árbol:

```text
$ for f in $(ls /srv/ferreteria); do echo "[$f]"; done
[lista]
[de]
[precios]
[pedidos]
[precios]
[stock.txt]
[sueldos.txt]
```

Además, `ls` da los nombres sin la ruta: `f` vale `pedidos`, no `/srv/ferreteria/pedidos`, y el script los buscaría en la carpeta donde se lo lanzó. **Prueba mínima:** creá `~/prueba-estado/"precios viejos"` y compará `for f in $(ls ~/prueba-estado); do echo "[$f]"; done` con `for f in ~/prueba-estado/*; do echo "[$f]"; done`. La segunda da cada nombre entero y con su ruta, porque la expansión de nombres no pasa por la separación en palabras. **Qué hacía falta para darse cuenta:** el dato es cierto, la conclusión no; la separación en palabras no mira los saltos de línea solamente.

**7. Un `-d` falso no prueba que la carpeta no exista.** `-d` da falso si la ruta no existe, si existe y no es una carpeta, y también si el núcleo no dejó llegar a ella porque a la cuenta le falta la `x` en alguna carpeta del camino. **Prueba mínima**, con tu cuenta y sin `sudo`: `[ -d /srv/ferreteria/pedidos/prueba.txt ]; echo $?` da 1, igual que con un nombre que no existe, pero `stat /srv/ferreteria/pedidos/prueba.txt` dice `Permission denied`, no `No such file or directory` (si en la clase 9 creaste otro nombre en `pedidos`, usá ese). Por eso el mensaje de `estado.sh` dice «no es una carpeta o no la puedo ver». **Qué hacía falta:** recordar que `EACCES` y `ENOENT` son respuestas distintas del núcleo, y que `test` las junta en un solo «falso».

**9. Con `sudo`, `-r` contesta por root, no por quien escribió `sudo`.** `SUDO_USER` existe y guarda el nombre de quien lo pidió, pero es solo una variable de entorno: el núcleo no la mira. La prueba la contesta el núcleo para el proceso, y el proceso es de root, al que se le saltean los controles de lectura. **Prueba mínima:** `sudo bash -c '[ -r /srv/ferreteria/sueldos.txt ] && echo "puedo leer"; echo "$SUDO_USER"'` escribe «puedo leer» y tu nombre, aunque tu cuenta no pueda leer `sueldos.txt`: comprobalo con `cat /srv/ferreteria/sueldos.txt` sin `sudo`. **Qué hacía falta:** separar lo que el proceso *sabe* (una variable) de lo que el proceso *es* (su cuenta, que es lo que mira el núcleo).

## Las correctas que se les parecen

- **1 y 2** son las dos correctas, aunque forman un par. Ejecutar un archivo y leerlo son operaciones distintas: `./estado.sh` le pide al núcleo que lo ejecute, y el núcleo exige la `x` (después Bash lo lee, así que también hace falta la `r`); `bash estado.sh` ejecuta `/bin/bash`, que la tiene, y Bash solo lee el script. Por eso quitarle la `x` a un script no impide que lo corra quien puede leerlo.
- **5** es correcta y parece la pareja de la 4, pero es la otra cara: la expansión de nombres sí da cada nombre entero, aunque deja afuera los que empiezan con punto. La 4 falla por la separación en palabras; la 5 describe un límite real de `*` que el informe tiene que tener en cuenta.
- **6** es correcta: sin `exit`, el script deja el código del último comando, el `echo`. A diferencia de la 9, no habla de quién corre, sino de qué número queda en `$?`.
- **8** es correcta: `>` redirige la salida normal, y lo que va con `>&2` sigue a la pantalla. No tiene el defecto de la 9 porque describe algo que hace la shell, no algo que decide el núcleo según la cuenta.
- **3** es correcta: `$#` cuenta los argumentos, sin el nombre del script.

Atajos que no funcionan acá: las dos del primer par son correctas, la 4 y la 5 hablan de lo mismo y solo una está mal, y las equivocadas 7 y 9 no tienen pareja. Por el largo tampoco: las dos afirmaciones más largas son correctas; las equivocadas quedan repartidas entre las cortas y las del medio.
