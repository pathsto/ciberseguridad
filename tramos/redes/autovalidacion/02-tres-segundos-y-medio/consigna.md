# Desafío 2 · Explicar con una captura, por IPv4 o por IPv6, por qué una conexión falla o se demora

Cubre las clases 6 a 9 y se resuelve con lo visto hasta la 9.

**Si hiciste solo las clases esenciales, hay una versión más corta.** Las partes 1, 2 y 3 usan la clase 9, y el intento por IPv6, la 6. Son para profundizar: podés saltearlos. De la parte 4 hacé dos arreglos: las conexiones que se juntan y el aviso que `molinete` no recibe. Validá con «esencial».

Recibís una captura, el registro de dos programas y seis afirmaciones de un informe. Completás los números que faltan, repartís la demora entre sus causas y decidís qué afirmaciones se sostienen. Lo validás con un agente o con la página para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: documentación.** Valen las clases 1 a 9, los manuales de los comandos y una calculadora. El asistente entra recién para validar.
- **Dónde se hace.** En papel o en un archivo de texto. Todo lo que hace falta está en esta página: no hay que instalar nada, abrir una terminal ni tener una cuenta.
- **Cuánto lleva.** Entre una hora y una hora y media. Es una estimación: todavía no la medimos. Podés cortar entre una parte y otra, y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 10 o con otro tramo aunque no lo hayas terminado.

## El caso

Caso ficticio. **La captura y los registros están preparados: los escribimos para el caso y no salen de una red que hayamos armado.** Un centro de esquí carga los pases del día desde `boleteria` en `pases`, un servidor que está en otra red. Cada carga hace cuatro cosas:

1. Se conecta con `pases` por TCP 7070. Prueba primero por IPv6 y, si no puede, por IPv4.
2. Manda el **lote** de pases y espera la respuesta.
3. Manda el **cierre** del lote y espera la respuesta.
4. Le avisa por UDP 7171 al `molinete` que hay pases nuevos, y cierra la conexión.

La carga termina, pero tarda más de tres segundos, y el molinete no se entera.

| Equipo | IPv4 | IPv6 |
| --- | --- | --- |
| `boleteria` | `10.96.1.31` | `2001:db8:e6:1::31` |
| `pases` | `10.96.2.25` | `2001:db8:e6:2::25` |
| `molinete` | `10.96.2.40` | no usa |

Entre las dos redes hay un router, sin filtros y sin NAT. La ida y vuelta tarda 90 ms por IPv4 y por IPv6.

Estos equipos siguen las reglas clásicas de la clase 9: quien recibe confirma cada segmento en el acto, y quien manda repite con tres confirmaciones repetidas o cuando vence el timeout, que se duplica cada vez. El margen del timeout nunca baja de 200 ms.

### La captura

Se tomó **en `boleteria`**. Está resumida, con un paquete por renglón y el tiempo en segundos desde el comienzo. Es todo lo que se vio de esos puertos hasta el segundo 20. Los números de secuencia son relativos, como los muestra `tcpdump`: `seq 1:1461` son los bytes 1 a 1460. En los renglones 17 y 23 se omitió el `ack`. Hay cuatro huecos, de **a** a **d**.

```text
n   tiempo   de → a                       qué
 1   0.000   boleteria:48210 → pases:7070   IPv6  [S]   seq 0
 2   0.090   pases:7070 → boleteria:48210   IPv6  [R.]  seq 0, ack 1

 3   0.091   boleteria:41902 → pases:7070   IPv4  [S]   seq 0
 4   0.181   pases:7070 → boleteria:41902   IPv4  [S.]  seq 0, ack 1
 5   0.181   boleteria:41902 → pases:7070   IPv4  [.]   ack 1

 6   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 1:1461, 1460 bytes
 7   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 1461:2921, 1460 bytes
 8   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 2921:4381, 1460 bytes
 9   0.182   boleteria:41902 → pases:7070   IPv4  [.]   seq 4381:5841, 1460 bytes
10   0.182   boleteria:41902 → pases:7070   IPv4  [P.]  seq 5841:6461, 620 bytes
11   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack 1461
12   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack (a)
13   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack (a)
14   0.272   pases:7070 → boleteria:41902   IPv4  [.]   ack (a)
15   0.273   boleteria:41902 → pases:7070   IPv4  [.]   seq 1461:2921, 1460 bytes
16   0.363   pases:7070 → boleteria:41902   IPv4  [.]   ack (b)

17   2.463   pases:7070 → boleteria:41902   IPv4  [P.]  48 bytes, «lote guardado»
18   2.463   boleteria:41902 → pases:7070   IPv4  [.]   ack 49

19   2.470   boleteria:41902 → pases:7070   IPv4  [P.]  seq (c), 90 bytes, el cierre del lote
20   2.760   boleteria:41902 → pases:7070   IPv4  [P.]  seq (c), 90 bytes
21   3.340   boleteria:41902 → pases:7070   IPv4  [P.]  seq (c), 90 bytes
22   3.430   pases:7070 → boleteria:41902   IPv4  [.]   ack 6551
23   3.432   pases:7070 → boleteria:41902   IPv4  [P.]  12 bytes, «cerrado»
24   3.432   boleteria:41902 → pases:7070   IPv4  [.]   ack 61

25   3.440   boleteria:39277 → molinete:7171  IPv4  UDP, 16 bytes
26   3.441   boleteria:41902 → pases:7070   IPv4  [F.]  seq 6551, ack 61
27   3.530   molinete → boleteria           IPv4  ICMP 10.96.2.40 udp port 7171 unreachable
28   3.531   pases:7070 → boleteria:41902   IPv4  [.]   ack (d)
```

### Los registros

El de `boleteria`, con el tiempo de la captura:

```text
3.432  carga terminada
3.440  aviso al molinete enviado
```

El de `pases`, con **su propio reloj**, que no coincide con el de la captura:

```text
07:12:40.318  lote completo, 6460 bytes
07:12:42.418  lote guardado, respuesta entregada al sistema
```

Y `ss` a los 20 segundos, con las columnas que importan:

```text
En pases
State        Local               Peer                 Proceso
LISTEN       0.0.0.0:7070        0.0.0.0:*            pases
CLOSE-WAIT   10.96.2.25:7070     10.96.1.31:41902     pases
CLOSE-WAIT   10.96.2.25:7070     10.96.1.31:41655     pases
CLOSE-WAIT   10.96.2.25:7070     10.96.1.31:41388     pases

En boleteria
State        Local               Peer                 Proceso
FIN-WAIT-2   10.96.1.31:41902    10.96.2.25:7070      -
```

El `41655` y el `41388` son de las cargas de ayer y de anteayer.

### El informe

> 1. IPv6 no anda entre las dos redes: el primer intento falló.
> 2. La carga tarda porque la red pierde paquetes. Sin pérdidas, terminaría casi en el acto.
> 3. Repetir salió más de nueve veces más caro en el cierre que en el lote. En el lote, detrás del segmento que faltaba llegaron otros; en el cierre, no había ninguno detrás.
> 4. El cierre del lote se perdió dos veces en el camino hacia `pases`.
> 5. `pases` junta conexiones sin terminar porque `boleteria` no las cierra.
> 6. El aviso llegó hasta el `molinete`, y ningún programa lo recibió.

## Qué tenés que hacer

1. **Los huecos.** Completá **a**, **b**, **c** y **d**, cada uno con su cuenta. Después decí qué segmento del lote faltó, y con qué renglones lo sabés.
2. **La demora.** Hasta «carga terminada» pasan 3,432 segundos. Escribí, con los renglones de donde sale cada número:
   - cuánto agregó la repetición del lote y cuánto la del cierre;
   - cuánto esperó `boleteria` a que `pases` guardara el lote, y cómo sabés que esa espera no es de la red;
   - cuánto habría tardado sin ninguna repetición, y cuánto si `pases` guardara en el acto pero las repeticiones siguieran.
3. **El informe.** De cada afirmación decí si **se sostiene**, si **es falsa** o si **no se puede saber** con estos datos. En las dos primeras respuestas, con el dato que lo muestra. En la tercera, con otra explicación que daría lo mismo y qué habría que mirar para decidir.
4. **Los arreglos.** Para cada uno de estos tres problemas, qué cambiarías y en qué equipo, y qué se vería distinto en una captura o en `ss` después del cambio:
   - el intento por IPv6 que falla;
   - las conexiones que se juntan;
   - el aviso que el molinete no recibe.

## Qué tenés que lograr

1. **Sigo los números de secuencia:** los cuatro huecos y el segmento que faltó, con su cuenta.
2. **Reparto la demora:** los cinco números salen de la captura, con un margen de 0,01 segundos, y muestro que la espera más larga no es de la red.
3. **Digo lo que los datos sostienen y nada más:** las seis afirmaciones bien clasificadas, cada una con su razón.
4. **Arreglo cada cosa donde está,** y digo qué observación mostraría que quedó.

## Qué entregás

Un solo texto con las cuatro partes. No hace falta escribir código ni comandos: alcanza con decir qué hace distinto cada programa.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado.**
2. Pegalo en el asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá el tuyo, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con un dato concreto. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar las cuatro partes.

**El agente puede equivocarse**, también cuando suena seguro: puede restar mal dos tiempos, leer una causa que la captura no muestra o aprobar de más. No le creas sin mirar:

- Pedile el número de renglón que usó para decidir. Hacelo también cuando diga «logrado».
- **Un tiempo** lo comprobás restando dos renglones de la captura.
- **Un número de secuencia** lo comprobás sumando bytes. El SYN y el FIN ocupan uno cada uno.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te da la solución o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae las cuentas, las seis afirmaciones explicadas y varios arreglos que valen y otros que no. Alcanza para cerrar el desafío. Contiene la solución, así que abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y comprobaste un dato de cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **No sabés qué va en un `ack`.** Es el próximo byte que falta, no el último que llegó. Volvé a la [lectura 1 de la clase 9](../../clases/09-tcp-perdidas-esperas-ritmo/lectura-1.md) y a la [lectura 1 de la clase 8](../../clases/08-tcp-abrir-y-cerrar/lectura-1.md).
- **Los pedazos de la demora no suman.** Escribí los 3,432 segundos como una lista de restas entre renglones, sin saltear ninguno. Después marcá qué parte habría estado igual sin repeticiones.
- **No sabés qué prueba un rechazo.** Volvé a la [lectura 2 de la clase 8](../../clases/08-tcp-abrir-y-cerrar/lectura-2.md) y, para UDP, a la [lectura 2 de la clase 7](../../clases/07-puertos-sockets-udp/lectura-2.md).
- **Todas las afirmaciones te parecen falsas o todas ciertas.** Preguntate qué se vería en `boleteria` si la afirmación fuera falsa. Si se vería lo mismo, los datos no alcanzan.
- **No sabés quién tiene que cerrar.** Volvé a la [lectura 3 de la clase 8](../../clases/08-tcp-abrir-y-cerrar/lectura-3.md).
- **No sabés qué dice `0.0.0.0`.** Volvé a la [lectura 4 de la clase 6](../../clases/06-ipv6-en-la-misma-red/lectura-4.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que estás.

> **Fuente:** el caso, la captura, los registros y el informe son propios. Que el SYN y el FIN ocupan un número, del §3.4 de [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html); las tres confirmaciones repetidas, del §3.2 de [RFC 5681](https://www.rfc-editor.org/rfc/rfc5681.html); el timeout que se duplica, del §5 de [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html). Los 200 ms son los de Linux, de `tcp_rto_min_us` en la [documentación del kernel](https://docs.kernel.org/networking/ip-sysctl.html). Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2. Todo en inglés y solo como enlace.
