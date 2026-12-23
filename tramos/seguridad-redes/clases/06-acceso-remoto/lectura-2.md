# El otro límite, y cómo se retira un equipo

## Una regla por persona

El router de la quesería reemplazó su primer filtro por este. Es de **nftables**, el filtro de Linux, y esta es la cadena `forward`, que ve lo que cruza el router. Las reglas se leen de arriba abajo, la primera que coincide decide y, si no coincide ninguna, decide la política, que es `drop`: descartar.

```text
ct state established,related accept                                             # 1
iifname "wg0" ip saddr 10.34.99.2 ip daddr 10.34.30.12 tcp dport 8080 accept    # 2
iifname "wg0" ip saddr 10.34.99.3 ip daddr 10.34.30.13 tcp dport 8443 accept    # 3
iifname "wg0" ip saddr 10.34.99.4 ip daddr 10.34.30.12 tcp dport 8080 accept    # 4
iifname "afuera" ip daddr 10.34.30.20 tcp dport 22 accept                       # 5
```

La interfaz `afuera` es la que da a internet. La regla 2 se lee: lo que entra por `wg0`, viene de Sabina (`saddr`, origen), va a `camaras` (`daddr`, destino) y pide el puerto TCP 8080 (`dport`), pasa. Tiene cuatro condiciones y cada una cierra algo:

| Si le sacás | Pasa también |
| --- | --- |
| `iifname "wg0"` | un paquete que llegó por internet y **dice** venir de `10.34.99.2` |
| `ip saddr` | cualquiera de los tres equipos del túnel |
| `ip daddr` | Sabina, al puerto 8080 de cualquier otro equipo |
| `tcp dport` | Sabina, a todos los puertos de `camaras` |

La primera es la menos evidente. La dirección `10.34.99.2` prueba quién es **solo si el paquete salió del túnel**, porque ahí la comprobó WireGuard. En otra interfaz es un número que escribió cualquiera. Por eso van juntas: esta dirección, por esta interfaz.

La quesería usa solo IPv4. Si el túnel llevara también IPv6, harían falta otras tres reglas con `ip6 saddr` e `ip6 daddr`: `ip` no ve IPv6.

## Dos caminos que se olvidan

- **Hacia el propio router.** Lo que va a `10.34.99.1`, la dirección del router en el túnel, no cruza nada: lo mira la cadena `input`, no `forward`. Si `input` acepta todo, cualquiera del túnel puede probar el SSH del router.
- **De un equipo remoto a otro.** Un paquete del distribuidor hacia la notebook de Sabina entra por `wg0` y vuelve a salir por `wg0`. Cruza el router, así que lo mira `forward`. Con `iifname "wg0" accept`, pasa.

## Para completar: el límite del otro lado

En la notebook del distribuidor también hay una configuración. Su único peer es el router:

```text
[Peer]
PublicKey = …
Endpoint = 203.0.113.34:51820
AllowedIPs = 10.34.30.13/32
```

Alguien propone: «Ahí dice que solo va a `pedidos`. Con eso alcanza, no hace falta el filtro».

De ese lado, `AllowedIPs` decide qué manda la notebook por el túnel: con esa línea, lo que va a `recetas` no entra en él. Eso es cierto **mientras nadie la cambie**. Completá la razón antes de seguir: ¿quién puede editar ese archivo, y qué haría el router si la línea dijera `0.0.0.0/0`, que quiere decir «cualquiera»?

## Cuando se pierde una computadora

Sabina pierde la notebook. La clave privada está adentro. Hay que hacer cuatro cosas, y cada una cierra algo distinto:

1. **Sacar su peer de la interfaz que está andando.** En el router:

   ```sh
   sudo wg set wg0 peer 'SABINA/clave/inventada/para/la/clase//////0=' remove
   ```

   `wg set wg0` cambia la interfaz `wg0` en el momento; `peer` dice cuál, por su clave pública, y `remove` lo saca. Desde ahí el router no reconoce lo que llega cifrado con esa clave y lo descarta sin contestar.
2. **Sacar su `[Peer]` del archivo,** `/etc/wireguard/wg0.conf`. La interfaz y el archivo son dos cosas. Si solo cambiás la interfaz, al reiniciar vuelve lo que dice el archivo. Si solo cambiás el archivo, la clave perdida **sigue entrando** hasta que se vuelva a leer. Fijate además si el archivo dice `SaveConfig = true`: en ese caso, al apagar la interfaz se escribe encima lo que estaba en uso.
3. **Sacar su regla del filtro.** Hoy ya no la usa nadie. Pero si dentro de un año esa dirección le toca a otra persona, hereda el permiso.
4. **Pensar qué más había en esa notebook:** contraseñas guardadas, claves de SSH, sesiones abiertas. El túnel era una puerta; las otras se cierran aparte.

El orden importa. Sacar **solo** la regla no alcanza: la regla 1 deja seguir las conexiones que ya estaban abiertas. Al sacar el peer dejan de pasar también esas, porque sus paquetes ya no se descifran.

A los otros dos no hay que tocarles nada. El único peer de cada uno es el router, y la clave del router no cambió: en la notebook perdida estaba la pública, no la privada. Igual se comprueba: después de la baja, `distribuidor` llega a `pedidos` y `refugio` a `camaras`, con conexiones nuevas.

Para ver qué claves acepta la interfaz ahora, y no lo que dice el archivo, está `sudo wg show wg0 allowed-ips`: muestra una línea por peer, con su clave pública y sus direcciones.

> **Fuente:** que la interfaz más la dirección identifican a quien manda, de «Cryptokey Routing», en la [página de WireGuard](https://www.wireguard.com/); que no contesta a quien no conoce, del §5.1 del [artículo](https://www.wireguard.com/papers/wireguard.pdf). `set … remove`, `show` y `allowed-ips`, de [wg(8)](https://manpages.debian.org/trixie/wireguard-tools/wg.8.en.html); `SaveConfig`, de [wg-quick(8)](https://manpages.debian.org/trixie/wireguard-tools/wg-quick.8.en.html). Las reglas, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Los manuales solo se enlazan. Que quien arma el túnel puede limitar a qué equipos se llega por él, del §2.2.1 de [SP 800-46 Rev. 2](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-46r2.pdf), del NIST, de dominio público. El caso es propio; la tabla de condiciones la calculó `tunel.py`. Las órdenes `wg` de esta lectura **no se corrieron** para escribir la clase.
