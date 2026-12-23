# Solución: una captura, una red rota y seis casos

Compará después de escribir lo tuyo. Todas las salidas son de `diagnostico.py`, que calcula y no observa. Al lado de cada respuesta está la clase a la que conviene volver si no te salió.

## 1. Cuatro intentos en una captura

**1 y 2.** El §3.5.2 dice que, si la conexión no existe, se manda un RST a cualquier segmento, salvo que sea otro RST: «any incoming segment except another reset». Sin esa excepción, dos equipos podrían contestarse RST para siempre. Si el segmento traía un ACK, el RST toma de ahí su número de secuencia: «takes its sequence number from the ACK field». Si no traía, va con secuencia cero y un ACK igual al número recibido más lo que ocupaba el segmento. El SYN ocupa uno. *(Clase 8)*

**3 y 4.**

| Intento | Qué vio el programa | Los números |
| --- | --- | --- |
| 43110 → 6100 | conexión rechazada | sin ACK: `seq 0`, `ack` 1804220117 + 1 |
| 43112 → 6200 | conexión rechazada | sin ACK: `seq 0`, `ack` 2290417733 + 1 |
| 43096 → 6100 | conexión **cortada** (`Connection reset by peer`) | traía `ack 2718840021`: el RST sale con ese `seq` y sin ACK |
| 43114 → 6300 | silencio | no volvió nada; el SYN se repitió al segundo y a los tres |

El tercero no pide abrir nada: lleva 48 bytes y un ACK, así que para `pizarra` esa conexión estaba abierta. El otro lado no la conoce. Pudo haberse reiniciado, por ejemplo. Llamarlo «conexión rechazada» esconde lo importante: antes hubo una que sí se abrió. *(Clase 8)*

**5.** El TTL. El primer RST llega con 63: cruzó un router, así que hace pensar en `grua`. El segundo llega con 64, sin que nadie le haya restado. Lo pudo mandar el router, que contesta **con la dirección de `grua`**. Eso hace un filtro con `reject with tcp reset`. Arma los mismos números que pide el RFC, por eso los números no los distinguen. También los distingue la demora: el primero vuelve a los 600 microsegundos y el segundo, a los 200. Apunta a lo mismo, que contestó alguien más cerca. Es una pista más débil: en una red de verdad la demora cambia de un intento a otro. *(Clases 5 y 15)*

**6.** No alcanza. El TTL es una pista fuerte porque nos dijeron que todos salen con 64 y que hay un solo router. Un equipo puede usar otro valor inicial. La prueba es capturar en `grua`:

```text
09:14:02.100400 IP (ttl 63) 172.27.6.14.43110 > 172.27.19.8.6100: Flags [S], seq 1804220117, length 0
09:14:02.100600 IP (ttl 64) 172.27.19.8.6100 > 172.27.6.14.43110: Flags [R.], seq 0, ack 1804220118, length 0
09:14:21.400400 IP (ttl 63) 172.27.6.14.43096 > 172.27.19.8.6100: Flags [P.], seq 990314555:990314603, ack 2718840021, length 48
09:14:21.400600 IP (ttl 64) 172.27.19.8.6100 > 172.27.6.14.43096: Flags [R], seq 2718840021, length 0
```

El primero y el tercero llegaron, y contestó `grua`. El segundo y el cuarto no aparecen. También vale capturar en el router, del lado de `grua`. *(Clase 15)*

**7.** Una versión que se sostiene: «Al 6100, `grua` contestó con un RST. Lo más probable es que nadie escuche ahí, aunque un filtro del propio `grua` daría la misma captura. Los pedidos al 6200 y al 6300 no llegan a `grua`, así que de esos no se sabe nada». Para saberlo, en `grua`, `ss -ltn` y sus reglas. *(Clases 7 y 8)*

## 2. El aeroclub, desde afuera

**1.** Las dos primeras dan lo mismo, y la tercera abre:

```text
planes.aero.test, puerto 9443: conexión rechazada
planes.aero.test, puerto 9443: conexión rechazada
200 OK. Contestó 2001:db8:a1:40::20
```

El nombre se resolvió, hubo ruta y **algo** contestó. Que ande `archivo` muestra que `despacho` tiene red, que el DNS le contesta y que `r1` deja pasar algo entre esas dos redes por IPv6. No dice nada del registro ni de la regla de `planes`, y tampoco de IPv4: el pedido salió por IPv6 y no hizo falta probar otra cosa. *(Clases 6 y 15)*

**2.** Dos que sirven: **(a)** `planes` recibió el pedido y ahí nadie escucha en el 9443; **(b)** contestó otro equipo, porque el nombre lleva a otra dirección. También vale **(c)** un filtro que rechaza.

**3 y 4.**

| Prueba | Con (a) | Con (b) | ¿Separa? | Qué da |
| --- | --- | --- | --- | --- |
| repetir | rechazada | rechazada | no | lo mismo |
| `ping` a `.40.26` | sin respuesta | sin respuesta | no | `sin respuesta`: ninguna fila lo permite |
| DNS | `.40.26` | otra dirección | **sí** | `A 10.112.40.20` y `AAAA 2001:db8:a1:40::26` |
| capturar en `planes` | entra el SYN y sale un RST | no se ve nada | **sí** | `(no pasó nada por ahí)` |

Si esperabas que el `ping` contestara, tu cuenta también era razonable. Lo que no podías hacer es concluir algo de su silencio: la tabla no lo permite. *(Clase 5)*

Queda (b). El registro A da `10.112.40.20`, que en el plano es `archivo`. Si capturás en `archivo`, se ve entrar el SYN y salir el RST. Eso descarta que haya rechazado `r1`. Lo más probable es que en `archivo` nadie escuche en el 9443, y `mostrar $R archivo` lo confirma: solo tiene el 8200, y ninguna regla. *(Clases 8 y 11)*

## 3. Reparar de a una

Leé solo la vuelta en la que estás.

### Vuelta 1: el nombre

- **Veo** «conexión rechazada» desde los dos. **Causa:** el registro A apunta a la dirección del equipo viejo.
- **Cambio:** en `nombres`, `registro planes.aero.test A 10.112.40.26`.
- **Sale** `planes.aero.test, puerto 9443: sin respuesta`, desde los dos.

¿Empeoró? Antes contestaba un equipo que no era. Ahora el pedido va al que corresponde y se pierde. El plano dice `.26`, así que el cambio queda. Cambiá el registro, no agregues otro: con los dos, algunos pedidos van a ir a la dirección vieja. *(Clase 11)*

### Vuelta 2: la regla

- **Dos causas:** `r1` lo descarta, o `planes` lo recibe y no contesta. **Prueba:** capturar en las dos interfaces de `r1`.

```text
r1:oficina    IP (ttl 64) 10.112.4.30.41000 > 10.112.40.26.9443: Flags [S], seq 1000, length 0
r1:equipos    (no pasó nada por ahí)
```

- Entra y no sale. `mostrar $R r1` muestra una regla de IPv4 para el 9443 con destino `10.112.40.20`, la dirección vieja.
- **Cambio:** ese destino pasa a `10.112.40.26`. No agregues una regla y dejes la otra: la vieja permite llegar al 9443 de `archivo`, y ninguna fila lo pide.
- **Sale:** `tablero` ve `certificado rechazado: no conozco la autoridad que lo firmó`. `despacho` sigue con `sin respuesta`.

El mensaje de `despacho` no cambió, y la regla hacía falta. Si la hubieras sacado por eso, volvías a tener dos fallas. *(Clases 14 y 15)*

### Vuelta 3: el prefijo

- **Veo** que `hangar` llega y `oficina` no. Entonces `planes` está encendido y la regla sirve, porque es la misma para las dos.
- **Prueba:** capturar en `r1:equipos` el pedido de `despacho`.

```text
IP (ttl 63) 10.112.4.30.41000 > 10.112.40.26.9443: Flags [S], seq 1000, length 0
ARP, Request who-has 10.112.4.30 tell 10.112.40.26
```

- El pedido llega. `planes` pregunta en su cable por `10.112.4.30`, como si fuera su vecino, y nadie contesta. Su prefijo es `/18`, que va de `10.112.0.0` a `10.112.63.255`: ahí entra `oficina`. `hangar`, en `.72`, queda afuera, y por eso a ese le contesta por el router.
- **Cambio:** `/24` en `planes`. **Sale:** `despacho` también ve el error del certificado.

También anda agregar en `planes` una ruta para `10.112.4.0/23` por `10.112.40.1`: es más específica que el `/18` y gana. Deja el prefijo mal, así que la próxima red en ese rango va a tener el mismo problema. Otros prefijos, como `/19` o `/25`, pasan el comprobador porque los equipos de hoy quedan del lado que conviene. No son el de la red: el plano dice `/24`. *(Clases 2, 3 y 4)*

### Vuelta 4: quién firmó

- **Veo** `no conozco la autoridad que lo firmó`. La conexión ya se abre: no hace falta volver a mirar rutas ni reglas de IPv4.
- El certificado es del `Instalador`, el de prueba con el que vino el equipo.
- **Cambio:** uno emitido por la `Autoridad del aeroclub`. **No** agregar el instalador a los clientes: cada uno pasaría a aceptar cualquier certificado que ese instalador firme.
- **Sale** `200 OK. Contestó 10.112.40.26`, desde los dos. *(Clase 13)*

### Vuelta 5: lo que nadie avisaba

Con la página abierta, `check.sh` dice:

```text
No se cumple la fila 1, desde oficina.
No se cumple la fila 1, desde hangar.
```

- **Prueba:** el mismo pedido con `-6`. Da `sin respuesta`. El pedido común prueba IPv6, no abre, pasa a IPv4 y no cuenta nada.
- Con `capturar` hacia `2001:db8:a1:40::26` se ve entrar por `r1:oficina` y no salir por `r1:equipos`. Falta la regla.
- **Cambio:**

```text
regla iifname { "oficina", "hangar" } ip6 daddr 2001:db8:a1:40::26 tcp dport 9443 accept
```

- **Sale** `200 OK. Contestó 2001:db8:a1:40::26`, y el comprobador:

```text
aeroclub: se cumplen todas las filas y no pasa nada de más.
```

Esta falla estaba desde el principio, y ningún mensaje la nombró. Solo se la encuentra si se prueba cada versión de IP por separado. Si la habías encontrado antes, mejor: el orden de las vueltas no es el único posible. *(Clases 6 y 14)*

**Si el comprobador dice que pasa algo de más,** leé tus reglas y preguntá en cada una qué otro pedido coincide. Los casos más comunes: falta `iifname`, falta el destino, falta el puerto, quedó la regla vieja, o se usa `ip saddr` en lugar de la interfaz.

### La predicción del cierre

Con el registro A otra vez en `10.112.40.20`:

```text
200 OK. Contestó 2001:db8:a1:40::26
planes.aero.test, puerto 9443: sin respuesta
200 OK. Contestó 2001:db8:a1:40::26
```

Son el pedido común, `-4` y `-6`. Nadie que use la página lo nota, porque IPv6 anda. Y con `-4` ya no dice «rechazada», como al principio: la regla que dejaba llegar al 9443 de `archivo` no está más. **La misma falla da otro mensaje si cambió lo que la rodea.**

### El extra: dos fallas en un certificado

Con `-4`, primero las dos fallas y después con la autoridad corregida:

```text
certificado rechazado: no conozco la autoridad que lo firmó
certificado rechazado: no vale para el nombre que pedí
```

El programa corta en la primera falla que encuentra, y esa tapa a la otra. Este mira primero la autoridad; otro cliente puede mirarlas en otro orden. Por eso conviene leer el certificado entero antes de pedir uno nuevo. *(Clase 13)*

## 4. Seis casos sueltos

**A.** IPv4: 1340 − 20 − 32 = **1288** bytes. IPv6: 1340 − 40 − 32 = **1268**. 50.000 / 1288 = 38,8: **39** segmentos. 50.000 / 1268 = 39,4: **40**. El error más común es usar la cabecera de TCP de 20. *(Clases 1 y 5; IPv6, la 6)*

**B.** Dos equipos tienen la misma dirección IP. Cada mesa guardó la dirección física de uno distinto. El `ping` lo contesta cualquiera de los dos, porque se pregunta por la IP. Buscá en el switch en qué puerto está cada dirección física, para saber qué equipo es el intruso, y mirá cómo obtuvo su dirección: puede estar puesta a mano dentro del rango que reparte el DHCP. Borrar la entrada de `mesa-2` puede hacer que ande por un rato, y el problema sigue. *(Clases 3 y 10)*

**C.** 64 × 1460 = 93.440 bytes por ida y vuelta. Entre 0,070 segundos son 1.334.857 bytes por segundo, unos **10,7 Mbit/s**. El enlace de 20 ya sobraba. Para llenar 100 Mbit/s hacen falta 12.500.000 × 0,070 = 875.000 bytes en viaje: **600** segmentos, redondeando para arriba. Lo que ayuda es una ventana más grande o una ida y vuelta más corta. *(Clase 9)*

**D.** `pc-a` renovó a las 13:00, con el dato viejo, y vuelve a renovar a las 17:00: sin nombres de **15:00 a 17:00**. `pc-b` renueva a las 17:30: de **15:00 a 17:30**. `pc-c` recibe el dato nuevo al encenderse: nunca. El peor caso es un equipo que recibió o renovó justo antes de las 15:00, y renueva justo antes de las 19:00. Había que dejar encendido el viejo hasta las **19:00**. El error más común es contar las 4 horas de `pc-a` desde las 09:00 una sola vez. *(Clases 10 y 11)*

**E.** Falta la regla fija de NAT que lleva `203.0.113.30`, puerto 8443, a `10.150.9.20`. Sin ella, esa dirección es del router: el SYN es para él, nadie escucha en ese puerto y contesta con un RST. La dirección IPv6 del servidor ya es la suya, así que no hay nada que traducir. Ampliar `forward` no sirve: el paquete no llega a cruzar. *(Clase 14)*

**F.** Se sostienen la **1** y la **4**, con «alrededor»: el cifrado agrega algo de tamaño. La **2** no: se ve cuánto, no qué. La **3** no: el código viaja cifrado; se mira en el registro del servidor o en el cliente. La **5** no: en TLS 1.3 el certificado también viaja cifrado; se prueba con un cliente que lo compruebe. *(Clase 13)*

## 5. Qué te falta repasar

No hay una lista correcta. Fijate que el último casillero se pueda comprobar: «entiendo TCP» no; «escribo los números de un RST para un SYN y para un segmento con datos, sin mirar» sí.

**Fuentes:** el §3.5.2 de [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), que solo se enlaza. Que el filtro de Linux arma el RST con los mismos números y con un TTL nuevo se lee en [`nf_reject_ipv4.c`](https://github.com/torvalds/linux/blob/v6.12/net/ipv4/netfilter/nf_reject_ipv4.c), de Linux 6.12, bajo GPL-2.0, que también se enlaza. `reject with tcp reset`, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Los casos y las cuentas son propios.
