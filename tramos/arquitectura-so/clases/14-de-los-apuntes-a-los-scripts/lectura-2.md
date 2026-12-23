# Correrlo dos veces y llegar a lo mismo

## Dos fallas opuestas

`sitio-v1.sh` dio dos errores en la segunda corrida, pero el sitio quedó bien: el archivo se reescribió igual, el enlace ya estaba y `default` ya no. Los errores hablaban de pasos hechos.

Caso ficticio. Al sobrino le molestan los mensajes y los hace desaparecer. Usa `ln -sf`, que reemplaza el enlace si ya está, y `rm -f`, que no se queja si no hay nada que borrar. De paso, cambia `>` por `>>`, «para no pisar lo que hubiera». Dos corridas:

```text
$ ./sitio-agrega.sh /tmp/ensayo 8080
$ ./sitio-agrega.sh /tmp/ensayo 8080
$ echo $?
0
$ cat /tmp/ensayo/etc/nginx/sites-available/ferreteria
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
server {
    listen 127.0.0.1:8080;
    root /srv/ferreteria/precios;
}
```

Ningún error, código 0 y el archivo mal: `>>` agrega al final, y agregó dos veces. La primera versión se quejaba con el resultado bien; esta no se queja con el resultado mal. **Que un script termine sin errores no dice en qué estado quedó la máquina.** Para saberlo hay que mirar el estado.

## Idempotente

Un script es **idempotente** (*idempotent*) si correrlo varias veces, con los mismos argumentos, deja la máquina igual que correrlo una. No es lo mismo que «no da error», ni que «la segunda vez no hace nada»: habla del estado en el que queda.

Se consigue cambiando la pregunta de cada paso. La entrada del registro dice qué hacer: «creá el enlace». El script idempotente dice **cómo tiene que quedar**: «tiene que haber un enlace, y llevar a este archivo». De ahí sale siempre la misma forma:

1. **Mirar** cómo está.
2. **Si ya está como se pide**, decirlo y no tocar nada.
3. **Si no**, cambiarlo y decirlo.

Algunos comandos ya funcionan así:

| Comando | La segunda vez |
| --- | --- |
| `mkdir -p carpeta` | La carpeta está: sale con 0 y no toca lo que tiene adentro. Sin `-p`, da error |
| `chmod 644 archivo` | Vuelve a dejar 644, estuviera como estuviera |
| `echo … > archivo` | Reescribe el archivo entero con el mismo texto |
| `echo … >> archivo` | **No:** agrega otra vez |

## Un caso resuelto: el archivo del sitio

```bash
contenido="server {
    listen 127.0.0.1:$puerto;
    root /srv/ferreteria/precios;
}"
if [ -f "$sitio" ] && [ "$(cat "$sitio")" = "$contenido" ]; then
  echo "igual:    $sitio"
else
  if [ -f "$sitio" ]; then
    echo "antes decía:"
    cat "$sitio"
  fi
  echo "$contenido" > "$sitio" || exit 1
  echo "cambiado: $sitio"
fi
```

- **`contenido`** guarda cómo tiene que quedar el archivo, con sus cuatro líneas.
- **`[ -f … ]`** pregunta si el archivo está, y `"$(cat "$sitio")"` se reemplaza por lo que dice. Se comparan los dos textos **enteros**: si alguien tocó una línea, no son iguales.
- **«antes decía»** muestra el valor anterior antes de pisarlo. Es el segundo dato del registro, el que no se puede recuperar después.
- **`|| exit 1`** corta el script si no se pudo escribir. La lectura 3 explica por qué.

Con un `>` solo también sería idempotente. La comparación agrega otra cosa: la salida dice qué cambió. Si corrés el script en un servidor que creías al día y dice «cambiado», te enteraste de algo.

Ese archivo pasa a ser del script. Si alguien lo edita a mano, la corrida siguiente vuelve a escribir su versión. Los cambios se hacen en el script o en sus parámetros. Antes de este paso, el script completo comprueba que en ese lugar no haya un enlace: `>` lo seguiría y escribiría en el archivo al que lleva.

## Para completar: el enlace

El segundo paso, con una razón que falta:

```bash
if [ "$(readlink "$enlace")" = "$sitio" ]; then
  echo "igual:    $enlace"
elif [ -e "$enlace" ] || [ -L "$enlace" ]; then
  echo "$enlace ya existe y no lleva a $sitio" >&2
  exit 1
else
  ln -s "$sitio" "$enlace" || exit 1
  echo "cambiado: $enlace"
fi
```

`readlink` escribe la ruta que guarda un enlace. `-e` pregunta si hay algo con ese nombre y `-L`, si es un enlace simbólico. Hacen falta las dos: con un enlace roto, `-e` da falso.

El caso del medio se detiene. El sobrino propone borrarlo: «`ln -sf` lo pisa y listo, así nunca falla». Completá: conviene detenerse porque lo que hay ahí con ese nombre… El chequeo lo pregunta.

> **Fuente:** la definición de idempotencia de un programa que cambia el estado de un sistema, adaptado de «Computer science meaning» en [Idempotence](https://en.wikipedia.org/wiki/Idempotence), de los autores de Wikipedia, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: traducción, resumen y aplicación a un script. `mkdir -p`, `ln -f` y `readlink`, de las páginas de GNU coreutils en Debian 13: [mkdir(1)](https://manpages.debian.org/trixie/coreutils/mkdir.1.en.html), [ln(1)](https://manpages.debian.org/trixie/coreutils/ln.1.en.html) y [readlink(1)](https://manpages.debian.org/trixie/coreutils/readlink.1.en.html); `-e`, `-f` y `-L`, de «CONDITIONAL EXPRESSIONS» en [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html). Las páginas de manual solo se enlazan. El caso, los fragmentos y las salidas (de pruebas propias, con las versiones de la lectura 1) son propios.
