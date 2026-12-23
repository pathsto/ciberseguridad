# Cuánto silencio cierra un flujo (8 min)

Los cinco datos en común no alcanzan. Un programa puede usar los mismos puertos hoy y mañana, y no querés un solo renglón que empiece el lunes y termine el jueves. Falta el tiempo: **si pasa demasiado sin paquetes, el flujo se cierra** y el próximo paquete abre otro.

¿Cuánto es demasiado? Lo elegís vos. En esta clase lo llamamos **silencio**; en los programas suele figurar como *inactivity timeout*. La regla es: un flujo se cierra cuando entre dos de sus paquetes pasaron **más** segundos que los elegidos.

## Un caso resuelto

**Caso ficticio.** Un medidor de agua manda paquetes de 60 bytes, siempre con los mismos cinco datos, a estas horas:

```text
09:00:00   09:00:10   09:00:20   09:01:05   09:01:15
```

Las pausas son de 10, 10, 45 y 10 segundos.

| Silencio elegido | Qué pausas lo superan | Flujos | Paquetes en total | Bytes en total |
| --- | --- | --- | --- | --- |
| 5 s | Las cuatro | 5 | 5 | 300 |
| 30 s | La de 45 | 2: uno de 3 paquetes y otro de 2 | 5 | 300 |
| 60 s | Ninguna | 1 | 5 | 300 |

Las tres filas cuentan los mismos paquetes. **El silencio cambia en cuántos renglones se reparten, no la suma.** Por eso sumar paquetes y bytes sirve de control: si el total no da, te falta un paquete o contaste uno dos veces.

No hay un número correcto para todo:

- **Muy corto:** parte en pedazos una conversación que solo hizo una pausa.
- **Muy largo:** junta cosas distintas y esconde el corte. Con 60, la pausa de 45 segundos del medidor no se ve.

Sirve preguntarse qué pausas son normales en esa red y cuáles querés que se noten. Y siempre se anota el número elegido: sin él, «hubo 300 flujos» no se puede comparar con nada.

Los programas pueden cerrar un flujo por otros motivos: que se llene la memoria, o que lleve abierto tanto tiempo que convenga escribir un renglón parcial. El script de esta clase usa solo el silencio.

> **Solo consulta:** [RFC 5470](https://www.rfc-editor.org/rfc/rfc5470.html#section-5.1.1), §5.1.1, «Flow Expiration», en inglés. Paráfrasis; el caso y los números son propios.

## Otra herramienta, otros renglones

**Zeek** es un programa libre que mira tráfico y escribe registros. El de conexiones se llama `conn.log`. No arma un renglón por sentido: junta la ida y la vuelta. A quien empezó lo llama *originator* (`orig`), y a quien contesta, *responder* (`resp`).

Este es un renglón del ejemplo de su documentación, con algunos campos:

```text
ts            2020-06-05 14:39:59.305988 UTC
duration      0.06685
id.orig_h     192.168.4.76     id.orig_p   36844
id.resp_h     192.168.4.1      id.resp_p   53
proto         udp
orig_pkts     2                orig_ip_bytes   118     orig_bytes   62
resp_pkts     2                resp_ip_bytes   197     resp_bytes   141
```

`orig_ip_bytes` y `resp_ip_bytes` suman paquetes IP, como nosotros. `orig_bytes` y `resp_bytes` suman solo los datos.

En nuestro formato, eso son dos flujos. Completá el segundo:

| origen | puerto_origen | destino | puerto_destino | protocolo | paquetes | bytes |
| --- | --- | --- | --- | --- | --- | --- |
| 192.168.4.76 | 36844 | 192.168.4.1 | 53 | udp | 2 | 118 |
| ______ | ______ | ______ | ______ | udp | ______ | ______ |

Escribilo antes de seguir. Lo vas a usar en el chequeo.

Hay otras dos diferencias que conviene tener a mano para comparar:

- **Zeek trae su propio silencio.** Si nadie lo cambia, cierra una comunicación UDP después de 1 minuto sin paquetes y una TCP después de 5.
- **`duration` no siempre llega al último paquete.** En una conexión TCP que se cierra bien, deja afuera el `ACK` final, aunque lo cuenta en los paquetes y en los bytes.

> **Fuente:** el renglón es de [conn.log](https://docs.zeek.org/en/master/reference/logs/conn.html), documentación de Zeek, del Proyecto Zeek, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: selección de campos, otra disposición y la hora en una sola línea.
>
> **Solo consulta:** la [referencia de los campos](https://docs.zeek.org/en/master/scripts/base/protocols/conn/main.zeek.html) y los [tiempos por defecto](https://docs.zeek.org/en/master/scripts/base/init-bare.zeek.html), en inglés.
