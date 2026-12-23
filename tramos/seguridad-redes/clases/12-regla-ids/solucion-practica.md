# Una resolución de referencia

Los avisos son de Suricata 7.0.10, el de Debian 13. Si el tuyo dice otra cosa, vale lo que viste: anotalo, con la versión, y buscá la causa.

## 1. Preparar y leer el formato

- **El puerto no decide el protocolo.** La página dice «the port does not dictate which protocol is used in the communication». Por eso una regla `http` con puerto `any` encuentra HTTP en el 8080.
- **No existe `<-`.** «There is no 'reverse' style direction, i.e. there is no <-.» Para lo que va del servidor al cliente se escribe el servidor a la izquierda, y se combina con `to_client` en `flow`.
- **El orden cuenta.** «Rule options have a specific ordering and changing their order would change the meaning of the rule.»
- **Toda una red menos un equipo:** `[10.0.0.0/24, !10.0.0.5]`. Los corchetes agrupan y el `!` exceptúa.
- **La regla de ejemplo.** Acción, `alert`. De `$HOME_NET`, cualquier puerto, a `$EXTERNAL_NET`, cualquier puerto, en ese sentido. Conexión establecida, hacia el servidor. Busca `GET` en el método y `rule` en lo que se pide. La pregunta: ¿algún equipo propio pide, por HTTP y hacia afuera, algo que contenga «rule»? `$HOME_NET` y `$EXTERNAL_NET` son nombres que se definen en la configuración.

**Lo que esto no demuestra:** que la regla de ejemplo sirva en tu red. Es para aprender el formato.

## 2. La tabla de pruebas

| | Origen | Destino | Pedido | Dónde está el texto | ¿La pregunta se contesta que sí? |
| --- | --- | --- | --- | --- | --- |
| 1 | Trabajo | `pedidos:80` | `/ayuda` | En la respuesta | No: nadie la pidió |
| 2 | Trabajo | `pedidos:80` | `/interno/respaldo` | Al comienzo de lo pedido | **Sí** |
| 3 | Trabajo | `pedidos:8443` | No se lee | No se ve | No: no es HTTP sin cifrar. Si pidieron la ruta por HTTPS, no se sabe |
| 4 | Trabajo | `archivo:80` | `/interno/respaldo` | Al comienzo de lo pedido | No: ese servidor es el correcto |
| 5 | Trabajo | `pedidos:8080` | `/interno/respaldo?dia=lunes` | Al comienzo de lo pedido | **Sí**, aunque contestó 404 |
| 6 | Trabajo | `pedidos:80` | `/buscar?texto=/interno/respaldo` | Después del `?` | No: buscó ese texto |

La distinta es la **3**. La pregunta es por HTTP sin cifrar, así que la regla tiene que callar. Al lado va algo como: «si alguien pidió la ruta por HTTPS, esta regla no lo dice; mirar el registro de `pedidos`».

**Lo que esto no demuestra:** que estos seis casos sean todos los que hay en la red.

## 3. Tu regla

```text
alert http 10.12.1.0/24 any -> 10.12.2.20 any (msg:"Pedido a la ruta vieja de respaldo"; flow:established,to_server; http.uri; content:"/interno/respaldo"; startswith; sid:1000100; rev:1;)
```

Avisa en la 2 y en la 5. Qué hace callar a cada una de las otras:

| Captura | Parte |
| --- | --- |
| 1 | `http.uri`: el texto está en la respuesta. También `to_server` y el sentido |
| 3 | `http`: Suricata reconoce TLS, no HTTP |
| 4 | `10.12.2.20`: es otro servidor |
| 6 | `startswith`: el texto está, pero no al comienzo |

Hay otras reglas que también aciertan en las seis. Las probamos:

- puertos `[80,8080]` en lugar de `any`: no vería otro puerto que se abra después;
- `$HOME_NET` como origen: en Debian incluye todas las redes privadas, así que mira también las demás redes de la fábrica;
- `alert tcp` con `content:"GET /interno/respaldo"` y `startswith`: solo ve ese método, y dio **dos** avisos por el mismo pedido;
- sin `flow`: en estas capturas da igual, porque `http.uri` ya obliga a que Suricata siga la conexión y lea el pedido. Escribirlo deja clara la intención.

Los errores más comunes:

- **Falta el último punto y coma.** Suricata dice `no terminating ";" found`.
- **`http.uri` después del `content`.** Con `startswith` a continuación, dice `startswith needs a preceding content option`.
- **Sin `http.uri` y con `startswith`.** Se puede leer, y no avisa nunca: busca al comienzo de lo que mandó el cliente, y ahí está `GET`.
- **`endswith` de más.** Pierde la 5, que termina en `?dia=lunes`.

**Lo que esto no demuestra:** que la regla sea la mejor, ni que vaya a acertar con tráfico que no probaste.

## 4. Tres candidatas

| Regla | Avisa en | Cuántos | Qué tiene |
| --- | --- | --- | --- |
| A | 1, 2, 4, 5 y 6 | 5 | Busca el texto en cualquier parte, sentido y servidor. Solo calla en la cifrada |
| B | 2 y 6 | 2 | Pierde la 5 por el puerto y avisa de más en la 6 |
| C | 2 y 5 | 2 | Acierta en las seis |

- **Contar no alcanza.** B y C dan dos avisos, el número esperado, y B se equivoca dos veces: le falta uno y le sobra otro. Hay que mirar **cuáles**.
- **A en la captura 1.** El origen es `10.12.2.20:80`, el servidor: el texto viajó en su respuesta. Leer ese aviso como «`pedidos` pidió la ruta» sería al revés.
- **El arreglo de B** son dos cambios: el puerto `80` por `any` (lo prueba la 5) y sumar `startswith` después del `content` (lo prueba la 6). Queda igual que C.

**Lo que esto no demuestra:** que A no sirva nunca. En la próxima parte ve algo que C no.

## 5. Dos capturas más, y la palabra `drop`

| | ¿La pregunta se contesta que sí? | C | Qué es |
| --- | --- | --- | --- |
| 7 | No: pide la guía, `/interno/respaldo-guia` | Avisa | Falso positivo. `startswith` no dice dónde termina la ruta |
| 8 | Sí: pide la ruta vieja | Calla | Falso negativo. Falta la apertura, y Suricata no retomó la conexión |

En el `eve.json` de C para la 8 no hay ni un evento `http`: Suricata no llegó a leer el pedido como HTTP. La regla A sí avisa ahí, porque busca texto en cualquier paquete. Con la opción `stream.midstream=true`, C también avisó.

**Qué hacer con la 7.** Hay más de una decisión buena:

- **Sumar una excepción**, después de `startswith`: `content:!"/interno/respaldo-guia"; startswith;`. El `!` pide que el texto **no** esté. Se probó: calla en la 7 y sigue avisando en la 2 y la 5. Se deja de ver todo lo que empiece con esa ruta, también una página nueva que alguien llame así.
- **Dejarla.** Si la guía se abre una vez por mes, leer ese aviso cuesta poco. Lo que se pierde es algo de atención.

**Con `drop`:**

- Leyendo una copia, `action` dice `allowed`. El aviso sale en el paquete 7 y trae `status` 200: el servidor ya había contestado.
- Con `--simulate-ips` dice `blocked`. Se decide en el paquete 4, el pedido, antes de cualquier respuesta. Por eso no hay `status`.

**La nota para la fábrica**, por ejemplo: «Para bloquear, Suricata tiene que estar en línea entre la red de trabajo y los servidores. Con la regla de hoy, quien abra la guía de la captura 7 se queda sin página, y si Suricata se detiene, según cómo esté configurado, puede cortar el paso o dejar de mirar. Antes la dejaría avisando unas semanas, revisaría cada aviso y miraría qué habría bloqueado. Quizás no haga falta: sacar la página vieja de `pedidos` resuelve el problema sin una regla».

**Lo que esto no demuestra:** qué pasaría en línea de verdad. `--simulate-ips` cambia la decisión de Suricata sobre un archivo; no hay ningún equipo esperando del otro lado.

## 6. La ronda y el taller

**La ronda 3:** solo la `d`. `/precios-mayoristas` empieza con `/precios`, y la regla no pide más. La `a` tiene el texto en la respuesta; la `b` viene de otra red; la `c` lo tiene en el cuerpo; en la `e` no está al comienzo; la `f` va cifrada. En las otras rondas cambian las capturas. Si `check.sh` dice «ronda: todo coincide», leíste bien la regla.

**En qué pedidos avisa** la regla del taller:

| | ¿Avisa? | Por qué |
| --- | --- | --- |
| 1 | Sí | Cumple todo. El origen es `any`, así que incluye la computadora de diseño |
| 2 | Sí | Cumple todo |
| 3 | No | Va al 8080, y la regla pide el 80 |
| 4 | No | El método es `GET` |
| 5 | Sí | `/moldes` está en la ruta, y no se pide que esté al comienzo |
| 6 | No | Va cifrado, y a otro puerto |

**Dictamen:**

1. **Equivocado.** Los avisos son tres, pero el 1 es de la computadora autorizada y el 5 va a otra ruta. Además falta el 3, que no correspondía y no avisó. De los pedidos legibles, los cambios de moldes que no correspondían son dos: el 2 y el 3.
2. **Equivocado.** `allowed` dice que Suricata no frenó el paquete. Y según el caso solo la computadora de diseño puede cambiar un molde: el pedido 2 salió de otra.
3. **Equivocado.** El sensor recibe una copia, así que `drop` no frena nada. Y la respuesta 200 muestra que el servidor lo contestó.
4. **Falta evidencia.** No se puede leer. Lo sabe el registro del servidor.

**La regla corregida**, por ejemplo:

```text
alert http [10.14.1.0/24,!10.14.1.5] any -> 10.14.2.9 any (msg:"Molde cambiado desde otro equipo"; flow:established,to_server; http.method; content:"PUT"; http.uri; content:"/moldes/"; startswith; sid:1000031; rev:2;)
```

Los corchetes agrupan y el `!` exceptúa: toda esa red menos la computadora de diseño. La probamos con seis capturas como las de la tabla y avisa en la 2 y la 3.

**Dos pruebas más**, por ejemplo: un `PUT /moldes/15` desde `10.14.1.30` que reciba un 403, que tiene que avisar porque la pregunta es por el pedido; y un `PUT /planos/7` desde `10.14.1.18`, que no.

**¿Bloquear mañana?** Con esta regla, no. Frenaría a la computadora de diseño y los cambios de la 5, que nadie dijo que estuvieran mal, y dejaría pasar la 3. Con la corregida, tampoco enseguida: el sensor recibe una copia, y falta verla un tiempo con el trabajo normal. Lo más directo es que el propio servidor acepte cambios solo de quien corresponde.
