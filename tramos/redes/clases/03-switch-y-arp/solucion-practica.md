# Una resolución de referencia

Las tramas y las tablas se calcularon con `red.py`. **El laboratorio de la parte 4 no se corrió en una máquina virtual:** lo que dice de Linux sale de la documentación. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. Las reglas en la fuente

**La tabla ahorra, no hace falta para llegar.** Lo que el switch no conoce sale por todos los puertos menos el de entrada, así que al destino le llega igual. Con la tabla siempre vacía, todas las tramas irían a todos los cables: se gasta capacidad en equipos que las descartan, y cualquiera puede capturarlas.

**Quien escucha una pregunta de ARP:** si ya tenía a quien pregunta, renueva la entrada; si es el buscado, la agrega aunque no la tuviera, y contesta; si no es ninguna de las dos cosas, no guarda nada.

**Si aprendiera del destino:** `edicion` → `impresora` entra por el 1, y el switch anotaría a `impresora` en el 1. Es falso: por el 1 entró la trama, no está la impresora. Cuando busca el destino, lo encuentra en el mismo puerto por el que entró, y por la regla chica no manda la trama a ningún lado. Con `notebook` → `impresora` pasa lo mismo: la anota en el 3, encima de lo anterior, y tampoco la manda. No llega ninguna de las dos. Si supusiste que primero decide y después aprende, la primera sale por todos los demás puertos y la segunda, solo por el 1, donde se pierde: también vale, si dijiste el orden.

En `red.py` aprende la línea `self.tabla[origen.nombre] = …`, decide `self.conocido(destino)` y la regla chica es `if sale == entra`. En `recibir_arp`, `es_para_el` es el segundo caso y `self.vecino(…)`, el primero.

## 2. Diez tramas y un switch

| | Aprende | Busca el destino | Sale por | ¿Le llega? |
| --- | --- | --- | --- | --- |
| 1 | `edicion` en el 1 | No está | 2 3 4 5 | Sí |
| 2 | `impresora` en el 2 | En el 1 | 1 | Sí |
| 3 | `edicion`, renueva | En el 2 | 2 | Sí |
| 4 | `notebook` en el 3 | Broadcast | 1 2 4 5 | A todos |
| 5 | `router` en el 4 | En el 3 | 3 | Sí |
| 6 | `edicion`, renueva | En el 3, **viejo** | 3 | **No** |
| 7 | `notebook` pasa al 5 | En el 4 | 4 | Sí |
| 8 | `edicion`, renueva | En el 5 | 5 | Sí |
| 9 | `router` en el 4 | Venció | 1 2 3 5 | Sí |
| 10 | `impresora` en el 2 | En el 4 | 4 | Sí |

Las que más confunden: la 5 sale por un solo puerto porque el broadcast de la 4 enseñó dónde estaba `notebook`; y la 6 se pierde aunque la tabla «tiene» el dato.

**Sin la trama 2** cambia solo la 3: `impresora` nunca habló, así que sale por 2 3 4 5. La 9 no cambia, porque a esa altura la entrada ya estaba vencida.

**Con la tabla vacía antes de la 6**, sale por 2 3 4 5 y llega, porque `notebook` está en el 5. La 7 también cambia: el switch olvidó a `router`, y sale por 1 2 3 4. Una entrada que falta cuesta tramas de más; una vieja cuesta la entrega.

La ronda es distinta cada vez. Si una dice «revisala», buscá hacia atrás la última trama que **mandó** el destino: por qué puerto entró, hace cuánto y si en el medio se vació la tabla. Si dice «no se entiende», escribí solo los números.

## 3. Antes del paquete, una pregunta

Son 13 tramas:

| | Quién → Ethernet de destino | Qué lleva | IP de destino | Sale por |
| --- | --- | --- | --- | --- |
| a1 | `edicion` → broadcast | ARP: ¿quién tiene `192.168.30.30`? | | 2 3 4 5 |
| a2 | `impresora` → `edicion` | ARP: soy yo | | 1 |
| a3 | `edicion` → `impresora` | Paquete IP | `192.168.30.30` | 2 |
| a4 | `impresora` → `edicion` | Paquete IP | `192.168.30.20` | 1 |
| b1 | `edicion` → broadcast | ARP: ¿quién tiene `192.168.30.1`? | | 2 3 4 5 |
| b2 | `router` → `edicion` | ARP: soy yo | | 1 |
| b3 | `edicion` → `router` | Paquete IP | **`198.51.100.7`** | 4 |
| b4 | `router` → `edicion` | Paquete IP | `192.168.30.20` | 1 |
| c1 | `notebook` → broadcast | ARP: ¿quién tiene `192.168.30.20`? | | 1 2 4 5 |
| c2 | `edicion` → `notebook` | ARP: soy yo | | 3 |
| c3 | `notebook` → `edicion` | Paquete IP | `192.168.30.20` | 1 |
| c4 | `edicion` → `notebook` | Paquete IP | `192.168.30.40` | 3 |
| d1 | `edicion` → broadcast | ARP: ¿quién tiene `192.168.30.99`? | | 2 3 4 5 |

En a4 y b4 nadie pregunta: `impresora` y `router` guardaron a `edicion` cuando recibieron su pregunta. En d no sale ningún paquete. En b4 el paquete viene de `198.51.100.7` y la trama, de `router`: es b3 al revés.

**Tablas al final.** Switch: `edicion` 1, `impresora` 2, `notebook` 3, `router` 4. Vecinos de `edicion`: los otros tres. De `impresora`, de `router` y de `notebook`: solo `edicion`.

**En `notebook` se ven** a1, b1, las cuatro de c y d1. De a y de b, solo la pregunta.

**Por qué `notebook` preguntó en c:** escuchó las preguntas de `edicion`, pero no eran para ella y no tenía una entrada que actualizar. No guardó nada.

**Las preguntas por `.30` y por `.99` se ven igual.** En esa captura no hay ninguna diferencia, y una tuvo respuesta. No ver la respuesta no prueba que falte. El programa pregunta una sola vez: en una red con Linux, la pregunta que nadie contesta se repite, y eso sí es un indicio.

## 4. Borrar una tabla y no la otra

| Qué se vacía | Primera trama del pedido | Qué ve `notebook` |
| --- | --- | --- |
| Nada, tablas nuevas | Pregunta de ARP | La pregunta |
| El switch | El paquete, para `impresora` | **El paquete**, ninguna pregunta |
| Los vecinos de `edicion` | Pregunta de ARP | **La pregunta**, ningún paquete |

Si `notebook` ve el paquete ajeno y ninguna pregunta, faltaba la entrada del switch, y `edicion` tenía la suya. Si ve la pregunta, faltaba la de `edicion`. De la del switch no dice nada: podía estar completa o vacía, como con `esperar 1000`. En ninguno de los dos casos ve la respuesta.

- **Antes de que nadie hable**, la tabla del switch tendría que estar vacía. El script apaga IPv6 en los namespaces para eso. Si aparece alguna entrada, alguien mandó una trama: miralo en una captura.
- **Hacia otra red**, el pedido lleva la dirección Ethernet de `router`, `00:00:5e:00:53:01`, y la IP `198.51.100.7`.
- **El ausente.** La documentación dice que Linux pregunta hasta tres veces por broadcast, con un segundo entre una y otra. Mientras espera, la entrada figura como `INCOMPLETE`; cuando se rinde, como `FAILED`. Según cuándo mires, vale cualquiera de las dos.
- **Al borrar,** `diff` no tendría que mostrar nada. Si aparece una diferencia, fijate si es de algo que cambió por su cuenta en la máquina.

**Sin máquina virtual.** Con `esperar 200` vence solo la del switch: el pedido empieza con el paquete, que sale por 2 3 4, como al vaciar el switch. Con `esperar 1000` vencen las dos y todo empieza de nuevo, con la pregunta. Para `edicion`, una IP que nadie usa y un equipo apagado se ven igual: pregunta y silencio.

Tres cosas que el programa no puede mostrar: las preguntas repetidas y cuánto se espera; la confirmación de una entrada dudosa, dirigida a un solo equipo; y todo lo que los sistemas mandan por su cuenta, que en una red real le enseña al switch sin que nadie lo pida.

## 5. El informe de la óptica

**Punto por punto.**

1. **La primera mitad está bien y la segunda, no.** `mostrador` preguntó. Que `respaldo` no viera una respuesta no quiere decir nada: iría solo a `mostrador`. Y hay evidencia de que la tuvo: a los 420 segundos le manda un paquete a la dirección Ethernet del taller, sin volver a preguntar. Ya la conocía.
2. **El dato es cierto y la conclusión, no.** El switch no tenía al taller en su tabla, y entonces manda por todos los puertos. Lo más probable es que la entrada haya vencido en esos siete minutos. Es lo que tiene que hacer.
3. **No se sigue.** Nadie contestó, o al menos `respaldo` no podría haberlo visto. Pero esa pregunta no dice nada del servidor: es un broadcast que no sale del switch, y el servidor está en otro local. Encendido o apagado, no podía escucharla.
4. **La primera frase es un dato. Lo demás, no.** `respaldo` llegó al servidor. Nada muestra que lo hayan encendido en el medio, y el informe da por terminado un problema que sigue.

**La línea que muestra la falla** es la de los 430 segundos: `¿quién tiene 10.80.1.7?`. Esa IP está en otra red. `mostrador` tendría que haber preguntado por `10.60.5.1`, como hizo `respaldo` diez segundos después para llegar al mismo servidor. Si pregunta por el destino, es porque cree que está en su propia red.

**Qué revisar.** El prefijo de `mostrador`, con `ip addr`. Espero uno más corto que `/24`: para que `10.60` y `10.80` sean la misma red tiene que ser `/9` o menos, por ejemplo `/8`. Lo cambiaría por `/24`, que es lo que dice el plano. También puede haber una ruta de más que diga que `10.80.1.7` está conectado directo: `ip route` lo muestra. Vale como respuesta, si decís cómo distinguirlas.

Agregarle a `mostrador` una ruta hacia `10.80.1.0/24` por el router haría andar las recetas, y dejaría mal todo lo demás que empiece con 10. Reiniciar el switch o encender el servidor no arregla nada.

**Después del arreglo**, desde `respaldo`: una pregunta de `mostrador` por `10.60.5.1`, si no lo tenía en su tabla, y nada más. La respuesta del router, el pedido y las recetas no se ven desde ahí. Que no aparezcan no es una mala señal: hay que comprobarlo en `mostrador`.

**Qué me haría cambiar de idea.** Que `mostrador` tuviera `/24` y ninguna ruta de más. O que, con el prefijo corregido, volviera a preguntar por `10.80.1.7`.

**Lo que no se puede saber.** Qué contestó el taller, si el servidor estaba encendido a los 430 segundos y si hay otra falla después del router. La captura muestra un solo cable.

En `redes/optica.txt`, el prefijo es `/8`. Con `/24` en la copia, la pregunta de los 430 segundos pasa a ser por `10.60.5.1` y el pedido sale hacia `router`.

> **Fuente:** las reglas, de los §§3.2.1 y 3.3.6 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/ethernet.html), de Larry Peterson y Bruce Davie. Cuántas veces pregunta Linux y los estados de una entrada, de [arp(7)](https://man7.org/linux/man-pages/man7/arp.7.html) e [ip-neighbour(8)](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html). Todo eso solo se enlaza. El resto es propio.
