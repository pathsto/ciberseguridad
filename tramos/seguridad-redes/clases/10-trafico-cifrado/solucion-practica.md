# Una resolución de referencia

Tus frases pueden ser otras. Lo que tiene que coincidir es la categoría, que la línea alcance y que el dato que falta pueda cambiar la respuesta.

## 1. Qué oculta ECH y qué hay en los registros

- **El dato que quedaba a la vista.** El nombre del sitio en el primer mensaje: «perhaps the most sensitive information left unencrypted in TLS 1.3».
- **Lo que se sigue sabiendo.** Con qué proveedor se conecta: «reveals that a client is connecting to a particular service provider, but does not reveal which server from the anonymity set terminates the connection».
- **Los otros dos caminos.** «plaintext client DNS queries or visible server IP addresses»: una consulta de DNS sin cifrar o la dirección, si ahí hay un solo sitio.

Las cuatro conexiones:

| Conexión | Líneas |
| --- | --- |
| `planos` | `D01` `F01` `F02` `T01` |
| `mostrador` | `F03` `F04` `T02` |
| `taller` | `F05` `F06` `X01` y, desde el proxy, `D02` `F07` `F08` `T03` |
| `oficina` | `D03` `E01` `F09` `F10` `T04` `E02` |

**Lo raro.** A `mostrador` le falta la consulta de DNS. Pudo preguntar con DNS cifrado a otro servidor, tener la respuesta guardada desde antes de las 14:00 o traer la dirección escrita. `taller` tiene cuatro flujos porque hay un proxy: dos del equipo con el proxy y dos del proxy con el sitio.

**Lo que esto no demuestra:** que `F07` lleve exactamente lo que `taller` mandó por `F05`. El nombre, la hora y los tamaños lo hacen muy razonable, y ningún registro lo dice.

## 2. Las doce afirmaciones

Quedan cinco probadas, cuatro compatibles y tres sin evidencia.

| N.º | Categoría | Líneas | Qué dato falta |
| --- | --- | --- | --- |
| 1 | probada | `T02` | |
| 2 | compatible | `F01` | Qué mandó: el registro del programa de `planos` o el del servidor |
| 3 | compatible | `X01` | Quién estaba en el equipo a esa hora |
| 4 | probada | `E02` | |
| 5 | sin evidencia | | Qué contenía lo que se mandó |
| 6 | probada | `X01` | |
| 7 | compatible | `T02` | El nombre que va en la parte cifrada, o el que pidió el programa |
| 8 | sin evidencia | | El sitio que se pidió |
| 9 | probada | `F01` | |
| 10 | sin evidencia | | La ruta: el historial de ese equipo o el registro del sitio |
| 11 | probada | `D03` | |
| 12 | compatible | `F09` `E02` | Qué más mandó `oficina` por esa conexión |

Por qué, y qué otra lectura admiten:

- **1.** `T02` dice que la conexión cifrada quedó armada. `F03` y `F04` también alcanzan: miles de paquetes en los dos sentidos.
- **2.** Salieron más de 4 MB hacia una dirección que `T01` une con `moldes.example`. También pudo ser un formulario con fotos, una sincronización de muchos cambios chicos o una videollamada. `T01` sola no alcanza: habla del nombre, no de una subida.
- **3.** `X01` trae la cuenta `eusebio`. Pudo usarla otra persona, si quedó abierta o si alguien más sabe la clave, o un programa sin nadie delante.
- **4.** `E02` nombra el archivo, el destino y la respuesta 201 del servidor, que quiere decir «creado». `E01` no alcanza: dice que empezó. `F09` tampoco: tiene el tamaño justo y no tiene el nombre.
- **5.** «Datos de clientes» no sale de ninguna línea. Que nada lo niegue no lo pone en compatible.
- **6.** `X01` junta equipo, nombre y puerto. `T03` trae el nombre, pero su origen es el proxy.
- **7.** `T02` muestra `portada.example` y ECH. Puede ser el nombre público de un proveedor, con otro sitio adentro. También puede ser el sitio, si la extensión era GREASE.
- **8.** No hay una línea que hable de apuestas. Que el nombre esté tapado es un motivo para no saber, no una pista de qué hay debajo.
- **9.** `F01`: 4.262.310 bytes. `F02` es la vuelta.
- **10.** Al proxy le llega `repuestos.example:443`. La ruta viaja cifrada.
- **11.** `D03`, tal cual.
- **12.** `F09` lleva 2.345.500 bytes de datos, si se restan las cabeceras de IP y TCP, y el archivo pesa 2.340.112. La diferencia, 5.388 bytes, se explica con lo que agregan TLS y el pedido. También entra ahí un archivo chico.

La segunda del caso para completar, la lista de precios de `gases.example`, queda sin evidencia por lo mismo que la 10.

## 3. Comprobar y corregir

Las que más se corrigen:

- **5 u 8 como compatibles.** Se contestó «¿puede ser?» en lugar de «¿qué línea apunta a eso?».
- **3 como probada.** La línea dice `eusebio`, y la frase habla de una persona.
- **7 como probada.** El nombre está a la vista, y la frase dice «usó» y «ningún otro».

La palabra que pide de más suele ser un verbo, como «subió», «usó» o «abrió», o un «ningún otro».

## 4. Una ronda con otros registros

La ronda 3:

| N.º | Categoría | Líneas | Qué dato falta |
| --- | --- | --- | --- |
| R1 | probada | `T103` | |
| R2 | compatible | `F107` | Qué mandó: el registro del programa que usa `deposito` |
| R3 | compatible | `F101` `X101` | Qué mandó: el registro del programa que usa `barniz` |
| R4 | sin evidencia | | La ruta: el historial de `barniz` o el registro del sitio |
| R5 | probada | `E102` | |
| R6 | probada | `T102` | |

- `embalaje` tiene registro propio y `deposito` y `barniz` no. Por eso «subió un archivo» está probada para el primero y es compatible para los otros dos.
- En `embalaje`, TLS muestra `entrada.example` y el programa de copias anotó `envios.example`. No se contradicen: el primero es el nombre de afuera, y el segundo, el que pidió el programa.
- Una línea que volvería probada a R2: `E103 … deposito copiador copias subida-terminada archivo=pedido-31.pdf bytes=2310000 destino=botoneras.example respuesta=201`. Está inventada para mostrar qué campos hacen falta; no se agrega a los registros.

Si te tocó otra ronda, `check.sh` la revisa entera, salvo el dato que falta.

## 5. Elegir qué registro sumar

| | La contestan | La que junta menos |
| --- | --- | --- |
| **P1** | a y d | **a**: un programa, un equipo. Sacaría la carpeta completa si trae nombres de clientes |
| **P2** | b, c y d | **b**: el nombre de destino, sin la página ni la cuenta. También vale no juntar nada: mirá más abajo |
| **P3** | e | **e**: una prueba con ese archivo |

- `f` no contesta ninguna: guarda más de lo mismo, cifrado.
- `c` no contesta P1: un historial dice qué páginas se abrieron, no qué archivos mandó un programa.
- El plazo y quién lee son tuyos. Un ejemplo: 30 días, porque los reclamos por moldes llegan en la semana, y lo lee quien coordina el taller cuando hay un reclamo.

La comparación para P1:

| | a. Registro de subidas | d. Descifrar en el medio |
| --- | --- | --- |
| Qué contesta | Qué archivo, cuándo, a dónde y si el servidor lo aceptó | Lo mismo, si alguien reconstruye el archivo desde el contenido |
| Qué junta de más | Casi nada | Contraseñas, mensajes y páginas de todos |
| Qué cambia en los equipos | La configuración de un programa | Todos pasan a confiar en una autoridad propia |
| Qué sigue sin contestar | Lo que se mande con otro programa | Quién estaba en el teclado |

**P3 no se contesta descifrando.** Ver pasar la copia no dice si después se puede abrir. **P2 puede quedar sin contestar**, y está bien: si nadie tiene un problema que resolver, saber a qué sitios entra `mostrador` es curiosidad. Si se decide mirar, las personas que usan ese equipo lo tienen que saber antes.

## 6. El taller de marionetas

1. **Probada**, con T1.
2. **Refutada**, con E2: el programa anotó que la subida falló, y no hay otra conexión en ese rato.
3. **Compatible**, con E1. Falta quién estaba en el equipo: la cuenta de Inés quedó abierta 22 segundos antes, y pudo seguir otra persona.
4. **Probada**, con E2, que nombra el archivo y el destino.
5. **Sin evidencia.** Ninguna línea habla de para qué se entró. Falta preguntarle a quien lo usaba.
6. **Refutada**, con F1: `hilos` mandó 9.800 bytes en toda la media hora.
7. **Compatible**, con F3 y E2. Es la explicación más simple, y falta que el programa diga cuántos bytes de ese archivo mandó: por la misma conexión pudieron salir también otros.

**T2 y E2 no se contradicen.** Con ECH, el sensor lee el nombre de afuera, `acceso.example`. El programa anota el sitio que pidió, `archivo-obras.example`.

**La pregunta que importa** es si la obra está a salvo. Se contesta mirando en `archivo-obras.example` si el archivo está entero y volviendo a subirlo si no. Descifrar habría mostrado pedazos de un video, no si quedó guardado.

**En lugar del punto 5:** «A las 20:10, desde `hilos`, se pidió `bocetos.example` y se recibieron 61.200 bytes. No sabemos qué se miró ni para qué».

## Lo que quedó pendiente en la tercera lectura

La afirmación para decidir es «el cliente recibió el boceto», o al menos «el servicio lo entregó». La contesta el registro de ese envío en el servicio de envíos, que dice si se entregó y cuándo. El flujo solo muestra que salieron 2 MB. A la jefa: descifrar todo mostraría el boceto saliendo, que ya se da por bueno, y no si llegó. Además juntaría lo privado de todos. Para la próxima alcanza con pedirle al servicio un aviso de entrega.
