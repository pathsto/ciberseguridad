# El inventario del criadero

Caso ficticio. Los archivos de una red inventada, la de un criadero de truchas, para armar su inventario; un verificador que lo compara con esos archivos, y una red nueva sorteada para repetirlo. Todo pasa en archivos: no abre conexiones, no prueba ningún equipo y no necesita permisos de administrador.

Hace falta Python 3.8 o más nuevo y, para los scripts cortos, Bash. En Windows el comando puede ser `py` en lugar de `python3`.

```sh
cd tramos/seguridad-redes/labs/01-inventario
bash preparar.sh
```

Sin Bash: `python3 red.py armar`.

| Archivo | Qué es |
| --- | --- |
| `red/` | La red de la clase: plano, tareas, `ss` de cada equipo, préstamos de DHCP, vecinos e intentos de conexión. No hace falta cambiar nada ahí. |
| `trabajo/inventario.txt` y `trabajo/hallazgos.txt` | Los completás vos, para la red de la clase. |
| `trabajo/ronda/` | Una red nueva, con los mismos archivos y sus dos para completar. |
| `red.py` | Arma la red nueva y compara. No tiene las respuestas anotadas: las saca de los archivos. Si lo leés antes de terminar, vas a ver cómo se resuelve. |

Para comprobar:

```sh
bash check.sh          # la red de la clase
bash check.sh ronda    # la red nueva
```

Sin Bash: `python3 red.py revisar clase` y `python3 red.py revisar ronda`.

- **`Todo coincide con los archivos.`** Salió con 0.
- **`MAL`**: dice qué renglón no coincide, sin dar la respuesta. Salió con 1.
- **Cualquier otro mensaje**: falta un archivo o no se pudo leer un renglón. Salió con 2.

El puerto se puede escribir `tcp/22` o `22/tcp`, las tareas van en cualquier orden y no importan las mayúsculas ni los acentos. El alcance puede ser `red` o `network`, y un servicio sin uso, `nadie` o `nobody`. De los archivos alcanza el nombre: `ss/archivos.txt`, `archivos.txt` o `archivos`.

Que todo coincida dice que tu inventario cuenta lo mismo que los archivos. No dice que el plano sea cierto ni que la lista de tareas esté completa.

`bash preparar.sh 7` arma siempre la misma red, la número 7. Para empezar de nuevo, cambiale el nombre a `trabajo/` y corré `preparar.sh` otra vez.

## De dónde salen los archivos

Son inventados. Las columnas de `ss` y los mensajes de `nc` y de `ip neigh` copian el formato que dieron esos programas en Debian 13 (iproute2 6.15.0 y netcat-openbsd 1.229). El de los préstamos es el que escribe `dnsmasq`. Las direcciones son privadas y las MAC empiezan con `02`, que marca una dirección puesta a mano y no de un fabricante.

## Mantenimiento

`bash probar.sh` resuelve la red de la clase, prueba otras formas válidas de escribir lo mismo y veintidós errores, y resuelve treinta y una redes nuevas con otro programa. Si hay `ss` y `nc`, comprueba además que su formato siga siendo el de los archivos, con un puerto propio en `127.0.0.1`. Trabaja en una carpeta temporal y no toca `trabajo/`.
