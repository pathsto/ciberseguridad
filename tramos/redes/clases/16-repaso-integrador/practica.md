# Una captura, una red rota y seis casos

**Ayuda permitida: documentación.** Tus apuntes, las páginas de las clases, los manuales y el RFC. Sirve para buscar cómo se escribe algo o qué dice una norma, no para que te den el diagnóstico hecho. Todo es gratis y sin cuenta.

**Antes de cada prueba escribí qué esperás.** Después compará y explicá la diferencia. Es lo mismo que te van a pedir en la práctica en vivo.

Son 165 minutos en cinco partes. Podés cortar al terminar cualquiera. Los mejores cortes son entre la 2 y la 3, y al terminar la 5.

La clase completa son más de cinco horas. Un reparto posible: hasta la parte 2, dos horas; las partes 3 a 5, una hora y cuarenta; el error plantado, el ensayo, los siete casos y la entrega, otra hora y cuarenta.

**Qué necesitás.** Una terminal con Python 3.9 o más nuevo y la carpeta del laboratorio:

```sh
git clone https://github.com/pathsto/ciberseguridad.git   # si todavía no lo tenés
cd ciberseguridad/tramos/redes/labs/16-repaso-integrador
bash preparar.sh
```

`diagnostico.py` **calcula, no observa**: lee una red escrita en un archivo y aplica las reglas de los protocolos. No abre conexiones ni mira tu red. Lo que simplifica está en el `README.md` de esa carpeta. No hace falta `sudo`.

**Sin Python o sin terminal.** Las partes 1, 4 y 5 son iguales. En la 2 y la 3 escribí tu predicción, buscá en la solución la salida de esa misma orden y seguí. Anotá «leído», no «ejecutado».

**Si algo falla:** «No pude leer trabajo/aeroclub.txt» quiere decir que falta `bash preparar.sh` o que estás en otra carpeta. Si el programa nombra una línea de tu archivo, está mal escrita: compará con las de al lado. Si te perdiste, guardá tu archivo con otro nombre y corré `bash preparar.sh`: arma uno nuevo.

## 1. Cuatro intentos en una captura (35 min)

Leé en inglés el §3.5.2, «Reset Generation», del [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html#name-reset-generation), que es corto. Buscá el primero de los tres grupos, el de la conexión que no existe. Contestá con tus palabras, y copiá al lado la frase corta en la que te apoyás:

1. ¿Qué se contesta a un segmento que no es de ninguna conexión? ¿Cuál es la excepción?
2. ¿De dónde sale el número de secuencia del RST si el segmento traía un ACK? ¿Y si no traía?

Ahora la captura. En un astillero, `pizarra` (`172.27.6.14`) le habla a `grua` (`172.27.19.8`), que está en otra red. En el medio hay **un** router. Todos mandan sus paquetes con TTL 64. La captura se tomó en `pizarra`. No es de una red de verdad: la armó `diagnostico.py`, en una forma parecida a la de `tcpdump`.

```text
09:14:02.100200 IP (ttl 64) 172.27.6.14.43110 > 172.27.19.8.6100: Flags [S], seq 1804220117, length 0
09:14:02.100800 IP (ttl 63) 172.27.19.8.6100 > 172.27.6.14.43110: Flags [R.], seq 0, ack 1804220118, length 0
09:14:10.250200 IP (ttl 64) 172.27.6.14.43112 > 172.27.19.8.6200: Flags [S], seq 2290417733, length 0
09:14:10.250400 IP (ttl 64) 172.27.19.8.6200 > 172.27.6.14.43112: Flags [R.], seq 0, ack 2290417734, length 0
09:14:21.400200 IP (ttl 64) 172.27.6.14.43096 > 172.27.19.8.6100: Flags [P.], seq 990314555:990314603, ack 2718840021, length 48
09:14:21.400800 IP (ttl 63) 172.27.19.8.6100 > 172.27.6.14.43096: Flags [R], seq 2718840021, length 0
09:14:30.700200 IP (ttl 64) 172.27.6.14.43114 > 172.27.19.8.6300: Flags [S], seq 3377105020, length 0
09:14:31.700200 IP (ttl 64) 172.27.6.14.43114 > 172.27.19.8.6300: Flags [S], seq 3377105020, length 0
09:14:33.700200 IP (ttl 64) 172.27.6.14.43114 > 172.27.19.8.6300: Flags [S], seq 3377105020, length 0
```

3. Separá los cuatro intentos por su puerto de origen. Para cada uno: qué vio el programa de `pizarra`, y si es una **conexión rechazada**, una **conexión cortada** o **silencio**.
4. Comprobá los números de los tres RST con la regla del punto 2. ¿Por qué el tercero no se parece a los otros dos?
5. Los RST del primero y del segundo siguen la misma cuenta. Buscá en la captura qué los distingue. ¿Qué hace pensar? ¿Quién pudo mandar cada uno?
6. ¿Alcanza **eso** para asegurarlo? Decí en qué punto pondrías otra captura y qué esperás ver ahí en cada intento. Recién entonces corré la orden que muestra la captura tomada en `grua`:

   ```sh
   python3 diagnostico.py intentos redes/astillero.txt grua
   ```

7. Alguien informa: «En `grua` no hay ningún programa en los puertos 6100, 6200 y 6300». Corregí esa frase: qué está probado para cada puerto y qué no.

**Para retomar:** guardá tus siete respuestas.

## 2. El aeroclub, desde afuera (30 min)

Caso ficticio. Un aeroclub tiene cuatro redes unidas por `r1`. Ayer reemplazaron el servidor donde se cargan los planes de vuelo. Desde entonces nadie puede abrir la página `https://planes.aero.test:9443/`. **Hay más de una falla.** No te decimos cuántas.

El plano, con las direcciones que tendría que haber:

| Red | IPv4 | IPv6 | Quién está |
| --- | --- | --- | --- |
| `oficina` | `10.112.4.0/23` | `2001:db8:a1:4::/64` | `despacho`, `.4.30` |
| `hangar` | `10.112.72.0/24` | `2001:db8:a1:72::/64` | `tablero`, `.72.15` |
| `visitas` | `10.112.80.0/24` | `2001:db8:a1:80::/64` | `pasante`, `.80.61` |
| `equipos` | `10.112.40.0/24` | `2001:db8:a1:40::/64` | `planes`, `.26`; `archivo`, `.20`; `nombres`, `.53` |

En IPv6, los tres de `equipos` terminan igual: `::26`, `::20` y `::53`. En cada red, `r1` tiene la que termina en 1.

Y la tabla de lo que tiene que pasar, siempre por IPv4 **y** por IPv6:

| # | Desde | Hacia | Protocolo y puerto |
| --- | --- | --- | --- |
| 1 | `oficina` y `hangar` | `planes` | TCP 9443, con HTTPS |
| 2 | `oficina` | `archivo` | TCP 8200, con HTTP |
| 3 | `oficina`, `hangar` y `visitas` | `nombres` | UDP y TCP 53 |
| — | todo lo demás | | no pasa |

«Desde» es la interfaz por la que entra el pedido, sin importar qué dirección dice el paquete. Los clientes comprueban el certificado y confían solo en la «Autoridad del aeroclub».

1. **Línea de base.** Escribí qué esperás de cada orden y corrélas. No leas todavía `trabajo/aeroclub.txt`.

   ```sh
   R=trabajo/aeroclub.txt
   python3 diagnostico.py pedir $R despacho https://planes.aero.test:9443/
   python3 diagnostico.py pedir $R tablero https://planes.aero.test:9443/
   python3 diagnostico.py pedir $R despacho http://archivo.aero.test:8200/
   ```

   ¿Qué etapas del pedido a `planes` ya pasaron? ¿Qué descarta que ande `archivo`, y qué no descarta?
2. Escribí por lo menos **dos causas** para el mensaje de `despacho`. Que en una de ellas `planes` ni se entere del pedido.
3. Para cada prueba decidí, **antes de correrla**, qué esperás con cada una de tus causas y si las separa:

   | Prueba | Orden |
   | --- | --- |
   | repetir el pedido | la primera de arriba |
   | `ping` a `planes` | `python3 diagnostico.py ping $R despacho 10.112.40.26` |
   | qué dirección da el DNS | `python3 diagnostico.py nombre $R despacho planes.aero.test` |
   | capturar en `planes` mientras se repite | `python3 diagnostico.py capturar $R despacho DIRECCIÓN 9443 planes` |

   En la última, `DIRECCIÓN` es la IPv4 que usó `despacho`.
4. Corré primero las que separan, y después las otras. Compará cada resultado con lo que escribiste. ¿Qué causa queda?

**Para retomar:** guardá tu tabla y el archivo `trabajo/aeroclub.txt` sin cambios.

## 3. Reparar de a una (55 min)

Seguí este ciclo hasta que la red cumpla la tabla. Cada vuelta es un renglón de tu bitácora:

| Qué veo, y desde dónde | Dos causas | Prueba que las separa | Qué espero después del cambio | Qué cambié | Qué salió | Qué descarta |
| --- | --- | --- | --- | --- | --- | --- |

- **Mirá un equipo por vez.** `python3 diagnostico.py mostrar $R planes` muestra solo su configuración. Mostrá uno cuando tu evidencia lo señale, no todos para buscar a ojo.
- **Un cambio por vez,** en `trabajo/aeroclub.txt`, y el mismo pedido desde el mismo equipo. Probá también desde `tablero`: que los dos vean algo distinto es una pista.
- **Si el mensaje no cambia,** averiguá si el pedido llega más lejos antes de deshacer nada. Para eso está `capturar`, con los puntos `r1:oficina`, `r1:hangar`, `r1:equipos` y `planes`.
- **Qué podés cambiar:** direcciones, prefijos y rutas de los equipos, registros de DNS, reglas del router y el certificado de `planes`. En esta red, emitir un certificado es escribir la línea. **Qué no:** los equipos y las redes, las direcciones de `r1`, los puertos y programas de cada equipo, el DNS que usa cada uno, ni las autoridades en las que confía.
- **Cada regla nueva tiene que cumplir una fila,** y no permitir nada más.

Cuando `despacho` y `tablero` abran la página, y no antes:

```sh
bash check.sh
```

El comprobador dice qué fila no se cumple, o por qué interfaz pasa algo de más. No dice dónde está la falla. Tampoco compara cada valor con el plano: un prefijo que no es el de la red puede pasar. Cuando dé bien, compará vos tus cambios con el plano.

Si nombra una fila que para vos anda, preguntate qué variante de ese pedido no probaste: `pedir` acepta `-4` o `-6` al final. Fijate también si `nombre` da alguna dirección que no corresponde.

**Si te trabás más de diez minutos en una vuelta,** abrí la solución de la parte 3 y leé solo la vuelta en la que estás. Anotá qué prueba te faltó.

**Para cerrar, una predicción.** Con todo reparado, guardá una copia del archivo. Después volvé a poner la dirección que daba antes el registro A de `planes`, sin tocar nada más. Predecí qué ve `despacho` con el pedido común, con `-4` y con `-6`. Corré las tres, explicalas y restaurá tu copia.

**Extra, si te queda tiempo.** En una copia, hacé que el certificado sea del `Instalador` **y** para `planes-nuevo.aero.test`. Predecí qué dice `pedir` con `-4`, qué dice después de corregir solo la autoridad, y por qué no avisa las dos cosas juntas.

**Para retomar:** guardá la bitácora y el archivo reparado.

## 4. Seis casos sueltos (35 min)

Todos son ficticios y ninguno necesita el programa. Son unos seis minutos cada uno. Escribí la cuenta o la prueba, no solo la respuesta.

**A. La fotocopiadora.** El camino entre dos oficinas admite paquetes de hasta 1340 bytes. La cabecera de TCP lleva opciones y mide 32. Hay que mandar un archivo de 50.000 bytes. ¿Cuántos bytes de datos entran en cada segmento por IPv4, y cuántos por IPv6? ¿Cuántos segmentos hacen falta en cada caso?

**B. La balanza que a veces es otra cosa.** En la cocina de un hospital, todo está en una sola red. `mesa-1` abre la página de la balanza en `10.150.3.40`. `mesa-2`, con la misma dirección, ve «conexión rechazada». Las dos reciben respuesta al `ping`. En `mesa-1`, `ip neigh` dice que esa dirección es `00:00:5e:00:53:21`. En `mesa-2`, `00:00:5e:00:53:7c`. ¿Qué está pasando? ¿Por qué el `ping` no lo muestra? ¿Qué buscás para repararlo?

**C. El enlace nuevo.** Una editorial manda libros a su imprenta. La ida y vuelta es de 70 ms, no se pierde nada, y el receptor nunca deja tener más de 64 segmentos de 1460 bytes en viaje. Cambian el enlace de 20 a 100 Mbit/s y tarda lo mismo. Calculá la velocidad máxima que permite esa ventana. ¿Cuántos segmentos en viaje harían falta para llenar el enlace nuevo? Un byte son 8 bits, y un Mbit son 1.000.000 de bits.

**D. El DNS se muda a las 15:00.** El servidor DHCP presta por 8 horas y entrega también la dirección del DNS. A las 15:00 el DNS cambia de dirección, se corrige el dato en el DHCP y se apaga el viejo en el acto. Los equipos renuevan a la mitad del préstamo y quedan encendidos. `pc-a` recibió su dirección a las 09:00; `pc-b`, a las 13:30; `pc-c` se enciende a las 15:20. ¿Entre qué horas queda cada uno sin nombres? ¿Hasta qué hora habría que haber dejado encendido el viejo para que no le pasara a nadie?

**E. Por un lado sí, por el otro no.** Un taller publica su agenda en TCP 8443. Desde internet abre por IPv6. Por IPv4, a la dirección pública `203.0.113.30`, da «conexión rechazada». Una captura en la interfaz de afuera del router muestra entrar el SYN y salir el RST. En la de adentro no se ve nada. El filtro acepta en `forward` lo que entra por afuera hacia el servidor, `10.150.9.20` y su dirección IPv6, en TCP 8443. En `input` no hay filtro. ¿Qué falta, y por qué IPv6 no lo necesita? ¿Serviría ampliar la regla de `forward`?

**F. Una captura sin claves.** En una red tuya, con permiso, capturás una conexión de TLS 1.3 sin ECH. No tenés las claves. Se lee el destino, `198.51.100.60`, puerto 443; el nombre `resultados.laboratorio.test` en el primer mensaje del cliente, y unos 2 MB que van del servidor al cliente. ¿Cuáles de estas frases podés sostener? **1)** El cliente quiso hablar con `resultados.laboratorio.test`. **2)** Descargó un análisis. **3)** El servidor contestó `200`. **4)** Recibió alrededor de 2 MB. **5)** El certificado del servidor es válido. Para cada una que no, decí dónde lo averiguarías.

**Para retomar:** guardá las seis respuestas.

## 5. Qué te falta repasar (10 min)

Abrí la solución y corregí las partes 1 a 4. Después hacé una lista con **como mucho tres** renglones, los que más te costaron:

| Qué no me salió, o me salió sin saber por qué | Clase a la que vuelvo | Qué ejercicio rehago | Sé que salió si… |
| --- | --- | --- | --- |

Acertar sin poder explicarlo también va en la lista. Guardala para la entrega.

**Fuentes:** el §3.5.2 de [RFC 9293](https://www.rfc-editor.org/rfc/rfc9293.html), que solo se enlaza. Las repeticiones del cuarto intento siguen la espera inicial y la duplicación del [RFC 6298](https://www.rfc-editor.org/rfc/rfc6298.html); un Linux actual puede repetir en otros momentos. La red, la captura y los seis casos son propios.
