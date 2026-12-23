# De paquetes a flujos (8 min)

Guardar todos los paquetes de una red ocupa mucho lugar y guarda también lo que nadie necesita leer. Un **flujo** (*flow*) es el resumen: en lugar de cien paquetes queda un renglón que dice quién le mandó a quién, cuándo y cuánto.

Dos paquetes van en el mismo flujo si coinciden en cinco datos y pasan dentro del mismo período:

| Dato | Ejemplo |
| --- | --- |
| Dirección de origen | `10.8.1.12` |
| Puerto de origen | `40950` |
| Dirección de destino | `10.8.2.10` |
| Puerto de destino | `8443` |
| Protocolo | `tcp` |

Origen y destino no son intercambiables. La respuesta sale de `10.8.2.10` y va a `10.8.1.12`: tiene los mismos dos equipos y los mismos dos puertos, pero cambiados de lugar. Por eso es **otro flujo**. Una conversación con ida y vuelta da, como mínimo, dos.

> **Solo consulta:** [RFC 7011](https://www.rfc-editor.org/rfc/rfc7011.html#section-2), §2, definiciones de «Flow» y «Flow Key», en inglés. Paráfrasis. El RFC permite elegir otros datos en común; estos cinco son el ejemplo tradicional que da, y los que usa este tramo.

## Un caso resuelto

**Caso ficticio.** Un mariposario tiene los equipos de trabajo en la red `10.8.1.0/24` y los servidores en `10.8.2.0/24`. En el router que las une hay un sensor: un programa que anota los paquetes que pasan por ahí. Solo ve lo que cruza ese router, no lo que hablan entre sí dos equipos de la misma red.

La oficina (`10.8.1.12`) consulta el registro de visitas (`10.8.2.10`). El sensor vio siete paquetes:

```text
 n  hora UTC      origen             destino            prot  flags    datos    IP
 1  13:10:01.000  10.8.1.12:40950    10.8.2.10:8443     tcp   SYN          0    60
 2  13:10:01.002  10.8.2.10:8443     10.8.1.12:40950    tcp   SYN+ACK      0    60
 3  13:10:01.003  10.8.1.12:40950    10.8.2.10:8443     tcp   ACK          0    52
 4  13:10:01.010  10.8.1.12:40950    10.8.2.10:8443     tcp   ACK        300   352
 5  13:10:01.012  10.8.2.10:8443     10.8.1.12:40950    tcp   ACK          0    52
 6  13:10:01.250  10.8.2.10:8443     10.8.1.12:40950    tcp   ACK        700   752
 7  13:10:01.251  10.8.1.12:40950    10.8.2.10:8443     tcp   ACK          0    52
```

1. **Separar por sentido.** De la oficina al registro van el 1, el 3, el 4 y el 7. Vuelven el 2, el 5 y el 6.
2. **Contar.** Cuatro paquetes de ida y tres de vuelta.
3. **Sumar los bytes.** De ida, 60 + 52 + 352 + 52 = 516. De vuelta, 60 + 52 + 752 = 864.
4. **Poner las horas.** El inicio es la hora del primer paquete **de ese sentido**, y el fin, la del último.

Quedan dos renglones, con los nueve campos que se usan en todo el tramo:

```text
inicio,fin,origen,puerto_origen,destino,puerto_destino,protocolo,paquetes,bytes
2026-11-04T13:10:01.000Z,2026-11-04T13:10:01.251Z,10.8.1.12,40950,10.8.2.10,8443,tcp,4,516
2026-11-04T13:10:01.002Z,2026-11-04T13:10:01.250Z,10.8.2.10,8443,10.8.1.12,40950,tcp,3,864
```

La `Z` del final quiere decir **UTC**, la hora de referencia, igual en todo el mundo. En Argentina, que está tres horas atrás, eran las 10:10. Se guarda en UTC para poder comparar registros de equipos con relojes puestos en zonas distintas.

## Qué bytes se suman

En la tabla hay dos columnas de tamaño, y las dos dicen la verdad:

- **datos** es lo que mandó el programa;
- **IP** es el paquete IP entero: los datos más las cabeceras, que son la información que agregan IP y TCP o UDP para que llegue.

En este tramo **se suma la columna IP**. Un paquete sin datos, como un `ACK`, también viaja y ocupa 52 bytes. Si sumaras solo los datos, la ida daría 300 en vez de 516.

Con `tcpdump`, el programa que lee capturas, hay que mirar bien cuál es cuál. Este es el paquete 4, leído con `-v`, que agrega los detalles de IP:

```text
13:10:01.010000 IP (tos 0x0, ttl 64, id 4, offset 0, flags [DF], proto TCP (6), length 352)
    10.8.1.12.40950 > 10.8.2.10.8443: Flags [P.], …, length 300
```

El primer `length`, entre paréntesis, es el del paquete IP: 352. El último es el de los datos: 300.
