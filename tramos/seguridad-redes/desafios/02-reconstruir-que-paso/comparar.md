Va en el mismo orden que la consigna: podés leer una parte y corregir antes de pasar a la siguiente. Si usás un asistente, también sirve para revisar lo que te conteste.

## 1. Las horas

El mismo hecho, visto desde dos lados:

| Hecho | En `dentro`, UTC | En `fotos` | Diferencia |
| --- | --- | --- | --- |
| Abre 10.92.1.12:49210 | F1, 00:40:00 | H1, 21:36:20 | 3 h 3 min 40 s |
| Abre 10.92.1.12:49731 | F5, 02:15:30 | H7, 23:11:50 | 3 h 3 min 40 s |

También sirven los cierres: F1 con H2 y F5 con H8. Tres horas son de la zona horaria. Los otros **3 minutos y 40 segundos** son del reloj, que atrasa. Los dos pares están uno antes y otro después de las lecturas y dan lo mismo: en el medio el atraso no cambió de una manera que se note.

| Qué pasó | En `fotos` | En UTC |
| --- | --- | --- |
| Conexión desde `puente` (H3) | 22:02:10 | 01:05:50 |
| Primera lectura (H4) | 22:03:00 | 01:06:40 |
| Última lectura (H5) | 22:22:20 | 01:26:00 |

**`10.92.1.63`.** Las 01:33:01 UTC son las 22:33:01 del 8 de junio en la estación. A esa hora el préstamo era de `estacion-meteo`, desde las 22:20 (P3). El de `impresora` había terminado a las 22:05 (P2).

## 2. La línea de tiempo

| UTC, 9 de junio | Qué pasó | Renglón |
| --- | --- | --- |
| 00:55:20 | `gabinete` abre SSH con `puente`, con la clave `nora` | F2, S1 |
| 01:02:05 | Saludo del túnel con el peer `dario` | T3 |
| 01:03:12 | Desde `10.92.9.3` se abre SSH con `puente`, con la clave `dario` | F4, S2 |
| 01:05:50 | `puente` se conecta con `fotos` | H3 |
| 01:06:40 | Primera lectura | H4 |
| 01:26:00 | Última lectura: 412 archivos, 88 MB | H5 |
| 01:27:50 | Se cierra la conexión con `fotos` | H6 |
| 01:28:40 | Se cierra la sesión de `nora` | F2, S3 |
| 01:29:50 | Se cierra la sesión de `dario` | F4, S4 |
| 01:30:00 | `dentro` se detiene | G2 |
| 01:33:01 | `10.92.1.63` pregunta por `deposito.nubeblanca.example` | N2 |
| 01:33:05 a 01:36:40 | Suben 91,7 MB a `203.0.113.97` | A2 |
| 01:41:00 | `dentro` vuelve a mirar | G3 |

Un segundo de diferencia entre F4 y S2, o entre F2 y S1, no importa.

**El objetivo 1 queda en «logrado»** si la corrección es de 3 h 3 min 40 s y sale de dos pares, si las tres horas de `fotos` y el equipo de `10.92.1.63` coinciden y si los ocho pasos que pide la consigna están en orden, con su renglón.

## 3. Las once afirmaciones

| | Categoría | Renglón o dato que falta |
| --- | --- | --- |
| 1 | probada | S2. Se ve también en F4 |
| 2 | no alcanza | Quién estaba en esa computadora. S2 dice qué clave se usó |
| 3 | refutada | H4, corregida: 01:06:40. La sesión es de las 01:03:13, S2 |
| 4 | no alcanza | Qué redirecciones pidió cada sesión. S no las anota |
| 5 | refutada | H3 |
| 6 | refutada | P3 |
| 7 | probada | N1 |
| 8 | probada | A2 |
| 9 | no alcanza | Qué equipo abrió A2: la tabla de direcciones cambiadas de `r1`, o `dentro` funcionando |
| 10 | no alcanza | Qué se subió: el registro del programa que lo hizo o el del sitio |
| 11 | no alcanza | El sitio que se pidió en la parte cifrada |

Las que más se discuten:

- **3.** Si sumás solo tres horas, la conexión da 01:02:10 y parece anterior a la sesión. Con los minutos del reloj, es posterior.
- **4.** Todo apunta ahí: `puente` leyó las fotos mientras la sesión estaba abierta, y por ella bajaron 91 MB. Pero lo de adentro va cifrado, `nora` también tenía una sesión abierta y un programa de `puente` pudo hacer la lectura. Es muy probable, y ningún renglón lo muestra.
- **5.** `puente` y `fotos` están en la misma subred. Que `dentro` no lo haya visto no contradice a H3.
- **9.** N2 muestra que `estacion-meteo` tenía la dirección cuatro segundos antes. `gabinete` también la tenía, desde las 00:50:30 y por dos horas (N1), `puente` pudo conocerla de otra manera y `dentro` estaba detenido. `afuera` ve a todos como `198.51.100.20`.
- **10.** El tamaño se parece al de las fotos. Un tamaño parecido no dice qué hay adentro.
- **11.** A1 muestra ese nombre y ECH. Puede ser el nombre de afuera de un proveedor, con otro sitio adentro. No hay consulta de nombres que ayude.

También valen otros renglones que muestren lo mismo: H3 con la hora corregida en la 3, H4 o H5 en la 5 y P2 en la 6.

**El objetivo 2 queda en «logrado»** si las once coinciden, si cada probada o refutada tiene un renglón que la decide y si cada «no alcanza» tiene un dato que la decidiría.

## 4. Lo que no se vio, y qué se cuenta

- **`dentro`** está en `r1`, y lo que va de `puente` a `fotos` no pasa por ahí: son dos equipos de la misma subred. Además estuvo detenido de 01:30:00 a 01:41:00. Que diga cero paquetes perdidos habla solo del rato en que miraba.
- **`afuera`** no puede decir qué equipo de la estación abrió una conexión: ve la dirección de `r1`.

**Un párrafo,** entre muchos posibles:

> El miércoles 9, entre las 01:06 y las 01:26 UTC, el servidor `puente` leyó 412 fotos. En ese rato había dos sesiones abiertas en `puente`: una con la clave de Dario y otra con la de Nora. No sabemos cuál pidió las fotos, aunque por la primera bajó una cantidad parecida. Tampoco sabemos quién usaba la clave de Dario. A las 01:33 alguien de la estación subió 91 MB a un sitio de internet, y no sabemos qué equipo fue, porque el sensor de adentro se estaba reiniciando, ni qué subió. Lo primero es suspender la clave de Dario en `puente`, que se deshace volviendo a poner la línea, y guardar una copia de todos los registros. Después, hablar con Dario y con Nora y mirar `estacion-meteo` sin borrarle nada.

**El objetivo 3 queda en «logrado»** si nombraste los tres puntos ciegos, si tu párrafo dice algo probado y algo que no se sabe, si no acusa a nadie ni da por hecho que las fotos se subieron a internet, y si lo primero se puede deshacer y no borra registros. Suspender una clave, cortar un acceso o apartar un equipo de la red sin apagarlo valen. Apagarlo no: pierde lo que tiene en memoria.

## 5. El acceso

Una línea que cumple:

```text
restrict,port-forwarding,permitopen="10.92.2.10:8443",command="/usr/bin/false" ssh-ed25519 AAAAC3...dar1o dario
```

- **Tiene que andar,** con la clave de `dario`: `ssh -i clave-dario -N -L 127.0.0.1:18443:10.92.2.10:8443 visitas@10.92.2.5`, y abrir `https://127.0.0.1:18443`.
- **Tiene que fallar,** con la misma clave: lo mismo hacia `10.92.2.11:445`. `ssh` se conecta igual; el rechazo aparece al usar el puerto. También vale pedir una terminal o ejecutar una orden.

| Otra línea | Qué pasa |
| --- | --- |
| `permitopen="10.92.2.10:8443",command="/usr/bin/false"` | Cumple. Sin `restrict`, la redirección ya está abierta, y `permitopen` limita a dónde |
| La misma línea con `permitopen="mediciones:8443"` | Cumple si tu prueba también usa ese nombre: compara el texto tal cual |
| `restrict,permitopen=…,command=…` | No sirve: `restrict` cierra la redirección y nadie la vuelve a abrir |
| `port-forwarding,restrict,permitopen=…,command=…` | Tampoco: se leen en orden, y `restrict` va después |
| `restrict,port-forwarding,command=…` | Redirige a cualquier lado, como hoy |
| `restrict,port-forwarding,permitopen=…` | Redirige bien, y deja ejecutar programas en `puente` |

Queda algo abierto: con `-R` se le puede pedir a `puente` que escuche en un puerto. Se cierra con `AllowTcpForwarding local` en la configuración del servidor. No hace falta para cumplir.

**Por qué una regla en `r1` no alcanza:** la conexión con `fotos` la abre `puente`, y no pasa por `r1`. Lo que `r1` ve es SSH hacia `puente`, que está permitido.

**Un registro nuevo,** por ejemplo:

- para la 4: que `puente` anote cada redirección que se pide, con la clave, la hora y el destino. 30 días, lo lee Nora. No junta el contenido ni lo que hace nadie en su computadora;
- para la 9: que `r1` anote qué equipo usó cada puerto al salir a internet. 30 días, lo lee Nora. No junta los sitios por su nombre ni el contenido.

Descifrar todo o guardar cada paquete junta lo de todas las personas y no hace falta para ninguna de las dos.

**El objetivo 4 queda en «logrado»** si tu línea deja solo esa redirección y ningún programa, si las dos pruebas usan la clave de `dario`, si dijiste por qué no alcanza una regla en `r1` y si el registro contesta la 4 o la 9, con qué guarda, cuántos días, quién lo lee y qué no junta. El plazo y la persona los elegís vos.

## 6. Cómo seguir

- **Los cuatro objetivos en «logrado»:** el desafío está cumplido. Guardá tu trabajo.
- **Alguno en «todavía no»:** corregí y repetí la parte que corresponde. Si necesitaste copiar la solución, cerrala y escribila de nuevo otro día, sin mirar.
- **Si un asistente te dijo otra cosa,** buscá el renglón en `registros.txt`. Vale lo que está ahí.

**Lo que esto no demuestra:** que la línea de SSH ande en tu servidor. Se escribió con el manual y con el ensayo de la clase 6, que probó una línea con las mismas opciones. Esta no se corrió.

> **Fuente:** el caso y los registros son propios. Qué hacen `restrict`, `port-forwarding`, `permitopen` y `command`, de [sshd(8)](https://manpages.debian.org/trixie/openssh-server/sshd.8.en.html); `AllowTcpForwarding`, de [sshd_config(5)](https://manpages.debian.org/trixie/openssh-server/sshd_config.5.en.html). Los dos están en inglés y solo se enlazan.
