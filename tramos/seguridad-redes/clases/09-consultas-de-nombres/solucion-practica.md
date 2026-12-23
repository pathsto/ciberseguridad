# Una resolución de referencia

Las salidas son del laboratorio. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Qué pide la guía y qué hay en los archivos

- **¿Alcanza con las consultas de ahora?** No. La guía pide guardar «both current and historical DNS traffic», para poder investigar después.
- **¿Con qué se cruzan?** Con la historia de las asignaciones, «such as a Dynamic Host Configuration Protocol (DHCP) lease history». No sirve la lista de ahora: hace falta saber quién tenía la dirección en cada momento.
- **¿Qué se registra siempre?** Las consultas y respuestas de dominios que el servicio de DNS clasificó como maliciosos o no autorizados. Las entradas de dominios conocidos y seguros se pueden sacar antes de mandar el registro a analizar, pero la guía recomienda conservar uno completo.
- **Dos equipos, una dirección:** `10.7.1.34`, por la columna `equipo` y por la `mac`, que cambia. **Un equipo, dos direcciones:** `reparto`, que tiene la misma `mac` en P3 y en P7.
- **La predicción.** Lo que hay que comprobar es de quién era `10.7.1.34` a la hora de la consulta, no a la hora del aviso.

**Lo que esto no demuestra:** que los préstamos estén completos. Un equipo con una dirección escrita a mano no figura.

## 2. Siete cruces y una ronda

`C05` es de las 11:20:02 UTC. P3 va de 07:52:48 a 12:31:05, hora local: de 10:52:48 a 15:31:05 UTC. La consulta cae adentro, así que era `reparto`. P6, el de `tablet-ventas`, empieza a las 16:10:12 UTC, casi cinco horas después.

```text
C05 P3 203.0.113.80 F07 con
C01 P2 198.51.100.21 F01 con
C07 P1 203.0.113.80 ninguno
C09 P4 192.0.2.77 F19 sin
C10 P3 ninguna ninguno
C11 P6 192.0.2.44 F22 con
C14 P2 198.51.100.90 ninguno
```

- **C01.** La respuesta trajo dos direcciones y la conexión fue a la segunda. Quien busca solo la primera encuentra `F09`, 43 minutos después. `check.sh` también lo acepta, porque es una conexión posterior del mismo equipo, pero la primera es `F01`.
- **C07.** Hay flujos hacia `203.0.113.80`, y ninguno sale de `10.7.1.40`.
- **C09.** Tres paquetes de ida, 180 bytes y ninguna vuelta. Es un intento.
- **C10.** `NXDOMAIN`: sin dirección no hay flujo que buscar. A las 14:50:09 UTC, `10.7.1.34` todavía era de `reparto`.
- **C11.** El mismo nombre que `C02` y la misma dirección de origen, con otro equipo: a esa hora ya era `tablet-ventas`. `F03` es anterior a esta consulta.
- **C14.** `despacho` se conectó con esa dirección (`F26`). `oficina`, que es quien hizo esta consulta, no.

**Las tres frases:**

- `C07`: «`agente` preguntó por `premio-sifones.example` y el sensor no vio que después intentara conectarse». No se sabe por qué preguntó. Una explicación posible es que leyó un mensaje con ese enlace.
- `C09`: «`despacho` preguntó por `turnos-camion.example` e intentó conectarse, y el sensor no vio una respuesta». No se sabe por qué.
- `C14`: «`oficina` preguntó por `hielo-seco.example` y el sensor no vio que intentara conectarse».

`C07` y `C14` tienen la misma forma: pregunta sin intento. `C09` tiene un paso más: hubo intento y no hubo respuesta.

**La ronda 3:**

```text
C104 P101 192.0.2.131 ninguno
C106 P104 ninguna ninguno
C107 P108 203.0.113.149 F109 con
C108 P106 192.0.2.56 F111 con
C109 P107 198.51.100.207 ninguno
```

La trampa es `C109`. Hay una conexión de `10.7.1.39` con `198.51.100.207`, `F103`, pero es de la mañana, cuando la dirección era de `laboratorio`. La consulta la hizo `notebook-3`. En `C104` hay otra parecida: la conexión existe y es de otra dirección, `10.7.1.86`.

## 3. La línea de tiempo del aviso

Siete registros alcanzan. Podés tener más, y en los préstamos vale la otra punta:

```text
hora,registro,que_muestra
01:10:04,P1,"agente recibe 10.7.1.40 y la tiene hasta la noche"
10:52:48,P3,"reparto recibe 10.7.1.34, y la tiene hasta las 15:31:05"
11:20:02,C05,"10.7.1.34 pregunta por premio-sifones.example y recibe 203.0.113.80"
11:20:03,F07,"10.7.1.34 le manda 18 paquetes a 203.0.113.80"
11:20:03,F08,"vuelven 22 paquetes, 21.480 bytes de IP"
12:40:15,C07,"10.7.1.40 pregunta por el mismo nombre"
16:10:12,P6,"10.7.1.34 pasa a tablet-ventas, hasta las 20:40:30"
```

P1 empezó el 17 a las 22:10:04 locales, que en UTC ya son las 01:10:04 del 18. El aviso llegó a las 16:00 locales, las 19:00 UTC: adentro de P6.

**Un párrafo posible para la encargada:**

> Dos equipos preguntaron por `premio-sifones.example`: `reparto`, a las 8:20, y `agente`, a las 9:40, hora local. `reparto` se conectó un segundo después con la dirección que recibió, y hubo ida y vuelta durante 38 segundos. De `agente` no vimos una conexión. La tablet de ventas tiene hoy la dirección `10.7.1.34`, pero a esa hora la tenía `reparto`: ninguno de estos registros la relaciona con el aviso, así que no hay motivo para formatearla. No sabemos quién usaba `reparto`, qué se vio ni si se escribió una clave. Primero hay que revisar `reparto`, que ahora usa la dirección `10.7.1.35`, y preguntarle a quien lo tenía.

**Lo que esto no demuestra:** que `reparto` haya abierto justo ese sitio. En `203.0.113.80` hay por lo menos otro nombre. Lo que hace más probable a `premio-sifones.example` es la consulta de un segundo antes.

## 4. Conexiones sin pregunta

```text
sueltos F13 F15 F20
```

| Flujo | Explicaciones que siguen en pie | Dato que las separaría |
| --- | --- | --- |
| F13, `visita` a `192.0.2.53`, puerto 853 | DNS cifrado con un servidor que el equipo trae configurado por su dirección; otro programa que usa ese puerto | La configuración de DNS del equipo, y de quién es `192.0.2.53` |
| F15, `visita` a `203.0.113.80`, puerto 443 | Preguntó por DNS cifrado, cuatro segundos antes; tenía la respuesta guardada | El historial o la caché del propio equipo |
| F20, `despacho` a `198.51.100.44`, puerto 443 | Respuesta guardada desde ayer; dirección escrita en un programa; DNS cifrado por el puerto 443 | Las consultas del 17, y qué programa abrió esa conexión |

- **`F09`** va a `198.51.100.20`, que `oficina` recibió en `C01` 43 minutos antes. El TTL era 3600, una hora: todavía podía usarla. Una sola pregunta, dos conexiones.
- **`F15`** no permite nombrar el sitio. En `203.0.113.80` están `premio-sifones.example` y también `catalogo-vidrio.example` (`C06`), y puede haber más. Se sostiene: «`visita` intercambió datos con `203.0.113.80`, y no sabemos qué nombre pidió».
- **Si la respuesta estaba en la caché:** se ve la conexión y no se ve una pregunta nueva. El nombre puede estar en una consulta más vieja, como con `F09`, o en un registro que ya no tenés.
- **Si usó DNS cifrado con otro servidor:** se ve la conexión con ese servidor, y no se ve qué nombre preguntó ni qué le contestó. Si es por el puerto 443, además, la conexión se parece a cualquier otra.

**Lo que esto no demuestra:** que en `F13` haya DNS. El 853 es el puerto habitual, no una prueba.

## 5. Una ráfaga y una serie de nombres largos

```text
rafaga P6
largos P1
```

La ráfaga empezó a las 17:12:05 UTC, las 14:12:05 locales: `10.7.1.34` ya era `tablet-ventas`. La serie larga salió de `agente`.

| | Ráfaga | Nombres largos |
| --- | --- | --- |
| Qué tiene de raro | 36 nombres distintos en 36 dominios, sin sentido, en 84 segundos, y ninguno existe | 24 nombres distintos bajo un solo dominio, cada uno con una etiqueta de 40 caracteres del 0 al 9 y de la a a la f |
| Una causa común | Un programa que prueba con nombres al azar si la red inventa respuestas, o un resolver que bloquea nombres y contesta que no existen | Un antivirus que consulta la huella de cada archivo. Una huella SHA-1 se escribe justo con 40 de esos caracteres |
| Una causa preocupante | Un programa que genera nombres hasta dar con el de su dueño | Datos que salen de a pedazos, escritos en los nombres |
| El primer dato | Qué programa preguntó, en `tablet-ventas` | Qué programa preguntó, en `agente`, y de quién es `fichas.example` |
| Si fuera la común | Un programa conocido, y la misma forma en otros equipos que lo tienen | Un antivirus instalado con ese servicio en su documentación. Las etiquetas son huellas de archivos del equipo |
| Si fuera la preocupante | Un programa que nadie instaló, y nombres nuevos cada día. Quizás uno que sí existe, con una conexión enseguida | Un dominio que nadie reconoce, y etiquetas que no corresponden a ningún archivo |

Tus causas pueden ser otras. Sirven si explican los números y si el dato que pedís daría un resultado distinto en cada caso. La prueba de Chromium, por ejemplo, no alcanza: pide tres nombres, y acá hay 36.

- **`127.0.0.2`** no es para conectarse: es una respuesta con un significado acordado, como «esta huella está en mi lista». Así contesta, por ejemplo, el servicio enlazado en la lectura 3.
- **¿No salió nada?** No vale para la larga. Si el resolver preguntó afuera, el dueño de `fichas.example` recibió los 24 nombres enteros, sean huellas o pedazos de otra cosa. En la ráfaga también salieron preguntas, hacia los servidores que contestaron que esos nombres no existen. Lo que cambia es que ahí no hay un mismo dueño que junte las partes.

**Lo que esto no demuestra:** cuál de las dos columnas pasó. Con estos archivos no se puede saber.

## 6. El criadero de caracoles

| | Dictamen | Por qué |
| --- | --- | --- |
| 1 | Está equivocado | El único flujo hacia `192.0.2.120` es iii, de las 15:20:31 UTC, las 12:20:31 locales. A esa hora la dirección era de `notebook-visita` |
| 2 | Se sostiene | Consulta 3 y préstamo b |
| 3 | Está equivocado | iii son tres paquetes de ida y no hay vuelta. De esa dirección no llegó nada |
| 4 | Falta evidencia | Ninguna tabla muestra a qué otros servidores les habló `sala-cria` |
| 5 | Falta evidencia | Se ve qué se preguntó, no qué programa fue |
| 6 | Falta evidencia | Las consultas anteriores a las 11:00 UTC se borraron, y un equipo con DNS cifrado no figuraría |
| 7 | Está equivocado | Los flujos i y ii son de las 12:10 **UTC**, las 9:10 locales. A las 12:10 locales, las 15:10 UTC, no hay ninguno |
| 8 | Se sostiene | Consulta 2, préstamo a, flujos i y ii |

- **Punto 4.** Dos explicaciones más: `sala-cria` preguntó antes de las 11:00 UTC y guardó la respuesta, porque el TTL de ese nombre es de un día; o el programa trae la dirección escrita. Las separarían los demás flujos de ese equipo, que no te pasaron, y la configuración del programa.
- **Punto 5.** En la ráfaga había 36 nombres distintos en 36 dominios. Acá es **un** nombre, de la propia red, repetido cada 30 segundos. Se parece más a un programa que busca un equipo que cambió de nombre.
- **Punto 1, reescrito:** «`empaque` preguntó por `recetas-mar.example` a las 8:58, hora local, y el sensor no vio que se conectara con la dirección que recibió».

## Las cuentas de la lectura

**Bloque 2, la cerería.** K7 va de las 15:45:00 a las 21:00:00 UTC. Las 15:20:10 UTC caen en K4: preguntó `pedidos`. Las 16:20:10 UTC caen en K7: preguntó `horno-2`. Sin convertir, las 15:20 parecen caer en K7, y la primera pregunta se le cargaría a `horno-2`.

**Bloque 3, los 200 nombres.** Que no se haya conectado con nadie no alcanza para cerrar el caso: si el resolver preguntó afuera, los nombres ya le llegaron al dueño de `respaldo.example`. Pueden ser una copia de seguridad que usa ese servicio, un antivirus o datos que salen. El primer dato es qué programa hizo las consultas y de quién es ese dominio.
