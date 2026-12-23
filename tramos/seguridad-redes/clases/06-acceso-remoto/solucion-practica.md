# Solución: el taller de organillos

Comparala con lo tuyo después de escribirlo. Lo que dice «calculado» salió de `tunel.py`. Las órdenes de `wg` y la parte optativa **no se corrieron**, y ningún filtro se cargó en un equipo.

## 1. Qué dice WireGuard

| Idea | ¿Está? | Palabras que la sostienen |
| --- | --- | --- |
| a | sí | *behaves as a sort of routing table* |
| b | sí | *behaves as a sort of access control list* |
| c | **no** | habla de direcciones IP dentro del túnel, no de servicios ni de destinos permitidos |
| d | sí | *is it from this IP? on this interface?* |
| e | **no** | no dice que una clave venza; hay que sacarla |

**Punto 2.** No lo dice. Dice que no hacen falta «complicated firewall extensions» y que quien administra puede hacer una pregunta sencilla. Esa pregunta la hace el firewall.

**Punto 3.** Se descarta. `10.192.122.4` está en la lista de `TrMv…`, y el paquete llegó con la clave de `gN65…`, que tiene solo `10.10.10.230/32`.

## 2. A quién va cada paquete

`10.61.40.0/28` va de `10.61.40.0` a `10.61.40.15`.

| Paquete | Respuesta | Por qué |
| --- | --- | --- |
| a | `bruno` | es su dirección |
| b | `camioneta` | está en su red `/28` |
| c | `nadie` | `10.61.99.14` está en la red del túnel, pero ningún peer la tiene |
| d | `irma` | es su dirección por IPv6 |
| e | `nadie` | `10.61.40.20` queda afuera: la `/28` termina en 15 |
| f | `acepta` | es la suya |
| g | `descarta` | es la de `bruno` |
| h | `acepta` | está en la `/28` de la camioneta, aunque ningún equipo conocido la use |
| i | `descarta` | no está en la lista de nadie |
| j | `descarta` | es la de `bruno`, por IPv6 |

**Punto 4.** `192.168.1.30` parece la dirección de esa notebook en la red de la casa de `bruno`. Un programa pudo usarla como origen, o puede faltar configurar algo en su lado. Un descarte no prueba mala intención.

**Punto 5.** Que el túnel acepte un paquete dice que el origen es de esa clave. Falta mirar el filtro: ¿alguna regla permite a la impresora ir a `cuentas`? Ninguna fila de la tabla lo pide.

## 3. El filtro

**Antes, 14 de 20:** pasan las 8 necesarias y también 6 de las que no, todas por la regla 4, la provisional. A `irma` la dejó pasar la 4 y no la suya, que está debajo. Si agregás las que faltan sin sacar la 4, no cambia nada: la 4 decide antes.

Hay que **sacar la 4** y agregar cinco reglas. `forward` queda así:

```text
ct state established,related counter accept
iifname "afuera" ip daddr 10.61.30.20 tcp dport 22 counter accept comment "T5 proveedores"
iifname "servicios" ip saddr 10.61.30.13 ip daddr 10.61.40.5 tcp dport 9100 counter accept comment "T4 etiquetas"
iifname "wg0" ip saddr 10.61.99.11 ip daddr 10.61.30.11 tcp dport 8443 counter accept comment "T1 irma"
iifname "wg0" ip6 saddr 2001:db8:61:99::11 ip6 daddr 2001:db8:61:30::11 tcp dport 8443 counter accept comment "T1 irma"
iifname "wg0" ip saddr 10.61.99.12 ip daddr 10.61.30.12 tcp dport 8443 counter accept comment "T2 bruno"
iifname "wg0" ip6 saddr 2001:db8:61:99::12 ip6 daddr 2001:db8:61:30::12 tcp dport 8443 counter accept comment "T2 bruno"
iifname "wg0" ip saddr 10.61.99.13 ip daddr 10.61.30.13 tcp dport 8080 counter accept comment "T3 camioneta"
iifname "wg0" ip6 saddr 2001:db8:61:99::13 ip6 daddr 2001:db8:61:30::13 tcp dport 8080 counter accept comment "T3 camioneta"
```

**Después, 20 de 20.** También valen otro orden entre los permisos, `oifname "servicios"` además de la dirección, sin `counter` ni `comment`, o política `accept` con un `drop` al final. No vale `ip saddr 10.61.99.0/24`, que iguala a los tres, ni dejar a la camioneta sin `ip saddr`: por ahí entra también la impresora.

**La 17 y la 18.** La 17 llega con la clave de `irma` y la dirección de `bruno`: la frena **el túnel**. La 18 llega por `afuera` con la dirección de `irma`: ahí no hay túnel que la compruebe, y la frena **el filtro**, porque la regla pide `iifname "wg0"`. Sin esa condición, `conecta` da `pasa`.

## 4. La baja

**Primero** cortaría la clave en la interfaz en uso: frena las conexiones nuevas y también las que ya estén abiertas. Empezar por cargar el filtro sin sus reglas también vale: frena las nuevas, y las abiertas siguen hasta que saques la clave. Después, lo que falte, con el archivo. Tienen que seguir `irma` a `dibujos`, `camioneta` a `piezas`, `piezas` a la impresora y los proveedores a `puente`.

En `wg0.conf` se borra el bloque entero de `bruno`: `[Peer]`, `PublicKey` y `AllowedIPs`. En el filtro, sus dos reglas. Con `sin-bruno`, 20 de 20.

```sh
sudo wg set wg0 peer 'BRUNO/clave/inventada/para/la/clase///////0=' remove   # en wg0, el peer con esa clave, sacarlo
sudo wg show wg0 allowed-ips                                                 # su clave ya no tiene que aparecer
```

También vale aplicar el archivo ya corregido sin cortar a los demás, desde una terminal de root: `wg syncconf wg0 <(wg-quick strip wg0)`. `wg-quick strip` muestra el archivo sin lo que `wg` no entiende, y `syncconf` cambia solo las diferencias. Bajar y volver a levantar la interfaz también lo saca, pero corta un momento a todos.

**Las bajas a medias.** Las dos frenan una conexión nueva, calculado:

| Qué se cambió | Conexión nueva de `bruno` a `cuentas` | Una ya abierta | Quien reciba esa dirección |
| --- | --- | --- | --- |
| solo el filtro | `no pasa (el filtro: forward, política drop)` | sigue, por la regla 1 | no hereda nada |
| solo el túnel | `no pasa (el túnel: la clave de bruno no está en la configuración)` | deja de pasar | hereda el permiso de `bruno` |

La columna de la conexión abierta sale de leer la regla 1 y de lo que hace `remove`: `tunel.py` calcula solo conexiones nuevas.

**Punto 5.** En los otros dos no se cambia nada: su único peer es el router, y su clave privada no estaba en la notebook. Sí hay que comprobar que anden. En la que se perdió podía haber contraseñas guardadas, la sesión de `cuentas` abierta, claves de SSH y facturas descargadas. Nada de eso se cierra con `wg`.

## 5. SSH

**Punto 1.** A primera vista, la de `fuelles` parece la más corta y cerrada: `command` la deja correr solo `/usr/bin/false`, un programa que no hace nada. Pero `command` no habla de redirecciones.

**Punto 2.** La de `fuelles`. Con ella, el pedido hacia `127.0.30.12`, que es `cuentas`, contesta `hola, soy cuentas`. Con la de `rodillos`, el mismo pedido da `administratively prohibited`, y `puente` anotó que lo rechazó.

**Punto 3.** El router ve solo la que va de `127.0.50.7` a `puente`, puerto 2222, que en el taller es el 22. La otra la abrió el servidor de SSH, que corre en **`puente`**, hacia `cuentas`. En el ensayo dice `127.0.0.1` porque todo es una sola máquina; en el taller diría `10.61.30.20`. Los dos están en `servicios`: ese tráfico no cruza el router y su filtro no lo ve. Cifrar bien la primera es justo lo que impide mirar adentro.

**Punto 4.** Una línea que sirve, sin la clave:

```text
restrict,port-forwarding,permitopen="10.61.30.13:8080",command="/usr/bin/false" ecdsa-sha2-nistp384 …
```

También vale agregar solo `permitopen` a la que estaba: limita los destinos de `-L`. Sin `restrict` quedan permitidos otros reenvíos, y `check.sh` lo avisa. No vale `restrict,permitopen=…` sin `port-forwarding`: `restrict` cierra la redirección y `permitopen` no la vuelve a abrir. Si `port-forwarding` va antes que `restrict`, tampoco: vale lo último.

**Punto 5.** `permitopen` mira a dónde se conecta `puente` cuando se lo piden con `-L`. No mira `-R`, que hace que `puente` **escuche** en un puerto y mande lo que llegue hacia el proveedor. En el ensayo, `rodillos` lo consiguió. Lo cierra `AllowTcpForwarding local` en `sshd_config`, y se ve en el último renglón. Y si alguna línea no tuviera `command`, quien tiene la clave podría correr en `puente` su propio programa que redirija: por eso el manual dice que cerrar las redirecciones no alcanza si queda una terminal.

Otra defensa es limitar qué puede abrir `puente` hacia sus vecinos, con un filtro en ese mismo equipo, y que cada servicio pida su propio ingreso.

## 6. El informe del taller de mármol

**Punto por punto.**

1. **Lo primero es cierto y lo segundo no se sigue.** El bloque no está en el archivo, pero `wg show` muestra lo que la interfaz usa hoy, y la clave de la grúa sigue ahí. La tableta entra y, por la regla 4, llega a `panel`, que detiene máquinas.
2. **Correcto, para lo que probó.** Dos conexiones nuevas, una que tiene que pasar y una que no, desde el lugar indicado. Coincide con la regla 3 y con la política.
3. **Falso, y va a ser peor después del reinicio.** `10.72.99.13` está dentro de la `/24` de `gerardo`. Hoy no la puede usar, porque la `/32` de la grúa es más específica. Cuando la grúa salga de la tabla, esa dirección le toca a él, y la regla 4 lo deja llegar a `panel`.
4. **Falso.** La regla 5 abre `entrada`, puerto 22, y por ahí adentro viajan redirecciones. La línea tiene `port-forwarding` sin `permitopen`: llega a todo lo que `entrada` alcance, también a `facturas`. Tampoco tiene `command`: puede correr programas en `entrada`.

**Quién llega a `panel`,** calculado con los dos archivos, más la línea de SSH:

| | Hoy | Después del reinicio |
| --- | --- | --- |
| la tableta perdida | **sí**, regla 4 | no: su clave ya no está |
| `gerardo`, con la dirección de la grúa | no: se descarta en el túnel | **sí**, regla 4 |
| la empresa de las sierras | sí, por SSH | sí, por SSH |

La lista da 6 de 7 las dos veces. El número es el mismo y la falla es otra.

**Los cambios, en orden.** Primero lo que está pasando ahora:

| Cambio | Prueba | Qué espero |
| --- | --- | --- |
| 1. Sacar la regla 4 y cargar el filtro | con la tableta no puedo; miro `sudo nft list ruleset` | la regla no está. Desde acá, una conexión nueva a `panel` por el túnel la descarta la política |
| 2. `sudo wg set wg0 peer 'GRUA/clave/inventada/para/la/clase////////0=' remove` | `sudo wg show wg0 allowed-ips` | quedan dos claves. Se corta también lo que tuviera abierto |
| 3. `gerardo` con `AllowedIPs = 10.72.99.11/32`, en la interfaz y en el archivo | desde su notebook, a `cortes`; y con un reinicio de prueba, otra vez `wg show` | pasa, y las dos listas dicen lo mismo |
| 4. La línea de las sierras: `restrict,port-forwarding,permitopen="10.72.30.13:8080",command="/usr/bin/false"` | con esa clave, una redirección a `panel` y otra a `facturas` | la primera anda, y a la segunda la rechaza `entrada` |
| 5. `nora` a `facturas`, y a `cortes` | desde su notebook, con conexiones nuevas | pasa la primera y no la segunda |

Hacer primero el 2 también vale: corta antes a la tableta, y abre por unos minutos el camino de `gerardo`. Lo que conviene es no dejar la 4 y el `/24` juntos.

Para que un cambio en la interfaz dure, va también en el archivo. Para `gerardo`, en la interfaz: `sudo wg set wg0 peer 'GERARDO/clave/inventada/para/la/clase/////0=' allowed-ips 10.72.99.11/32`.

**Me haría cambiar de idea** que `wg show` fuera de otro router o de antes del cambio, o que `sshd_config` prohibiera las redirecciones para esa cuenta. **No se puede saber** si alguien usó la tableta desde ayer, si `gerardo` sabe que tiene la red entera ni a qué entró la empresa por SSH. Para lo primero, `sudo wg show wg0 latest-handshakes` diría cuándo fue la última vez que esa clave completó un saludo con el router. Hay que mirarlo antes del paso 2: al sacar el peer, ese dato se va con él.
