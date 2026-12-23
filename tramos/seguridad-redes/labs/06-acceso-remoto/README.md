# Un acceso remoto no es permiso para todo · práctica local

Para la clase 6 de Seguridad de redes y monitoreo. Son tres cosas separadas:

| Archivo | Qué es | Dónde se corre |
| --- | --- | --- |
| `tunel.py`, `organillos/`, `quesos/`, `marmol/`, `ssh/authorized_keys`, `preparar.sh` y `check.sh` | La práctica obligatoria: túneles, filtros y claves escritos en texto | En cualquier computadora con Python 3.9 o más nuevo, sin red y como usuario común |
| `ssh/salidas.txt` | Lo que mostró un servidor de SSH de verdad con esas dos líneas | Se lee. Sale de `ssh/ensayo.sh` |
| `laboratorio.sh` y `conectar.py` | El túnel del taller, con network namespaces | Optativo, solo en tu propia máquina virtual Linux, con `sudo` |

Las redes, las personas y las claves de WireGuard son inventadas. `organillos/` es el caso de la práctica; `quesos/`, el de las lecturas y el error plantado; `marmol/`, el de la parte 6. Las dos claves públicas de `ssh/authorized_keys` se generaron para la clase y sus privadas se borraron. **No las pongas en un servidor.**

## Con archivos de texto

```sh
bash preparar.sh                                  # arma trabajo/ con cuatro archivos, sin pisar otra carpeta
bash check.sh paquetes                            # revisa trabajo/paquetes.txt
bash check.sh filtro                              # compara trabajo/filtro.nft con organillos/permisos.txt
bash check.sh baja                                # revisa que bruno ya no esté en trabajo/wg0.conf ni en trabajo/filtro.nft
bash check.sh ssh                                 # revisa la línea de fuelles en trabajo/authorized_keys
python3 tunel.py sale organillos 10.61.40.5       # a qué peer va un paquete que sale por wg0
python3 tunel.py entra organillos irma 10.61.99.11    # si el túnel acepta ese origen con la clave de irma
python3 tunel.py probar organillos                # la lista de conexiones, con los archivos del caso
```

`python3 tunel.py`, sin nada más, muestra todas las órdenes. `check.sh`, sin nada más, revisa el estado final: los paquetes, la baja y SSH. Dice qué no se cumple, no cómo se arregla, y sale con 0 solo si está todo bien. Es para practicar, no para probar quién lo escribió.

**`tunel.py` calcula, no observa.** Sigue una conexión nueva por las tablas que hay en los archivos. No sabe si `nft` o `wg` aceptan el archivo, ni si el servicio pide después una contraseña.

**Qué filtros entiende.** Una parte chica del lenguaje de `nft`:

- `flush ruleset`; tablas `ip`, `ip6` e `inet`; cadenas de filtro `prerouting`, `input`, `forward` y `output`;
- `iif`, `iifname`, `oif` y `oifname`; `ip` e `ip6` con `saddr` y `daddr`; `tcp`, `udp` y `th` con `sport` y `dport`; `icmp type`, `icmpv6 type`, `ct state`, `meta l4proto` y `meta nfproto`; con `!=`, conjuntos `{ }` y rangos;
- `accept`, `drop`, `reject`, `counter`, `log` y `comment`; `limit rate` solo en una regla que registra y no decide.

Si algo no está en esa lista, nombra la línea y para. Quedan afuera formas válidas de `nft`, como `vmap`, los conjuntos con nombre, `define` y `jump`.

**Cómo comprueba el filtro.** Toma las direcciones y los puertos que nombran tus reglas, la tabla y el túnel, y prueba un ejemplo de cada clase de conexión que distinguen, desde cada peer y cada interfaz. Tiene que pasar cada fila de la tabla, con su respuesta y los avisos de ICMP que hablan de ella, y no tiene que pasar ninguna conexión nueva que la tabla no pida. **No mira el `ping`:** acepta que lo permitas o no.

**Cómo comprueba la línea de SSH.** La clave de `fuelles` tiene que poder pedir `piezas`, TCP 8080, y ningún otro destino, y tener `command`. Sin `restrict` la acepta, con una nota sobre los otros reenvíos que quedan. No mira `-R` ni la configuración del servidor.

## Las salidas de SSH

`ssh/ensayo.sh` corre un `sshd` como usuario común en `127.0.30.20`, con claves que genera en el momento y borra al terminar, y tres servicios que contestan con su nombre. Todo queda en una sola máquina, y solo anda en Linux. `ssh/salidas.txt` guarda una corrida: arriba dice de dónde salió. No hace falta correrlo para la práctica.

## Con network namespaces

**Todavía no se corrió en una máquina virtual.** Se escribió con las páginas de manual. Si algo falla, anotá la orden y el mensaje.

```sh
sudo bash laboratorio.sh armar                       # borra lo suyo, lo arma de nuevo y muestra las claves públicas
sudo bash laboratorio.sh cargar trabajo/filtro.nft   # revisa el archivo y lo carga en el router simulado
sudo bash laboratorio.sh probar                      # intenta las conexiones de la lista que salen de un peer
sudo bash laboratorio.sh probar sin-bruno            # lo mismo, sin que las de bruno tengan que pasar
sudo bash laboratorio.sh ver                         # muestra el túnel y el filtro
sudo bash laboratorio.sh borrar                      # lo borra, con las claves
```

Necesitás `iproute2`, `nftables`, `procps`, `wireguard-tools` y `python3`, con los nombres de paquete de Debian. Los equipos son los namespaces `sr06-r1`, `sr06-servicios`, `sr06-irma`, `sr06-bruno` y `sr06-camioneta`, y nada se conecta con la red de la máquina. Si ya usás alguno de esos nombres para otra cosa, no lo corras: `armar` y `borrar` los eliminan, con los programas que estén corriendo adentro.

## Mantenimiento

`bash probar.sh`, como usuario común y sin `sudo`, comprueba los números de la clase, respuestas válidas escritas de varias maneras, respuestas inválidas, y las órdenes que daría `laboratorio.sh`, con `ip` y `wg` de mentira. En Linux con `sshd`, corre además `ssh/ensayo.sh`: compara la salida con `ssh/salidas.txt` y 14 formas de escribir la línea con lo que calcula `tunel.py`. Si hay `nft`, le pide que revise la escritura de los filtros con `-c`, sin cargarlos. Lo que no pudo probar, lo dice.

El `Dockerfile` es para el CI: ahí corre todo eso con el OpenSSH de Debian 13.
