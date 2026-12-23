# Solución: cuatro capturas y seis preguntas

Los números de paquete, los contadores y la ronda 7 salen de `probar.sh`, corrido el 23 de diciembre de 2026. Los datos son inventados. Tus palabras pueden ser otras.

## 1. Qué dice la guía

- **Un sensor pasivo** recibe una copia: «no traffic actually passes through the sensor».
- **Un spanning port** puede no ver todo si el switch está mal configurado o si tiene mucha carga: «when a switch is under heavy loads, its spanning port might not be able to see all traffic». También puede quedar deshabilitado por un rato.
- **El tap** suele pedir un corte de la red para instalarlo, y hay que comprarlo.
- **Con dos sensores que ven partes**, puede que ninguno reconozca el hecho completo: cada paso, solo, parece inofensivo.
- **En línea** si se va a frenar tráfico; **pasivo** si no.

El primer sensor iría en `r1`. La frase es «divisions between networks»: ahí se separan la oficina, internet y la casa central. Falta decidir de qué lado, y eso lo resuelven las preguntas.

## 2. La misma conexión, cuatro veces

| Captura | Renglón | Hora | Origen | Destino | Bytes |
| --- | --- | --- | --- | --- | --- |
| `equipo` | 2 | 14:07:21.400 | `10.7.1.11:51244` | `10.7.50.10:8443` | 60 |
| `antes` | 1 | 14:05:04.000 | `10.7.1.11:51244` | `10.7.50.10:8443` | 60 |
| `despues` | 1 | 14:05:04.000 | `10.7.9.2:51244` | `10.7.50.10:8443` | 60 |
| `tunel` | 1 | 14:05:04.000 | `203.0.113.9:51820` | `198.51.100.40:51820` | 124 |

El NAT cambia el origen. El túnel esconde los dos. La hora de `equipo` no cierra: dice que el paquete salió más de dos minutos **después** de que `r1` lo viera.

Los 64 bytes que sobran son el paquete de afuera: su cabecera de IP, la de UDP, lo que agrega WireGuard y un relleno.

A las 14:05:58, `tunel` muestra un paquete de ida y uno de vuelta entre las puntas, y nada más. `despues` muestra qué fueron: un `SYN` hacia `romaneo`, puerto 5432, y un `RST` de respuesta. No dice qué equipo lo mandó, porque sale con la dirección de `r1`. Eso está en `antes`: fue `agente`.

## 3. Seis preguntas y dos sensores

| | `equipo` | `antes` | `despues` | `tunel` |
| --- | --- | --- | --- | --- |
| 1. ¿Rechazó `romaneo`? | no | sí, 23 | sí, 16 | no: va cifrado |
| 2. ¿Quién le habló al puerto 22? | no | no | no | sí, 15 y 30 |
| 3. ¿Qué equipo le habló a `192.0.2.80`? | no | sí, 12 | no: no va por el túnel | no: sale como `203.0.113.9` |
| 4. ¿Llegaron los pesos? | sí, 1, 16 y 17 | no | no | no |
| 5. ¿Última vez con `romaneo`? | no: solo ve lo de `despacho` | sí, 23 | sí, 16 | no: el túnel lleva también lo de otros servidores |
| 6. ¿Desde dónde llega el túnel? | no | no | no | sí, 2 |

**Mirando solo `equipo`**, la última vez sería la del renglón 15, a las 14:07:23. Está mal dos veces: el reloj adelanta, y `agente` habló con `romaneo` después. Nada en esa captura avisa que falta alguien. Lo dice el plano.

| Par | Contesta |
| --- | --- |
| `equipo` y `antes` | 4: 1, 3, 4 y 5 |
| `equipo` y `despues` | 3: 1, 4 y 5 |
| `equipo` y `tunel` | 3: 2, 4 y 6 |
| `antes` y `despues` | 3: 1, 3 y 5 |
| **`antes` y `tunel`** | **5: todas menos la 4** |
| `despues` y `tunel` | 4: 1, 2, 5 y 6 |

`antes` y `tunel`. `antes` contesta tres, y `despues`, dos que ya están en `antes`.

En `trabajo/respuestas.txt`:

```text
1 antes despues
2 tunel
3 antes
4 equipo
5 antes despues
6 tunel
par antes tunel
quedan 4
```

**Lo que no ve ninguno:** lo que se manden `balanza` y `agente`. Están en la misma subred, no pasa por `r1`, y `equipo` ve solo lo de `despacho`. Para verlo haría falta un puerto espejo en el switch, que suma otro sensor que mantener y muestra también lo que nadie preguntó, o una captura en uno de esos equipos.

**Una séptima pregunta para `despues`:** por ejemplo, «¿entró alguien de la casa central a administrar `r1` por el túnel?». Ese paquete va dirigido a `10.7.9.2`: en `tunel` va cifrado y a `lan0` no llega.

## 4. La hora y lo que falta

**El reloj.** El `SYN` está a las 14:07:21.400 en `equipo` y a las 14:05:04.000 en `antes`: 137,4 segundos. El último paquete, a las 14:07:23.754 y a las 14:05:06.354: otra vez 137,4. En esos dos segundos la diferencia no cambió. El que está mal es `despacho`, porque `r1` toma la hora por NTP. Adelanta, así que se resta: `corregir -137.4`.

Corregido, el primer peso es de las 14:05:01.200. El intento al puerto 5432 es de las 14:05:58, casi un minuto **después**. Sin corregir, el peso figura a las 14:07:18 y el orden queda al revés.

**Los perdidos.** El contador de `antes` dice 3. En la conexión con `romaneo` faltan justo tres, así que son todos: `faltan 7 9 12`, los paquetes de 1252, 912 y 92 bytes que mandó `romaneo`. Hay una pista aun sin `equipo`: en `antes`, `despacho` manda dos `ACK` seguidos, el 6 y el 7, que confirman algo que la captura no muestra.

El 1, el 16 y el 17 de `equipo` son los pesos de `balanza`. No se perdieron: van por el switch y nunca llegan a `lan0`. Los dos casos se ven igual, como un hueco, y tienen causas distintas.

**Si se hubiera perdido el `RST`,** en `antes` quedaría un `SYN` sin respuesta, y habrías contestado «no lo rechazó, no contestó». El contador distinto de 0 tendría que hacerte dudar. `despues` lo mostraría: para eso sirve que dos lugares vean lo mismo.

**La ronda 7.** `despacho` anota 14:24:27 lo que `r1` anota 14:22:30: adelanta 117 segundos.

| Evento | Cuenta | UTC |
| --- | --- | --- |
| `a`, `despacho` | 14:26:12 − 117 s | 14:24:15 |
| `b`, `despacho` | 14:26:26 − 117 s | 14:24:29 |
| `c`, `balanza` | 11:26:13 + 3 h | 14:26:13 |
| `d`, `romaneo` | 11:25:08 + 3 h | 14:25:08 |
| `e`, `r1` | ya está | 14:25:46 |
| `f`, `r1` | ya está | 14:23:05 |

El orden es `f a b d e c`. En otra ronda, seguí los mismos dos pasos: primero la zona, después el reloj.

## 5. Qué se guarda

```text
guarda antes cabeceras 7 para 1 lee redes
guarda antes flujos 180 para 3,5 lee seguridad
guarda tunel flujos 180 para 2,6 lee seguridad
```

La cuenta es 7 × 1,5 + 180 × 0,02 + 180 × 0,03 = 10,5 + 3,6 + 5,4 = **19,5 GB**. También vale un renglón por pregunta, o la 5 aparte con 30 días. Los puestos son una elección.

- **Todo en cabeceras:** 180 × 1,5 + 180 × 1,6 = 558 GB. No entra.
- **El contenido de `tunel`:** 25 GB por día, y casi todo cifrado. Ninguna pregunta lo pide.
- **La 1 pide cabeceras** porque el `RST` es un flag, y los flujos de este tramo no los tienen. Un flujo mostraría un paquete de ida y uno de vuelta: hace pensar en un rechazo, no lo prueba.
- **Un uso que no se debería permitir:** revisar los flujos de `antes` para ver a qué hora se sienta cada persona a trabajar.
- **Queda afuera la 4.** A quien la necesite: «ninguno de los dos sensores ve ese tráfico. Buscalo en el programa de `despacho` que recibe los pesos». Que falte en los sensores no dice que los pesos no hayan llegado.

## 6. La mapoteca

**La línea de tiempo.** La misma conexión figura a las 02:05:10 UTC en `r` y a las 23:08:40 en `planos`. Las 23:08:40 locales son las 02:08:40 UTC, así que `planos` adelanta 3 minutos y 30 segundos.

| UTC | Qué pasó |
| --- | --- |
| 02:05:10 | `agente` abre una conexión con `planos` |
| 02:05:40 a 02:08:30 | Lectura de 900 planos, ya corregida |
| 02:10:05 a 02:24:40 | Diez conexiones suben 1,1 GB a `198.51.100.90` |

| Punto | Dictamen | Por qué |
| --- | --- | --- |
| 1 | Falta evidencia | Después del NAT, los equipos de `salas`, los de `deposito` y el propio router salen con la misma dirección. La lectura hace sospechar de `agente`, y no lo prueba |
| 2 | Se sostiene | Terminó a las 02:08:30. Con la zona y sin el reloj daba 02:12:00, y parecía falso |
| 3 | Equivocado | El 0 habla de lo que llegó a `borde`. Lo que va de `salas` a `deposito` no pasa por ahí: la conexión de B es un ejemplo |
| 4 | Falta evidencia | `planos` y `copias` comparten subred. Nada de lo que se guardó ve lo que hay entre ellas |
| 5 | Equivocado | Las conexiones son TLS: quedaría guardado un año de datos cifrados, y sin saber qué equipo los mandó |
| 6 | Se sostiene | La pregunta es por una dirección que en `borde` ya se cambió |

**El segundo sensor** va en `r`, en la interfaz de `salas`, antes del NAT. Alcanza con flujos: por ejemplo, 180 días, para saber qué equipo le habla a qué dirección, leídos por quien atiende los incidentes. No diría qué planos salieron: para acercarse a eso está el registro de `planos`, que hay que conservar y al que hay que arreglarle el reloj.

**Seguiría sin verse** lo que se hablan `planos` y `copias`, y lo que se hablan los equipos de `salas` entre sí. Tampoco se sabría qué equipo de `deposito` sale a internet: no pasa por la interfaz de `salas`, y en `borde` su dirección ya está cambiada.

El informe invita a comprar disco. Lo que faltaba era un lugar.
