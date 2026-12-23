# Escribir y probar una regla de Suricata

Caso ficticio. Una fábrica de acordeones quiere saber si alguien pide una página interna que ya nadie debería usar. Con ocho capturas guardadas se practica a escribir la regla, a predecir dónde avisa y a probar también lo que no tiene que avisar. Todo lee archivos: ningún paso captura tráfico ni mira una red.

Necesitás Linux o macOS, Bash y Python 3.9 o posterior. En Windows sirve WSL o una máquina virtual con Linux. Para probar tu propia regla hace falta además Suricata, en una máquina virtual con Debian 13. Sin Suricata usás los avisos guardados de tres reglas. No hacen falta cuentas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `leer.py` | `captura` muestra lo que se dijo en una conexión. `avisos` arma una tabla con los avisos de cada `eve.json`. |
| `datos/captura-1.pcap` a `captura-8.pcap` | Las capturas de la práctica. |
| `reglas/A.rules`, `B.rules` y `C.rules` | Tres candidatas. Abrilas en la parte 4. |
| `reglas/ronda.rules` | La regla de la parte 6. |
| `datos/eve/` | Lo que escribió Suricata con cada candidata y cada captura: sus `eve.json`, guardados como `eve.jsonl` porque traen un objeto JSON por renglón. |
| `preparar.sh` | Crea `trabajo/`, con `mia.rules`, `respuestas.txt` y seis capturas nuevas. |
| `correr.sh` | Pasa una regla por las capturas con Suricata. |
| `check.sh` | Revisa lo que escribiste y dice qué captura mirar. |

`capturas.py` y `revisar.py` arman las capturas: abrilos después de la parte 6. `probar.sh` es para quien mantiene la clase y resuelve la práctica: no lo abras antes de terminar.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 leer.py captura datos/captura-1.pcap
nano trabajo/mia.rules
nano trabajo/respuestas.txt
bash check.sh regla
bash check.sh candidatas
python3 leer.py avisos datos/eve/A
bash check.sh nuevas
bash check.sh ronda
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 3` arma siempre la ronda 3. Para empezar otra, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las cuatro partes.

En `respuestas.txt` va el nombre del renglón y las capturas que dan aviso: `A 1 4`, `ronda b e`, o `A ninguna`.

## Suricata, sin mirar la red

En Debian, instalarlo deja un servicio encendido que mira la red. Apagalo antes de seguir:

```sh
sudo apt update
sudo apt install suricata
sudo systemctl disable --now suricata
```

Acá se usa siempre con `-r`, que lee un archivo, y como usuario común. `correr.sh` hace esto con cada captura, después de revisar la regla con `-T`:

```sh
suricata -r CAPTURA -S REGLA -l CARPETA
```

Cuando termines podés sacarlo con `sudo apt remove suricata`.

## Si algo falla

- **«No such file or directory»** o **«No puedo abrir»**: no estás en la carpeta del laboratorio. `pwd` muestra en cuál estás.
- **«Suricata no está en esta máquina»** o **«sin probar»**: seguí la vía sin Suricata.
- **`no terminating ";" found`**: falta un punto y coma, casi siempre el último, antes del paréntesis.
- **`Signature missing required value "sid"`**: falta el `sid`.
- **`is not a valid direction modifier`**: antes de la flecha va una dirección **y** un puerto.
- **`startswith needs a preceding content option`**: `startswith` va justo después de su `content`.
- **`mixes keywords with conflicting directions`**: pediste mirar el pedido y a la vez lo que va hacia el cliente.
- **`Unable to create unix command socket`**: es normal como usuario común, y no molesta.
- **«Suricata no pudo leer»** sin ninguno de esos motivos: leé el renglón que empieza con `E:` y compará tu regla con las de la lectura.
- **La regla se lee y no avisa nunca**: fijate que `http.uri` esté antes del `content` y que la ruta empiece con `/`.
- **«Ya hay una ronda»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` hace la práctica en una carpeta temporal, en menos de un minuto y sin Suricata: vuelve a armar las capturas y las compara, revisa los avisos guardados, prueba respuestas buenas y malas y resuelve 41 rondas. Para `check.sh regla` usa un Suricata de mentira que devuelve los avisos guardados. También comprueba que las salidas publicadas en la clase sean las que salen.

`datos/eve/` lo escribió Suricata 7.0.10 (`1:7.0.10-1+deb13u4`) el 23 de diciembre de 2026, en un contenedor `debian:trixie` (`sha256:db311a288aef4e4e0a3c2c1de9a948150774c7a16ac449fc117c899faff8902c`), como usuario común y con la configuración de Debian. Se sacaron solo los eventos `stats`, que cuentan el trabajo interno. `probar.sh` no vuelve a correrlo. Si cambiás una captura o una candidata, hay que generarlos de nuevo con `correr.sh`.

`datos/cifrado.json` guarda los bytes de una conexión TLS 1.3 entre dos programas de prueba, con un certificado que se descartó. `leer.py` lee solo capturas como estas: pcap clásico, Ethernet, IPv4 y TCP. No es una herramienta para otras redes.
