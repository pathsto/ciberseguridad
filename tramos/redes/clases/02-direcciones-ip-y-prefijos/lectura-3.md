# Repartir un bloque sin que se pise

## De dónde salen las direcciones

Para una red interna no hace falta pedirle direcciones a nadie. Hay tres bloques **privados**, reservados para eso:

- `10.0.0.0/8`
- `172.16.0.0/12`, que llega hasta `172.31.255.255`
- `192.168.0.0/16`

Cualquier organización puede usarlos adentro, y por eso no son únicas: la misma dirección puede estar en uso en muchas redes que no se conocen entre sí. Desde internet no sirve para encontrar un equipo.

Un **bloque** es un conjunto de direcciones seguidas con el mismo prefijo. Repartirlo es cortarlo en redes más chicas, una para cada grupo de equipos.

## Cuántos equipos entran

Una red con prefijo /n tiene $2^{32-n}$ direcciones. Dos no se le dan a ningún equipo:

- la primera, con todos los bits del equipo en 0, es la **dirección de red**: la nombra;
- la última, con todos en 1, es la de **broadcast**: lo que se manda ahí es para todos los equipos de esa red.

La excepción es /31: en un enlace punto a punto, que une solo a dos equipos, las dos direcciones son para ellos.

| Prefijo | Direcciones | Se pueden asignar |
| --- | --- | --- |
| /28 | 16 | 14 |
| /27 | 32 | 30 |
| /26 | 64 | 62 |
| /25 | 128 | 126 |
| /24 | 256 | 254 |
| /23 | 512 | 510 |

De las que se pueden asignar, **una es para el router**, que tiene una dirección en cada red que une. Si hay 30 equipos, hacen falta 31 direcciones: /27 no alcanza.

## Las cuatro condiciones

Un reparto es válido si cada red:

1. **Alcanza** para sus equipos y el router.
2. **Está alineada**: empieza donde puede empezar una red de su tamaño. Una /26 empieza en un múltiplo de 64.
3. **Entra** en el bloque, de la primera dirección a la última.
4. **No se pisa** con otra: no comparten ninguna dirección.

La segunda es la menos intuitiva. ¿Por qué no puede haber una red /26 que vaya de `.100` a `.163`? Son 64 direcciones seguidas. Pero 100 es `01100100` y 163 es `10100011`: ya difieren en el primer bit. No comparten los primeros 26 bits, así que ningún prefijo /26 las junta. `192.168.60.100/26` es la dirección de un equipo, y su red es `192.168.60.64/26`.

## Un caso resuelto

Caso ficticio. Un club tiene el bloque `192.168.60.0/24` y tres grupos: salón, 50 equipos; depósito, 25; cámaras, 10.

**Primero, el tamaño.** Sumá el router y buscá la red más chica que alcance:

| Red | Con el router | Prefijo | Direcciones |
| --- | --- | --- | --- |
| Salón | 51 | /26 | 64 |
| Depósito | 26 | /27 | 32 |
| Cámaras | 11 | /28 | 16 |

**Después, el lugar.** Conviene ubicar primero la más grande, porque es la que tiene menos lugares donde empezar:

| Red | Dirección de red | Última (broadcast) |
| --- | --- | --- |
| Salón | `192.168.60.0/26` | `192.168.60.63` |
| Depósito | `192.168.60.64/27` | `192.168.60.95` |
| Cámaras | `192.168.60.96/28` | `192.168.60.111` |

**Al final, las cuatro condiciones.** Cada red alcanza; 0, 64 y 96 son múltiplos de 64, 32 y 16; todas terminan antes de `.255`; y cada una empieza después de que termina la anterior.

No es la única respuesta. Las cámaras en `192.168.60.240/28` también cumplen todo, y dejan lugar al lado del depósito para que pase a /26 si crece. Ese día habrá que cambiar el prefijo en todos sus equipos y en el router. Dos repartos distintos pueden ser válidos. Para elegir hay que pensar qué va a cambiar, y anotar el motivo.

## Para decidir sin ayuda

Caso ficticio. Un taller tiene el bloque `192.168.70.0/25`. Alguien propone este reparto y dice: «Los tamaños alcanzan y cada red empieza en un múltiplo de su tamaño: está bien».

| Red | Equipos | Propuesta |
| --- | --- | --- |
| Máquinas | 45 | `192.168.70.0/26` |
| Oficina | 20 | `192.168.70.64/27` |
| Cámaras | 8 | `192.168.70.80/28` |

Antes del chequeo, escribí la primera y la última dirección de cada red y decidí si aceptás la propuesta. La lectura no lo resuelve.

## Para llevarte

- Dos direcciones están en la misma red **según un prefijo**. Sin él, la pregunta no tiene respuesta.
- Cada equipo decide con su propio prefijo. Dos equipos pueden no estar de acuerdo, y el error puede verse solo en la respuesta, o no verse.
- Una red de $2^k$ direcciones empieza en un múltiplo de $2^k$. Que haya lugar seguido no alcanza.
- Un reparto se comprueba con cuatro condiciones, no contra una única respuesta correcta.

> **Fuente:** los tres bloques privados y que sus direcciones no son únicas fuera de cada organización, de §3 del [RFC 1918](https://www.rfc-editor.org/rfc/rfc1918.html). La dirección con todos los bits del equipo en 1 como broadcast, y que ni esa ni la de todos en 0 se le dan a un equipo, de §3.2.1.3 del [RFC 1122](https://www.rfc-editor.org/rfc/rfc1122.html#page-29). La excepción de /31, de §2.1 del [RFC 3021](https://www.rfc-editor.org/rfc/rfc3021.html). Que las redes que se juntan en un prefijo tienen que compartirlo, de §3.3.5 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html). Todo eso solo se enlaza. Los casos, las tablas y las cuentas son propios.
