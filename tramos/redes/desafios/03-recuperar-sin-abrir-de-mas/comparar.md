Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

<!-- con-niveles
**Si hiciste la versión esencial,** no cuentan la falla A, su arreglo ni la predicción a. Cada objetivo queda en «logrado» con lo demás.
-->

## 1. Las fallas

Son cuatro, en el orden en que las encuentra el pedido, y hay un permiso de más.

| | Dónde | El dato | Hasta dónde llega el pedido |
| --- | --- | --- | --- |
| **A** | `reparto`, el DHCP | La opción 3, el router, dice `0a 62 04 fe`: `10.98.4.254`. El router es `10.98.4.1`. `ip neigh` muestra que nadie contesta por `.254` | Ni la pregunta por el nombre sale de `tienda` |
| **B** | `nombres`, su copia | Entrega `.40` y `::40`. `zona`, que tiene la autoridad, dice `.44` y `::44` | Va a `viejo`, que contesta 503 |
| **C** | `r1`, la regla de TCP 443 por IPv4 | Permite `10.98.9.40`, no `10.98.9.44` | Por IPv4, entra a `r1` y ahí termina |
| **D** | `horno`, su certificado | Vale para `horno.arcilla.test`. Se pide `hornadas.arcilla.test` | Abre la conexión TCP y la rechaza la propia `tablet`. No llega a mandar el pedido HTTP |

**La opción 6 está bien.** `0a 62 09 35` es `10.98.9.53`: `35` en hexadecimal es 53 (3 × 16 + 5). También está bien la autoridad y la fecha del certificado.

**El permiso de más** es la última regla. Deja pasar todo lo que `tienda` mande por IPv6 a `servicios`: cualquier equipo, protocolo y puerto. Por ejemplo, TCP 22 de `horno` en `2001:db8:c7:9::44`. También hay algo que falta y no se nota: la tabla prevé TCP 53 hacia `nombres`, y la regla de hoy dice solo UDP.

**Qué dice cada prueba de `banco`.** `banco` está en `servicios`, así que nada de lo que hace pasa por `r1`. Que le ande no dice nada de las reglas. El 503 lo escribió `viejo`: para que llegara tuvieron que andar el nombre, la conexión y el certificado. Volver a apuntar todo a `viejo` llevaría siempre a esa respuesta.

**El objetivo 1 queda en «logrado»** con las cuatro fallas, su dato y hasta dónde llega el pedido, y un ejemplo del permiso de más. Si no viste lo de TCP 53, se te va a notar en la parte 2.

## 2. Las reglas

Una cadena que cumple:

```text
chain forward {
    type filter hook forward priority filter; policy drop;
    ct state established,related accept
    iifname "tienda" ip daddr 10.98.9.53 udp dport 53 accept
    iifname "tienda" ip daddr 10.98.9.53 tcp dport 53 accept
    iifname "tienda" ip daddr 10.98.9.44 tcp dport 443 accept
    iifname "tienda" ip6 daddr 2001:db8:c7:9::44 tcp dport 443 accept
}
```

Vale escribirla de otra manera: con `meta l4proto { tcp, udp } th dport 53`, con el origen en lugar de la interfaz o con `ct state invalid drop` después de la primera regla.

**Pasá estos paquetes por la tuya.** Todos empiezan una conexión, salvo los dos últimos.

| | Desde | Hacia | Qué | Tiene que |
| --- | --- | --- | --- | --- |
| 1 | `10.98.4.60` | `10.98.9.53` | UDP 53 | pasar |
| 2 | `10.98.4.60` | `10.98.9.53` | TCP 53 | pasar |
| 3 | `10.98.4.60` | `10.98.9.44` | TCP 443 | pasar |
| 4 | `2001:db8:c7:4::60` | `2001:db8:c7:9::44` | TCP 443 | pasar |
| 5 | `10.98.4.60` | `10.98.9.44` | TCP 22 | frenarse |
| 6 | `2001:db8:c7:4::60` | `2001:db8:c7:9::44` | TCP 22 | frenarse |
| 7 | `10.98.4.60` | `10.98.9.40` | TCP 443 | frenarse |
| 8 | `2001:db8:c7:4::60` | `2001:db8:c7:9::40` | TCP 443 | frenarse |
| 9 | `2001:db8:c7:4::60` | `2001:db8:c7:9::70` | TCP 443 | frenarse |
| 10 | `10.98.4.60` | `10.98.9.54` | UDP 53 | frenarse |
| 11 | `10.98.4.60` | `10.98.9.53` | TCP 443 | frenarse |
| 12 | `2001:db8:c7:4::60` | `2001:db8:c7:9::44` | UDP 443 | frenarse |
| 13 | `10.98.9.44` | `10.98.4.60` | TCP 443 | frenarse |
| 14 | `2001:db8:c7:9::40` | `2001:db8:c7:4::60` | TCP 22 | frenarse |
| 15 | `10.98.9.44` | `10.98.4.60` | la respuesta al 3 | pasar |
| 16 | un equipo de la red | `2001:db8:c7:4::60` | *Packet Too Big* sobre la conexión del 4 | pasar |

El 16 pasa por `related`. Hoy, en esta red, casi no va a aparecer. Está en lo previsto y no abre ningún puerto.

**El objetivo 2 queda en «logrado»** si los dieciséis dan lo que dice la tabla.

## 3. Los otros arreglos

| Falla | Qué cambia | Cómo llega a la `tablet` |
| --- | --- | --- |
| A | En `reparto`, la opción 3 pasa a `10.98.4.1` | Desconectar y volver a conectar la `tablet`, para que pida de nuevo. Si no, a las 13:40 |
| B | Nada en `zona`: ya está bien. En `nombres`, vaciar la copia o reiniciarlo, si no la guarda en disco. También vale esperar hasta las 11:14 | La próxima vez que pregunte, si ella no guardó la vieja |
| D | La autoridad del taller emite un certificado que incluya `hornadas.arcilla.test`, y `horno` lo carga | Hay que comprobarlo desde un cliente: tener el archivo nuevo en el disco no alcanza |

**Las propuestas:**

- **Reiniciar `nombres`.** Puede vaciar la copia vieja, y eso ayuda con la falla B. La `tablet` sigue sin llegar a `nombres`: el mensaje es del nombre, la causa es el router que recibió.
- **Aceptar todo lo de `tienda`.** Haría pasar IPv4 a `horno`. No arregla el DHCP, la copia ni el certificado, y abre todos los puertos de todos los equipos de `servicios`. «Hasta que ande» no tiene fecha.
- **No comprobar el certificado.** Hoy no cambia nada, porque la `tablet` ni siquiera llega. Más adelante taparía la falla D: la conexión iría cifrada sin saber con quién. Que la red sea propia no dice quién contesta.

**El objetivo 3 queda en «logrado»** con los tres arreglos, cómo llega cada uno y las tres propuestas.

## 4. Las predicciones y la prueba

- **a. A las 13:40.** La opción 51 dice `00 00 a8 c0`: 43200 segundos, 12 horas. Sin tocarla, la `tablet` pide renovar a la mitad del plazo: 07:40 + 6 horas. `reparto` está en su misma red, así que llega aunque el router esté mal.
- **b. Hasta las 11:14.** A las 09:50 le quedaban 5040 segundos: 84 minutos. Coincide con el TTL entero: la guardó a las 09:14, antes del cambio de las 09:30, y 09:14 + 2 horas = 11:14.
- **c. Ve el 503, y se lo dice `viejo`.** Ya llega a `nombres`, que le da la dirección vieja. Prueba por IPv6 `::40`, y la regla que abre de más lo deja pasar.
- **d. Ve un rechazo del certificado, y lo decide la propia `tablet`.** La copia venció a las 11:14 y `nombres` entrega `::44`. Por IPv6 la conexión pasa por la regla de más. `horno` presenta un certificado para otro nombre. No prueba por IPv4, porque la conexión TCP se abrió: por eso no se entera de que ahí la regla falta.

  Es el momento que más engaña. Quien arregle solo el certificado va a ver que la página abre, y se queda con la regla de IPv4 mal y con todo IPv6 abierto.
- **e. Las pruebas,** todas desde `tienda` salvo el control:

| Prueba | Se espera |
| --- | --- |
| Preguntarle un nombre a `10.98.9.53` por UDP | contesta |
| Lo mismo por TCP (`dig +tcp`) | contesta |
| Abrir `https://hornadas.arcilla.test/` por IPv4 (`curl -4`) | 200 de `horno` |
| Lo mismo por IPv6 (`curl -6`) | 200 de `horno` |
| TCP 22 de `2001:db8:c7:9::44` | silencio |
| **Control:** el mismo TCP 22 desde `banco` | se abre |

El control muestra que hay un programa escuchando y que `horno` contesta por IPv6. Entonces el silencio desde `tienda` es de `r1`. Vale también ver en las dos interfaces de `r1` que el SYN entra y no sale. Hay que separar IPv4 de IPv6: si una de las dos anda, el navegador no muestra que la otra falla.

**El objetivo 4 queda en «logrado»** con las dos horas exactas, c y d con quién contesta y por qué, y las pruebas: una por cada permiso, desde `tienda`, con IPv4 e IPv6 por separado, y una por IPv6 que falle, con su control.

## 5. Cómo seguir

- **<!-- con-niveles Los objetivos de tu versión--><!-- sin-niveles -->Los cuatro objetivos<!-- /sin-niveles --> en «logrado»:** el desafío está cumplido.<!-- con-niveles  Son los cuatro en las dos versiones; en la esencial, sin lo de DHCP.--> Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí esa parte y volvé a compararla. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** pedile el paquete concreto y pasalo vos por la cadena.

> **Fuente:** el caso, las reglas, los paquetes y las cuentas son propios; un programa suelto pasó los paquetes por la cadena de hoy y por la de esta página. No se cargó en ningún router. T1, del §4.4.5 de [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html); que el cliente compara el nombre que pidió con los del certificado, del §6 de [RFC 9525](https://www.rfc-editor.org/rfc/rfc9525.html); los avisos que IPv6 necesita, del §4.3.1 de [RFC 4890](https://www.rfc-editor.org/rfc/rfc4890.html). En inglés y solo como enlace.
