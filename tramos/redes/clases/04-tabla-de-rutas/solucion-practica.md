# Una resolución de referencia

Los recorridos y las filas elegidas se calcularon con `rutas.py`. **El laboratorio de la parte 4 no se corrió en una máquina virtual:** lo que dice de Linux sale de la documentación. Si tu salida dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. La regla en la fuente

La regla: entre las filas que incluyen al destino, se usa la de prefijo más largo. En el ejemplo del libro, `171.69.10.5` entra en las dos filas y usa la de 24 bits; `171.69.20.5` entra solo en la de 16.

El bucle entrega en la primera coincidencia. Con la fila de 16 bits antes que la de 24, `171.69.10.5` saldría por la de 16: no coincide con la regla del final. En la tabla 12 no se nota, porque ahí ningún destino entra en dos filas. Hay dos arreglos válidos: recorrer todas las filas y quedarse con la más larga de las que coinciden, u ordenarlas antes de más larga a más corta y cortar en la primera.

En `rutas.py`, `cubren` marca y `max(..., key=lambda fila: fila[0].prefixlen)` elige. Si no se marcó ninguna, devuelve `None`: no hay ruta.

## 2. Elegir la fila

| Destino | Filas que lo incluyen | Se usa | Siguiente salto |
| --- | --- | --- | --- |
| `172.16.0.77` | `/0`, `/16`, `172.16.0.0/24` | `172.16.0.0/24` | directo |
| `172.16.41.5` | `/0`, `/16`, `/22` | `172.16.40.0/22` | `10.20.0.6` |
| `172.16.42.10` | `/0`, `/16`, `/22`, `172.16.42.0/24` | `172.16.42.0/24` | `10.20.0.2` |
| `172.16.42.100` | `/0`, `/16`, `/22`, `172.16.42.0/24`, `/26` | `172.16.42.64/26` | `172.16.0.9` |
| `172.16.42.130` | `/0`, `/16`, `/22`, `172.16.42.0/24` | `172.16.42.0/24` | `10.20.0.2` |
| `172.16.44.1` | `/0`, `/16` | `172.16.0.0/16` | `10.20.0.2` |
| `172.17.0.1` | `/0` | `0.0.0.0/0` | `172.16.0.254` |
| `10.20.0.6` | `/0`, `10.20.0.4/30` | `10.20.0.4/30` | directo |

Los dos que más confunden: `172.16.42.130` no entra en la `/26`, que va de `.64` a `.127`, y `172.16.44.1` no entra en la `/22`, que termina en 43.

**Sin `172.16.42.0/24`:** cambian `172.16.42.10` y `172.16.42.130`, que pasan a la `/22` y salen por `10.20.0.6`. `172.16.42.100` sigue igual, porque su fila es más larga. **Sin la ruta por defecto:** cambia solo `172.17.0.1`, que se queda sin ruta. Las demás ya tenían una fila más larga.

La ronda es distinta cada vez. Si `check.sh` dice «revisala», muestra cuántas filas incluyen a esa dirección: si marcaste menos, el error está en el primer paso. Si dice «no se entiende», falta escribir el prefijo completo.

## 3. Tres silencios iguales

| | Ida | Vuelta | Se corta en |
| --- | --- | --- | --- |
| A | Llega | plotter usa `/0` hacia r2; r2 no tiene fila para `192.168.10.20` | r2, en la vuelta |
| B | caja usa `/0` hacia r1; r1 no tiene fila para `192.168.20.30` | No hay respuesta que mandar. Si la ida se arreglara, llegaría | r1, en la ida |
| C | Llega | plotter usa `/0` hacia `192.168.20.254`, que no existe | plotter, en la vuelta |

**La captura en el plotter.** En B no entra nada. En A y en C entra el pedido, y con ese dato solo no se separan. Hay que mirar qué hace el plotter después. En A le entrega la respuesta a `r2`, así que se la ve salir. En C no tiene a quién entregársela: pregunta en su red por la dirección física de `192.168.20.254` y nadie contesta. La respuesta no sale.

**Las reparaciones más chicas:**

- **A:** en r2, `ruta 192.168.10.0/24 via 10.0.0.1`.
- **B:** en r1, `ruta 192.168.20.0/24 via 10.0.0.2`.
- **C:** en el plotter, cambiar el siguiente salto de la ruta por defecto a `192.168.20.1`.

También sirve una ruta por defecto en el router que no tiene la fila. Es más amplia de lo que hace falta: `r2` le mandaría a `r1` también los paquetes para redes que no existen. En C también anda agregar en el plotter `192.168.10.0/24` por `192.168.20.1` y dejar la ruta por defecto como está: arregla la respuesta a la caja, y el plotter sigue sin salida hacia las demás redes. Lo que no sirve en A es tocar la caja o `r1`: los dos hicieron bien su parte.

**Lo que esto no demuestra:** que en una red real el `ping` ande después. El programa mira tablas, no filtros, ni cables, ni si el plotter está encendido.

## 4. Una respuesta que no vuelve

**Lo que falta:** el plotter solo tiene la fila de su red conectada. La ida llega: la caja usa su ruta por defecto y `r1` tiene conectadas las dos redes. La vuelta no sale: ninguna fila del plotter incluye a `192.168.10.20`.

| Cambio | Desde la caja al plotter | Captura en el plotter |
| --- | --- | --- |
| Como se arma | Silencio | Entran pedidos, no salen respuestas |
| Con `default via 192.168.20.1` en el plotter | Contesta | Pedidos y respuestas |
| Sin la ruta de la caja | Error enseguida: red inalcanzable | Nada nuevo |
| Con el reenvío de `r1` en 0 | No contesta | Nada nuevo |

La orden que repara es `sudo ip -n rd4-plotter route add default via 192.168.20.1`. Una fila `192.168.10.0/24` por el mismo router también alcanza.

- **El primer síntoma y el tercero no son iguales.** Sin ruta en la propia caja, el programa recibe el error y el paquete no sale. Es el caso fácil: el mensaje dice dónde mirar.
- **Con el reenvío apagado**, la caja sigue recibiendo respuesta de `192.168.10.1`. Las tablas están completas y `ip route` no muestra nada raro.
- **Un detalle de Linux.** Según el ajuste `rp_filter`, el plotter puede descartar el pedido apenas entra, porque no tiene ruta hacia quien lo mandó. La captura se ve igual en los dos casos y el arreglo es el mismo.
- **El prefijo más largo:** `192.168.20.30` sigue por la ruta por defecto, `192.168.10.1`. `192.168.20.200` pasa a `192.168.10.2`, que no existe. `ip route get` lo muestra igual, porque no comprueba si hay alguien.
- **Al borrar,** `diff` no tendría que mostrar nada: las interfaces y las rutas estaban adentro de los tres namespaces. Si aparece una diferencia, fijate si es de algo que cambió por su cuenta en la máquina.

**Sin máquina virtual:** los recorridos dan lo mismo que la tabla, sin los tiempos ni los mensajes. Tres cosas que el programa no puede mostrar: si el error aparece enseguida o hay que esperar, los avisos que mande un router y un equipo que recibe el pedido y elige no contestar.

## 5. El informe del vivero

**Punto por punto.**

1. **Sostenido para ese par.** Que el riego conteste prueba la ida y la vuelta entre `172.20.1.15` y `172.20.2.40`. Usó `r1`, `r2` y el enlace, así que andan.
2. **No se sigue.** Que estén en la misma red no obliga a `r1` a tratarlos igual. La cámara, `.200`, entra también en `172.20.2.128/25`, y esa fila es más larga.
3. **No hay evidencia.** Un `ping` sin respuesta es compatible con una cámara encendida. Puede estar apagada, pero nadie lo comprobó.
4. **No prueba nada.** El mostrador ya mandaba todo a `r1` por la ruta por defecto. La fila nueva lo manda al mismo lugar, y no cambia lo que decide `r1`. Que un arreglo no funcione no confirma otra explicación. Conviene sacarla.

**Ida:** mostrador, por `/0`, a `r1`. `r1` usa `172.20.2.128/25` y busca a `172.20.1.9`, uno de los routers retirados. Se corta ahí.

**Vuelta:** la cámara usa `/0` hacia `172.20.2.9`, el otro router retirado. También se corta. **Son dos fallas, una por viaje**, y desde el mostrador se ven como una sola.

**Los cambios, en orden.**

| Cambio | En el mostrador | En la interfaz de la cámara |
| --- | --- | --- |
| Ninguno | Silencio | No entra el pedido |
| 1. En `r1`, borrar `172.20.2.128/25` | **Sigue el silencio** | Ahora entra el pedido, si la cámara está encendida; no sale respuesta |
| 2. En la cámara, la ruta por defecto hacia `172.20.2.1` | Contesta | Entra el pedido y sale la respuesta |

El orden puede ser el inverso. Entonces, después de arreglar la cámara, sigue el silencio y tampoco entra el pedido: ese cambio se comprueba en la cámara, con `ip route get 172.20.1.15`. También vale en la cámara una fila `172.20.1.0/24` por `172.20.2.1`, y en `r1` una fila más larga, como `172.20.2.200/32` por `10.30.0.2`, que arregla solo esa cámara.

Otra opción en `r1` es cambiar el siguiente salto de la `/25` a `10.30.0.2` en vez de borrarla. Anda, aunque deja una fila que no aporta nada. No alcanza con agregar otra fila `/24` en ningún lado: sigue siendo más corta que la `/25`.

El paso 1 es el difícil. Quien mira solo el mostrador ve que «no cambió nada» y lo deshace. Sin mirar en la cámara no se puede saber que hubo un avance.

**Qué me haría cambiar de idea.** Que `ip route get 172.20.2.200`, corrido en `r1`, mostrara `10.30.0.2`: entonces la tabla que me dieron no es la que está en uso. O que, antes de cualquier cambio, la captura en la cámara mostrara el pedido entrando.

**Lo que no se puede saber con las tablas.** Si la cámara está encendida, si contesta `ping`, si hay filtros y si `172.20.1.9` y `172.20.2.9` siguen sin usar. Tampoco si hay otros equipos entre `.128` y `.255` del segundo local. Si los hay, desde el primero tampoco se llega a ellos.

> **Fuente:** la regla y el ejemplo del libro, de los §§3.3.4 y 3.3.5 de [Computer Networks: A Systems Approach](https://book.systemsapproach.org/internetworking/basic-ip.html), de Larry Peterson y Bruce Davie. El error cuando no hay ruta y `ip route get`, de [ip-route(8)](https://man7.org/linux/man-pages/man8/ip-route.8.html). `ip_forward` y `rp_filter`, de la [documentación del kernel de Linux](https://docs.kernel.org/networking/ip-sysctl.html). Todo eso solo se enlaza. El resto es propio.
