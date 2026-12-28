Un servicio se mudó y dejó de abrir. Recibís la configuración que recibió un equipo, las respuestas del DNS, las reglas del router y lo que presentó el servidor. Buscás todas las fallas, escribís las reglas y los arreglos, y predecís qué se va a ver.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La falla de DHCP y la pregunta 4a usan la clase 10, para profundizar: podés saltearlas. Hacé todo lo demás.
-->

- **Ayuda permitida: documentación.** Valen las clases 1 a 14, los manuales de los comandos y una calculadora. El asistente es optativo y entra recién cuando terminaste.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **A tu ritmo.** Podés cortar entre una parte y otra, y no hay límite de intentos.

## El caso

Caso ficticio. **Las salidas y las reglas están preparadas: las escribimos para el caso y no salen de una red que hayamos armado.** Un taller de cerámica anota cada cocción en `https://hornadas.arcilla.test/`. Hoy a la mañana mudaron el servicio de `viejo` a `horno`, un equipo nuevo. Desde la `tablet` de la tienda no abre.

| Red | IPv4 | IPv6 | Quién está |
| --- | --- | --- | --- |
| `tienda` | `10.98.4.0/24` | `2001:db8:c7:4::/64` | `tablet`, `.60` y `::60`; `reparto`, el servidor DHCP, `.5` |
| `servicios` | `10.98.9.0/24` | `2001:db8:c7:9::/64` | `nombres`, el DNS de los equipos, `.53`; `zona`, el servidor con autoridad de `arcilla.test`, `.54`; `horno`, `.44` y `::44`; `viejo`, `.40` y `::40`; `banco`, un equipo para probar, `.70` y `::70` |

`r1` une las dos redes y termina en 1 en cada una. No hay otro router ni salida a internet. La `tablet` recibe IPv4 por DHCP. Su IPv6 lo arma con los anuncios de `r1` y anda bien. Pregunta los nombres solo por IPv4. Con las dos direcciones de un nombre, prueba primero por IPv6; si no puede abrir la conexión TCP, prueba por IPv4.

### Lo previsto

| Desde | Hacia | Protocolo y puerto | Por |
| --- | --- | --- | --- |
| `tienda` | `nombres` | UDP 53 y TCP 53 | IPv4 |
| `tienda` | `horno` | TCP 443 | IPv4 **y** IPv6 |

**Nada más cruza**, en ningún sentido. Las respuestas, y los avisos de ICMP que hablan de una conexión permitida, tienen que poder volver. `viejo` ya no atiende a nadie y se apaga la semana que viene.

### Lo que se vio

**1. En la `tablet`, 09:40.** Lo mismo pasa al preguntarle a mano a `10.98.9.53`.

```text
$ curl https://hornadas.arcilla.test/
curl: (6) Could not resolve host: hornadas.arcilla.test
$ ip neigh
10.98.4.254 dev wlan0 FAILED
10.98.4.5 dev wlan0 lladdr 00:00:5e:00:53:c5 REACHABLE
```

**2. El último ACK de DHCP que recibió la `tablet`, a las 07:40.** Le entrega `10.98.4.60`. Las opciones, en hexadecimal, una por renglón:

```text
35 01 05
36 04 0a 62 04 05
33 04 00 00 a8 c0
01 04 ff ff ff 00
03 04 0a 62 04 fe
06 04 0a 62 09 35
ff
```

**3. Los nombres, desde `banco`, 09:50.** La zona se cambió a las 09:30. El TTL es de 7200 segundos, antes y después del cambio. Van solo las líneas de la respuesta:

```text
$ dig @10.98.9.53 hornadas.arcilla.test A         le pregunta a nombres
hornadas.arcilla.test.   5040   IN   A      10.98.9.40
$ dig @10.98.9.53 hornadas.arcilla.test AAAA
hornadas.arcilla.test.   5040   IN   AAAA   2001:db8:c7:9::40

$ dig @10.98.9.54 hornadas.arcilla.test A         le pregunta a zona
hornadas.arcilla.test.   7200   IN   A      10.98.9.44
$ dig @10.98.9.54 hornadas.arcilla.test AAAA
hornadas.arcilla.test.   7200   IN   AAAA   2001:db8:c7:9::44
```

**4. Las reglas de `r1`.** Hay además una cadena `input`, que está bien y no hay que tocar.

```text
table inet filtro {
    chain forward {
        type filter hook forward priority filter; policy drop;
        ct state established,related accept
        iifname "tienda" ip daddr 10.98.9.53 udp dport 53 accept
        iifname "tienda" ip daddr 10.98.9.40 tcp dport 443 accept
        iifname "tienda" ip6 daddr 2001:db8:c7:9::/64 accept
    }
}
```

**5. `viejo`, desde `banco`, 09:52.** `banco` usa el DNS `nombres`.

```text
$ curl -i https://hornadas.arcilla.test/
HTTP/1.1 503 Service Unavailable
Server: viejo
Content-Length: 27

Este equipo ya no atiende.
```

Por IPv6, `viejo` contesta lo mismo.

**6. `horno`, desde `banco`, 09:55.** `--resolve` le dice a `curl` qué dirección usar para un nombre, sin preguntarle al DNS.

```text
$ curl --resolve hornadas.arcilla.test:443:10.98.9.44 https://hornadas.arcilla.test/
curl: (60) SSL: no alternative certificate subject name matches target host name 'hornadas.arcilla.test'

$ curl -i --resolve horno.arcilla.test:443:10.98.9.44 https://horno.arcilla.test/
HTTP/1.1 200 OK
Server: horno
Content-Length: 412
(sigue la página)
```

Por IPv6, con `2001:db8:c7:9::44`, los dos dan lo mismo. En `horno`, `ss` muestra que hay programas escuchando en los puertos TCP 443 y 22, por IPv4 y por IPv6.

**7. El certificado que presenta `horno`.** Hoy es 14 de octubre de 2026. Todos los equipos del taller confían en la «Autoridad del taller» y tienen bien la hora.

```text
subject=CN = horno
issuer=CN = Autoridad del taller
notBefore=Oct 12 00:00:00 2026 GMT
notAfter=Jan 10 23:59:59 2027 GMT
    DNS:horno.arcilla.test
```

### Lo que proponen en el taller

> - «Es el DNS: la `tablet` dice que no encuentra el nombre. Reinicien `nombres` y listo».
> - «Que `r1` acepte todo lo que venga de `tienda` hasta que ande».
> - «Que la `tablet` no compruebe el certificado. Total, es una red nuestra».

## Qué tenés que hacer

Hay **más de una falla**, y algunas tapan a otras. Además, las reglas de hoy **permiten algo que no está previsto**.

1. **Las fallas.** De cada una: en qué equipo está, qué dato la muestra y hasta dónde llega el pedido de la `tablet` por su culpa. Decí también qué permiten de más las reglas, con un ejemplo de tráfico que hoy pasa y no debería.
2. **Las reglas.** Escribí la cadena `forward` entera como tiene que quedar.
3. **Los otros arreglos.** Qué cambia y en qué equipo, y qué hay que hacer para que el cambio llegue a la `tablet`. Después contestá las tres propuestas del taller: qué consigue cada una y qué no, o qué deja mal.
4. **Las predicciones y la prueba.**
   - **a.** Corrigen solo el DHCP a las 10:00 y nadie toca la `tablet`. ¿A qué hora recibe el dato corregido?
   - **b.** Nadie toca `nombres`. ¿Hasta qué hora puede entregar la dirección vieja?
   - **c.** A las 10:05 el DHCP está corregido, la `tablet` ya recibió el dato y no se cambió nada más. ¿Qué ve al abrir la página, y qué equipo se lo dice?
   - **d.** Lo mismo a las 11:30, todavía sin tocar nada más. ¿Qué ve, y por qué?
   - **e.** Con todo arreglado, escribí las pruebas que harías: una por cada permiso de la tabla, contando IPv4 e IPv6 por separado, y al menos una por IPv6 que tenga que fallar. De cada una, desde qué equipo y qué esperás. Para la que tiene que fallar, qué otra prueba muestra que falla por el filtro y no por otra cosa.

## Qué entregás

Un solo texto con las cuatro partes. Las reglas van con la sintaxis de `nft` de las clases. Un error de tipeo no importa si se entiende qué paquete acepta cada una. Para lo demás alcanza con decir qué cambia.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola, sin asistente: trae las fallas, unas reglas que cumplen, dieciséis paquetes para probar las tuyas y qué se ve en cada momento.

1. **Abrila cuando tengas tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Compará una parte por vez.** Va en el mismo orden que la consigna, y cada parte dice qué hace falta para que su objetivo quede en **«logrado»**.
3. **Buscá en tu trabajo el dato que lo muestra** y comprobalo:
   - **Una regla:** leé la cadena de arriba abajo con un paquete concreto. Si ninguna coincide, decide la política.
   - **Una hora:** sumá los segundos.
4. **Si uno queda en «todavía no»,** corregí esa parte y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno.<!-- con-niveles  En la versión esencial cuentan los cuatro, sin la falla de DHCP ni la pregunta 4a.--> Lo decidís vos.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo con tu trabajo terminado y antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá las cuatro partes en un solo mensaje.<!-- con-niveles  En la esencial van las cuatro, sin lo que salteaste.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**Puede equivocarse**, también cuando suena seguro: puede leer mal un número en hexadecimal, saltearse una regla o dar por logrado algo que no lo está. No le creas sin mirar:

- Pedile un paquete concreto y qué regla lo decide. Hacelo también cuando diga «logrado».
- Comprobá ese dato vos, como en el paso 3 de arriba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o seguí sin él.

### En tu máquina virtual, si querés

Es optativo. El laboratorio de la clase 14 arma una red con un router propio, donde podés cargar una cadena como esta y probar los paquetes. No hace falta para cumplir el desafío.

## Si te trabás

- **No sabés leer las opciones de DHCP.** El primer byte es el código y el segundo, el largo. Los tres están en hexadecimal: código, largo y valor. Volvé a la [lectura 2 de la clase 10](../../clases/10-dhcp/lectura-2.md).
- **El DNS te da dos respuestas distintas.** Una sale de una copia. Volvé a la [lectura 2 de la clase 11](../../clases/11-dns-del-nombre-a-la-direccion/lectura-2.md).
- **No sabés qué te dice un 503.** Fijate todo lo que tuvo que andar para que llegara. Volvé a la [lectura 3 de la clase 12](../../clases/12-http-sobre-una-conexion/lectura-3.md).
- **No sabés qué comprobación del certificado falló.** Hacé las tres, una por una. Volvé a la [lectura 2 de la clase 13](../../clases/13-tls-aceptar-o-rechazar/lectura-2.md).
- **No sabés si una regla abre de más.** Inventá un paquete que no esté en la tabla de lo previsto y pasalo por la cadena, por IPv4 y por IPv6. Volvé a la [lectura 2](../../clases/14-nat-y-filtrado-con-estado/lectura-2.md) y a la [lectura 3 de la clase 14](../../clases/14-nat-y-filtrado-con-estado/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que estás.

> **Fuente:** el caso, las salidas y las reglas son propios. Las opciones de DHCP, de los §§3.3, 3.5, 3.8, 9.2, 9.6 y 9.7 de [RFC 2132](https://www.rfc-editor.org/rfc/rfc2132.html); cuándo se renueva, del §4.4.5 de [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html). El 503, del §15.6.4 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). `--resolve` y los códigos de salida, de [curl(1)](https://curl.se/docs/manpage.html). Las cadenas y las familias, de [nft(8)](https://manpages.debian.org/trixie/nftables/nft.8.en.html). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
