# Un sensor que avisa, y una red con tres fallas

La primera mitad arma una red de prueba dentro de tu máquina virtual y sigue un pedido desde el filtro hasta el aviso. La segunda usa los archivos de un taller de juguetes de hojalata inventado, con tres fallas para ubicar. Solo se captura la red de prueba, que nace y muere en tu equipo.

Para la parte que lee archivos necesitás Linux o macOS, Bash y Python 3.9 o posterior. En Windows sirve WSL o una máquina virtual con Linux. Para la red de prueba hace falta una máquina virtual con Debian 13 y `sudo`. Sin ella usás las capturas guardadas. No hacen falta cuentas.

## Los archivos

| Archivo | Qué es |
| --- | --- |
| `preparar.sh` | Crea `trabajo/`, con `respuestas.txt`, `arreglo/` y seis casos nuevos. |
| `red.sh` | Arma, prueba y borra la red de prueba. Pide `sudo`. |
| `leer.py` | `captura` muestra una conexión por renglón. `eve` muestra las alertas de Suricata. |
| `avisar.py` | El script de avisos: pasa las alertas a una lista y dice si falta una prueba. |
| `propia/` | El filtro, los accesos, las reglas y la configuración de tu red de prueba. En `guardado/` está lo que dejó una corrida. |
| `hojalata/` | La red inventada: su configuración y lo que quedó en cada paso de la ronda 7. |
| `check.sh` | Revisa tus respuestas y tu arreglo. |

`servidor.py` es el servidor de la red de prueba. `capturas.py`, `ronda.py` y `revisar.py` arman y revisan los casos: abrilos al terminar. `probar.sh` y `probar.py` son para quien mantiene la clase y resuelven la práctica.

## Usarlo

Desde esta carpeta:

```sh
bash preparar.sh
python3 leer.py captura hojalata/captura
nano trabajo/respuestas.txt
bash check.sh pasos
bash check.sh arreglo
bash check.sh ronda
```

En `nano`, Ctrl-O y Enter guardan, y Ctrl-X sale. `bash preparar.sh 5` arma siempre la ronda 5. Para empezar otra, cambiale el nombre a `trabajo/`. `bash check.sh`, sin nada más, revisa las tres partes.

`check.sh arreglo` **calcula**: entiende las reglas de `nft` y las opciones de `tcpdump` que aparecen en esta clase, y las aplica a conexiones inventadas. No carga ningún filtro ni captura nada. Si usás algo que no conoce, lo dice: no quiere decir que esté mal.

## La red de prueba

Solo dentro de tu máquina virtual:

```sh
sudo bash red.sh armar
sudo bash red.sh probar
sudo bash red.sh ronda 3 taller0
sudo bash red.sh ronda 2 apagado
sudo bash red.sh borrar
```

Todo queda en los *namespaces* que empiezan con `sr15-`. No cambia el filtro ni las interfaces de la máquina, y si la reiniciás, la red desaparece.

En Debian, instalar Suricata deja un servicio encendido que mira la red. Acá no se usa: `sudo systemctl disable --now suricata` lo apaga. Cuando termines podés sacarlo con `sudo apt remove suricata`.

## Si algo falla

- **«No such file or directory»** o **«No encuentro…»**: fijate con `pwd` si estás en la carpeta del laboratorio.
- **«Hace falta sudo»**: `red.sh` lo pide. Usalo solo en tu máquina virtual.
- **«No se pudo armar»**: `red.sh` ya borró lo que quedó a medias. Leé el mensaje de arriba. Si dice `nft: No such file or directory` o `failed to run command`, falta instalar `nftables` o `iproute2`.
- **«La red no está armada»**: apagaste la máquina o corriste `borrar`. Volvé a `sudo bash red.sh armar`.
- **`MAL` en `red.sh probar`**: borrá la red, armala de nuevo y probá otra vez. Si sigue, compará `propia/filtro.nft` con el original.
- **`tcpdump` dice `Permission denied`**: el archivo tiene que terminar en `.pcap` y estar en `trabajo/`, que se crea con `preparar.sh`.
- **`mkdir: … File exists`**: ya corriste ese paso. Elegí otra carpeta: Suricata agrega sus renglones debajo de los viejos.
- **`Unable to create unix command socket`**: es normal como usuario común, y no molesta.
- **«Ninguna alerta» con una captura que tiene los pedidos**: fijate que hayas puesto `-k none`.
- **«Ya está trabajo/r3.pcap»**: `red.sh` no pisa capturas. Usá otro número de ronda.
- **«Ya hay respuestas»**: `preparar.sh` no pisa tu trabajo. Cambiale el nombre a `trabajo/`.

## Mantenimiento

`bash probar.sh` prueba todo en una carpeta temporal, sin `sudo`, sin red y sin Suricata. Vuelve a armar las capturas de `hojalata/`, da al verificador arreglos buenos y malos, resuelve 901 rondas y comprueba que las salidas publicadas en la clase sean las que salen.

`propia/guardado/` y `hojalata/eve.jsonl` salieron de correr la práctica el 23 de diciembre de 2026 en un contenedor `debian:trixie` (`sha256:db311a288aef4e4e0a3c2c1de9a948150774c7a16ac449fc117c899faff8902c`), con Suricata `1:7.0.10-1+deb13u4`, tcpdump `4.99.5-2` y nftables `1.1.3-1`. Las `s1.jsonl`, `s3.jsonl` y `eve.jsonl` son los `eve.json` sin los eventos `stats`, que cuentan el trabajo interno. `hojalata/avisos.txt` lo escribió `avisar.py`; la hora de la revisión se cambió por una del día inventado. `probar.sh` no vuelve a correr Suricata ni `red.sh armar`: si cambiás una captura, una regla o `red.sh`, hay que repetirlos.

`leer.py` lee solo capturas como estas: pcap clásico, Ethernet, IPv4 y TCP. No es una herramienta para otras redes.
