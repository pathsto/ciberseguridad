# Una resolución de referencia

Las salidas son del laboratorio, corrido por su `probar.sh` en Ubuntu 24.04 con Python 3.12.3. Si la tuya dice otra cosa, vale la tuya: anotala y buscá la causa.

## 1. La definición y un paquete

- **Qué pone el límite.** Un punto de observación («passing an Observation Point») y un intervalo de tiempo («during a certain time interval»). El mismo tráfico, visto desde otro lugar o cortado en otros horarios, da otros flujos.
- **¿Son obligatorios los cinco datos?** No. El RFC deja elegir campos de las cabeceras y otras propiedades, y nombra el grupo de cinco como el ejemplo tradicional («the traditional '5-tuple' Flow Key»).
- **La ida y la vuelta.** Esos cinco datos juntan los paquetes «belonging to a single direction of communication on a single socket»: de un solo sentido.
- **Cerrar un flujo.** Los tres motivos son que pase un tiempo sin paquetes, que falten recursos, como memoria, o que un flujo largo se corte cada tanto. El script usa el primero. Con un silencio de 0, dice el RFC, cada paquete sería un flujo. Nuestro script no acepta 0.
- **El paquete 10.** Se suman 452, de la columna IP. Los otros 52 bytes son cabeceras: 20 de IP y 32 de TCP con sus opciones.

**Lo que esto no demuestra:** que otras herramientas usen estos cinco campos ni que sumen lo mismo. Hay que mirar su documentación.

## 2. Agrupar a mano

Las pausas dentro de cada grupo de cinco datos son estas: menos de 5 segundos en la conexión de la boletería, 45 en la de la oficina, y alrededor de 20 en `clima`, salvo una de 90 después del paquete 26.

Con esas pausas, según el silencio que hayas elegido:

| Silencio | Flujos | Qué separa |
| --- | --- | --- |
| Entre 5 y 19 s | 18 | Cada medición de `clima` queda sola, y la oficina se parte en dos |
| Entre 21 y 45 s | 12 | `clima` queda en dos y la oficina se parte en dos |
| Entre 46 y 90 s | 10 | Solo se nota la pausa larga de `clima` |
| 91 s o más | 9 | Nada: cada grupo es un solo renglón |

Con 20 segundos justos, o menos de 5, salen otros números, y también valen: `check.sh` usa el que escribiste. Un motivo posible para 60: `clima` manda cada 20 segundos, así que una pausa de más de un minuto ya son varias mediciones que faltan y conviene que se note.

La lista con 60 segundos:

```text
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:20:00.000Z,2026-11-04T13:21:00.006Z,10.8.1.21,49200,10.8.2.10,9125,udp,4,204
2026-11-04T13:20:02.100Z,2026-11-04T13:20:02.100Z,10.8.1.11,33517,10.8.2.53,53,udp,1,72
2026-11-04T13:20:02.104Z,2026-11-04T13:20:02.104Z,10.8.2.53,53,10.8.1.11,33517,udp,1,88
2026-11-04T13:20:02.110Z,2026-11-04T13:20:09.409Z,10.8.1.11,50112,10.8.2.10,8443,tcp,7,3668
2026-11-04T13:20:02.112Z,2026-11-04T13:20:09.408Z,10.8.2.10,8443,10.8.1.11,50112,tcp,5,388
2026-11-04T13:20:03.200Z,2026-11-04T13:20:48.373Z,10.8.1.12,41830,10.8.2.10,8443,tcp,4,383
2026-11-04T13:20:03.260Z,2026-11-04T13:20:48.371Z,10.8.2.10,8443,10.8.1.12,41830,tcp,2,1644
2026-11-04T13:20:47.900Z,2026-11-04T13:20:47.900Z,10.8.1.12,40211,10.8.2.53,53,udp,1,72
2026-11-04T13:20:47.903Z,2026-11-04T13:20:47.903Z,10.8.2.53,53,10.8.1.12,40211,udp,1,88
2026-11-04T13:22:30.010Z,2026-11-04T13:23:30.009Z,10.8.1.21,49200,10.8.2.10,9125,udp,4,213
```

En todos los casos suman **30 paquetes y 6.820 bytes**.

Los errores más comunes:

- **Juntar la ida con la vuelta.** Queda la mitad de los renglones y los bytes de los dos sentidos mezclados.
- **Sumar la columna de datos.** La ida de la boletería daría 3.296 en lugar de 3.668.
- **Juntar todo lo de la oficina.** Sus consultas al DNS salen de otro puerto, van a otro equipo y son UDP.

## 3. Comparar con un script

- La línea que decide es `if flujo is None or p["momento"] - flujo["fin"] > silencio`. Abre un flujo si no había uno o si pasó más tiempo que el elegido. El `>` es el «más de»: una pausa de exactamente ese tiempo no corta.
- Con 10, 30, 60 y 120 segundos hay 18, 12, 10 y 9 flujos. No cambian los 30 paquetes ni los 6.820 bytes.
- **Tres preguntas que el resumen ya no contesta**, entre muchas: qué nombre buscaron la boletería y la oficina en el DNS, cuánto midió cada paquete de la carga y si la conexión de la oficina se abrió dentro de la captura.
- El paquete 27 trae la palabra `reinicio`: `clima` avisa que se reinició, y eso es una explicación posible de la pausa de 90 segundos. En el resumen solo queda que hubo un corte.

**Lo que esto no demuestra:** que tu silencio sea el mejor. `check.sh` comprueba la cuenta, no el motivo.

## 4. Los mismos paquetes, contados por Zeek

Son **seis** renglones:

| Renglón de Zeek | Flujos con 60 segundos que junta |
| --- | --- |
| La boletería al DNS | La consulta y la respuesta |
| La boletería al registro | Ida: 7 paquetes y 3.668 bytes. Vuelta: 5 y 388 |
| La oficina al DNS | La consulta y la respuesta |
| `clima`, 13:20:00 | Solo la ida: 4 y 204. `resp_pkts` es 0 |
| `clima`, 13:22:30 | Solo la ida: 4 y 213. `resp_pkts` es 0 |
| La oficina al registro | Ida: 4 y 383. Vuelta: 2 y 1.644 |

No están en orden de inicio. En este archivo la oficina, que empezó antes que otras, quedó última. Zeek escribe cada renglón cuando da por terminada la comunicación.

**Las diferencias:**

- **Diez contra seis: la herramienta.** Hay cuatro conversaciones con ida y vuelta, que nosotros contamos dos veces y Zeek una. 10 − 4 = 6.
- **La boletería termina un milisegundo antes: la herramienta.** `ts` más `duration` es 02.110 + 7,298 = 09.408, y tu ida termina en 09.409. Ese es el `ACK` final, que `duration` deja afuera en un cierre normal. Está contado en los 7 paquetes.
- **`clima` en dos renglones: el silencio.** Zeek usa 1 minuto para UDP. Con 60 segundos coincide. Si elegiste más de 90 tenés un solo renglón, de 8 paquetes y 417 bytes: 204 + 213.
- **`clima`, si elegiste menos de 20: el silencio.** Tenés ocho flujos, uno por medición, donde Zeek tiene dos renglones, porque sus pausas de unos 20 segundos superan tu silencio y no el de Zeek.
- **La oficina, si elegiste menos de 46: el silencio.** Tenés cuatro flujos donde Zeek tiene un renglón, porque para TCP espera 5 minutos.

**`OTH`** quiere decir que Zeek no vio el `SYN`. Falta la apertura: la conexión ya estaba abierta cuando empezó la captura. «Inicio» es la hora del primer paquete **visto**, no el comienzo de la conexión.

Un renglón de Zeek también pierde algo que el nuestro guarda: las horas de cada sentido por separado.

**Lo que esto no demuestra:** que Zeek coincida siempre con nuestra cuenta. Lo comprobaste con treinta paquetes sin pérdidas.

## 5. Dos series sin respuesta

| | `origen` | `destino` | `puerto_destino` | `puerto_origen` |
| --- | --- | --- | --- | --- |
| Serie 1 | **12** | 1 | **1** | 24 |
| Serie 2 | **1** | 1 | **24** | 24 |

- **Las distinguen** `origen` y `puerto_destino`. No las distinguen `puerto_origen`, que cambia en todos los renglones de las dos, ni los paquetes, los bytes o el horario, que son parecidos.
- **Serie 1.** Prueba que doce equipos intentaron llegar al puerto 8443 del registro y el sensor no vio respuestas. Siguen en pie que el registro esté apagado o que un filtro descarte ese puerto, entre otras. Las separa mirar en el propio registro si está prendido y si algo atiende el 8443.
- **Serie 2.** Prueba que `10.8.1.37` intentó llegar a 24 puertos del registro, sin respuestas a la vista. Siguen en pie un inventario previsto y un programa que explora sin permiso. Las separa saber de quién es ese equipo, qué programa abrió las conexiones y si alguien pidió esa tarea.
- La serie 2 no prueba que ese equipo haya causado la falla de la serie 1. Coinciden en el horario y en el servidor, y eso alcanza para investigarlas juntas, no para unirlas en una frase. De hecho, el 8443 no está entre sus 24 puertos.

**La ronda 3:**

| | Respuesta | Qué lo decide |
| --- | --- | --- |
| A | `uno-a-equipos sin` | 1 origen, 13 destinos, 1 puerto de destino |
| B | `uno-a-puertos con` | 1 origen, 1 destino, 14 puertos, y 14 renglones de vuelta |
| C | `muchos-a-uno sin` | 9 orígenes, 1 destino, 1 puerto |
| D | `uno-a-equipos sin` | 1 origen, 15 destinos, 1 puerto |

En las otras rondas cambian las series. Si `check.sh` dice «Series: todo coincide», tu decisión es correcta.

**Con vuelta** sabés que por cada intento volvió algo, así que el camino funciona en los dos sentidos. Seguís sin saber si fue una aceptación o un rechazo: este formato no guarda los flags. Un paquete solo de 40 bytes es compatible con un `RST`, y para confirmarlo hay que ver la captura.

## 6. El taller de globos

**Dictamen:**

1. **Equivocado.** Esos son puertos de **origen**, uno nuevo por conexión. El de destino es siempre el 8443 (renglones 1, 3 y 4).
2. **Se sostiene.** Renglón 1: 6.180.300 bytes en 37 segundos. Dice «paquetes» y no «archivo».
3. **Falta evidencia.** El tamaño no dice qué se mandó ni si quedó guardado. Lo sabe el servidor.
4. **Equivocado.** Zeek junta los dos sentidos. Sus cuatro números son los de los renglones 1 y 2.
5. **Equivocado.** 02:10 UTC son las 23:10 del **11** de noviembre en el taller. Si estaba cerrado a esa hora es otro dato, que la tabla no trae.
6. **Se sostiene.** Hay tres intentos, los renglones 3, 4 y 5, y ninguno tiene vuelta. C ayuda: el sensor no descartó paquetes. Es una frase sobre lo que vio el sensor.
7. **Falta evidencia.** Un filtro nuevo daría la misma tabla. Y si estuviera apagado, tampoco se sabría que fue «alguien».

**Los renglones 6 y 7** muestran que, a las 02:15:10, un equipo de la misma red llegó a otro servidor en el mismo puerto y tuvo respuesta. La red entre las dos zonas funcionaba para ese par. Eso vuelve menos probable una falla general del router. No descarta un filtro que afecte solo a `10.6.2.30`.

**Los dos primeros datos**, por ejemplo:

- Si `10.6.2.30` está prendido y algo atiende el 8443, mirándolo en el propio servidor. Si no, se busca por qué se detuvo. Si sí, se mira el camino.
- Si cambió alguna regla del filtro entre las 02:10:41 y las 02:12:30. Si cambió, se revisa esa regla. Si no, queda el servidor.

También está bien pedir el registro del servidor, que además contesta el punto 3.

**En lugar del 7**, por ejemplo: «Entre las 02:12:30 y las 02:14:33 UTC, tres intentos de dos equipos hacia `10.6.2.30:8443` no tuvieron respuesta a la vista del sensor. No sabemos la causa».

El más tentador es el 7: la falla empieza justo después de una carga grande, y uno arma la historia. La tabla dice en qué orden pasaron las cosas, no que una haya causado la otra.
