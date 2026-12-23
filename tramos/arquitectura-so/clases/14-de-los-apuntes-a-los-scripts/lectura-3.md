# Cortar a tiempo, en orden y con un resultado esperado

## Si un paso falla, el siguiente no corre

Bash no se detiene cuando un comando falla: sigue con la línea de abajo. En un script que informa, eso ensucia la salida. En uno que configura, el paso siguiente trabaja sobre algo que no está. Por eso cada paso que cambia algo termina en `|| exit 1`: si sale mal, el script corta ahí, con un código distinto de 0.

Cortar tiene un costo: la máquina puede quedar por la mitad, con el archivo escrito y sin el enlace. Se reduce de dos maneras:

- **Comprobar todo antes de cambiar algo.** Los argumentos y los requisitos van arriba. Si falta una carpeta, conviene saberlo cuando todavía no se tocó nada.
- **Que se pueda volver a correr.** Se arregla la causa y se corre el mismo script. En una prueba, la primera corrida no pudo crear el enlace y salió con 1; después de corregir los permisos de la carpeta, la segunda dio:

```text
$ ./2-sitio.sh /tmp/ensayo 9090
igual:    /tmp/ensayo/etc/nginx/sites-available/ferreteria
cambiado: /tmp/ensayo/etc/nginx/sites-enabled/ferreteria
quitado:  /tmp/ensayo/etc/nginx/sites-enabled/default
```

Retomó donde había quedado, sin deshacer nada a mano.

## Comprobar los argumentos

```bash
if [ "$#" -ne 2 ] || [[ "$1" != /* ]]; then
  echo "Uso: $0 RAIZ PUERTO (RAIZ empieza con /)" >&2
  exit 2
fi
```

`[[ "$1" != /* ]]` compara con un patrón: se cumple si `$1` **no** empieza con `/`. Frena dos accidentes. Uno es una ruta relativa, que dejaría un enlace roto. El otro es peor: si alguien escribe `./2-sitio.sh "$ensayo" 8080` y la variable está vacía, el script recibe dos argumentos, y el primero es un texto vacío. Con la raíz vacía, `"$raiz/etc"` es el `/etc` de verdad. El puerto se comprueba igual, antes de usarlo, en el 2 y en el 3.

## Tres scripts y un orden

La instalación se parte en tres, según qué toca cada uno:

| Orden | Script | Qué deja listo | Qué necesita antes |
| --- | --- | --- | --- |
| 1 | `1-paquetes.sh` | nginx y curl instalados | Debian, red y root |
| 2 | `2-sitio.sh RAIZ PUERTO` | Lo **escrito**: el archivo y los enlaces | El 1, y `/srv/ferreteria/precios` |
| 3 | `3-servicio.sh PUERTO` | Lo **cargado** y lo que pasa **al arrancar** | El 2, con el mismo puerto |

El número en el nombre dice el orden, y cada script comprueba lo que puede de lo que necesita. Solo el 2 se puede ensayar entero en una carpeta, sin `sudo`; el 1 no se ensaya. Para esta clase, ninguno de los tres se corrió en un servidor con Debian 13. El 3 habla con un servicio que está corriendo:

```bash
nginx -t || exit 1
systemctl is-enabled --quiet nginx || systemctl enable nginx || exit 1
systemctl reload-or-restart nginx || exit 1
```

La segunda línea es «mirar y cambiar solo si hace falta» en una sola: si nginx ya está habilitado, `enable` no corre. `reload-or-restart` recarga el servicio y, si estaba parado, lo arranca.

Esas tres líneas pueden salir bien y el sitio no contestar. Como viste en la clase 13, si el puerto está ocupado, nginx sigue con lo anterior y `reload` no avisa. Por eso el script termina con un pedido de verdad, con `curl`, y sale con 1 si no recibe la lista.

## Un atajo que parece mejor

Caso ficticio. El sobrino junta todo en un script y agrega una mejora: «si el archivo no cambió, ¿para qué recargar?».

```bash
if [ -f "$sitio" ] && [ "$(cat "$sitio")" = "$contenido" ]; then
  echo "igual:    $sitio"
else
  echo "$contenido" > "$sitio" || exit 1
  echo "cambiado: $sitio"
  nginx -t || exit 1
  systemctl reload nginx || exit 1
fi
echo "listo"
```

El servidor contesta en el 8080. El sobrino lo corre con 9090 y `nginx -t` falla, porque otro sitio de la misma máquina tiene un error: el script sale con 1. Corrige ese otro archivo y vuelve a correr el suyo. Antes del chequeo, escribí qué líneas muestra esta segunda corrida, con qué código sale y en qué puerto contesta nginx. La lectura no lo resuelve.

## El resultado esperado

Un script se entrega con una hoja, `ORDEN.md`, que contesta seis preguntas:

1. **Qué tiene que existir antes**, y que los scripts no crean.
2. **En qué orden** se corren, con qué argumentos y con qué cuenta. Aparte, cómo se ensayan, sin `sudo` y con una carpeta en lugar de `/`.
3. **Qué se espera ver** la primera vez, y con qué código.
4. **Qué se espera ver** la segunda vez.
5. **Qué hacer si uno falla**: qué mirar y desde cuál seguir.
6. **Qué no hacen**, y cómo se deshace.

«Tiene que andar» no es un resultado esperado. «Sale con 0, y `curl -i http://127.0.0.1:8080/lista.txt` da 200» sí: otra persona puede compararlo con lo que le dio y saber si se desvió.

## Para llevarte

- Lo que cambia entre corridas es un parámetro; lo que tiene que estar antes, un requisito que se comprueba.
- Idempotente quiere decir que correrlo de nuevo deja lo mismo. Se comprueba mirando el estado, no la falta de errores.
- Primero se comprueba todo, después se cambia. Si un paso falla, el script corta y se puede volver a correr.
- El orden y el resultado esperado se escriben. Un script sin eso solo lo puede usar quien lo hizo.

> **Fuente:** `reload-or-restart`, `is-enabled` y `enable`, de [systemctl(1)](https://manpages.debian.org/trixie/systemd/systemctl.1.en.html); que nginx vuelve a la configuración anterior si no puede aplicar la nueva, de [Controlling nginx](https://nginx.org/en/docs/control.html); `[[ ]]`, de [bash(1)](https://manpages.debian.org/trixie/bash/bash.1.en.html). Todo eso solo se enlaza. El caso, los scripts y `ORDEN.md` son propios. La salida de `2-sitio.sh` es de una prueba propia, con las versiones de la lectura 1; `1-paquetes.sh` y `3-servicio.sh` no se corrieron con apt, nginx ni systemd.
