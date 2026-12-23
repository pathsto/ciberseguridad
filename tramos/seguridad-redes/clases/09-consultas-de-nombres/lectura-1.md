# Una pregunta no es una visita (8 min)

Antes de conectarse a un sitio, un programa casi siempre necesita su dirección IP. Se la pide al **DNS** (*Domain Name System*), el sistema que dice qué dirección corresponde a cada nombre. En una red chica, los equipos le preguntan a un servidor propio, el **resolver**, que busca la respuesta y la guarda un rato. Si el resolver anota cada pregunta, queda un registro muy útil y muy fácil de leer mal.

**Caso ficticio.** Una cerería fabrica velas. Sus equipos están en la red `10.9.1.0/24` y su resolver es `10.9.2.53`. Este es un renglón de su registro:

```text
id   hora UTC      cliente    nombre             tipo  resultado  respuestas   ttl
D12  14:05:12.300  10.9.1.26  parafinas.example  A     NOERROR    192.0.2.61   300
```

Dice que a esa hora llegó al resolver una pregunta desde `10.9.1.26`: qué dirección IPv4 (tipo `A`) tiene `parafinas.example`. La respuesta fue `192.0.2.61`, y se puede reutilizar durante 300 segundos: eso es el TTL. `NOERROR` quiere decir que no hubo un error; `NXDOMAIN`, que ese nombre no existe.

## Lo que el renglón no dice

- **Que hubo una conexión.** Preguntar una dirección y usarla son dos pasos, y el segundo puede no llegar nunca. Un navegador puede preguntar por adelantado los nombres de los enlaces de una página, por si alguien los toca. Se llama *dns-prefetch*.
- **Quién fue.** Hay una dirección, no una persona. Tampoco dice qué programa preguntó.
- **Qué equipo es.** `10.9.1.26` es un número prestado, que mañana puede tener otro.

Entonces, ¿para qué sirve? Para saber qué buscar en los demás registros.

> **Solo consulta:** la definición de *dns-prefetch*, en [Using dns-prefetch](https://developer.mozilla.org/en-US/docs/Web/Performance/Guides/dns-prefetch), de MDN, en inglés. Paráfrasis.

## Tres registros y un caso resuelto

Para seguir una pregunta hacen falta tres registros:

| Registro | Qué contesta |
| --- | --- |
| Consultas de DNS | Qué nombre se pidió, desde qué dirección, y qué se contestó |
| Préstamos de DHCP | Qué equipo tenía esa dirección a esa hora |
| Flujos | Si después salieron paquetes hacia la dirección recibida, y si volvieron |

**DHCP** es el servicio que les presta una dirección a los equipos por un tiempo. Un **flujo** (*flow*) es un renglón que resume los paquetes que van en un mismo sentido, entre las mismas direcciones y puertos: la ida es uno y la vuelta, otro.

La cerería quiere saber qué pasó con la consulta `D12`. Estos son los renglones que importan:

```text
préstamo  K4   de 09:02:00-03:00 a 12:30:00-03:00   10.9.1.26   equipo: pedidos

id   inicio UTC    fin UTC       origen           destino          prot  paq  bytes
J31  14:05:13.010  14:05:20.400  10.9.1.26:43310  192.0.2.61:443   tcp   14    2380
J32  14:05:13.052  14:05:20.391  192.0.2.61:443   10.9.1.26:43310  tcp   16   11200
```

1. **¿Qué equipo era?** El préstamo está en hora local, tres horas detrás de UTC: `-03:00`. Para pasarlo a UTC se suman tres horas: va de las 12:02:00 a las 15:30:00. Las 14:05:12 caen adentro. Era `pedidos`.
2. **¿Qué dirección recibió?** `192.0.2.61`, de la columna `respuestas`.
3. **¿Salió algo hacia ahí después?** Sí, `J31`: mismo origen, ese destino, menos de un segundo más tarde.
4. **¿Volvió algo?** Sí, `J32`, con las direcciones y los puertos cambiados de lugar.

La conclusión lleva sus citas: «`pedidos` (K4) preguntó por `parafinas.example` (D12), y enseguida intercambió datos con la dirección que recibió (J31 y J32)». Son cuatro registros para una sola frase. Ninguno la sostiene por su cuenta.

## Cuando el tercer paso queda vacío

Ese mismo día, otro equipo preguntó por `velas-regalo.example`, recibió `203.0.113.9` y en los flujos no hay nada hacia esa dirección. Se puede escribir: «preguntó, y el sensor no vio una conexión después». El **sensor** es el programa que anota los flujos, y solo ve lo que pasa por su lugar.

No se puede escribir «no pasó nada». Falta saber si el sensor miraba ese camino y si perdió paquetes. Y, como vas a ver en el último bloque, una pregunta puede llevar datos ella sola.

> **Fuente:** los campos de un registro de consultas, y que un analista busca en él quién preguntó, qué y qué se le contestó, están adaptados de [dns.log](https://docs.zeek.org/en/master/reference/logs/dns.html), del Proyecto Zeek, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: síntesis en español, menos campos y datos propios. La cerería y sus registros son inventados.
