# Lo que se ve, lo que se supone y lo que no se sabe (8 min)

Cuando una conexión va cifrada, quien mira la red no lee lo que viaja. Igual quedan registros, y con ellos hay que escribir algo. El riesgo es escribir de más.

En esta clase, cada afirmación va en una de tres categorías:

| Categoría | Cuándo | Qué se anota |
| --- | --- | --- |
| **Probada** | Una línea de un registro lo muestra, sin agregarle nada | La línea |
| **Compatible** | Una línea apunta a eso, pero también admite otra explicación | La línea y el dato que falta |
| **Sin evidencia** | Ninguna línea habla de eso | El dato que falta |

Los nombres son de esta clase. En otro lugar vas a encontrar otros; lo que importa es no mezclar los tres casos.

## Dos preguntas para decidir

1. **¿Hay una línea que lo diga tal como está escrito?** Si la hay, está probada. Si tenés que completar con «seguro que», no.
2. **¿Alguna línea te haría pensar en eso, aunque nadie te lo hubiera dicho?** Si la hay, es compatible. Si la idea viene de afuera del registro, queda sin evidencia.

La segunda pregunta evita el error más común: poner en «compatible» todo lo que nada contradice. Que una idea **pueda** ser cierta no la vuelve una pista.

Y hay un cuarto caso. Si una línea dice lo contrario, la afirmación está **refutada**, y se descarta.

## Un caso resuelto

**Caso ficticio.** Una fábrica de letreros de neón tiene un sensor en el router. `diseno`, uno de sus equipos, tiene la dirección `10.11.1.6`. Quedaron cuatro líneas, con horas en UTC:

```text
dns     D1  15:20:01  10.11.1.6 preguntó por tipografias.example y recibió 192.0.2.24
flujo   F1  15:20:02 a 15:20:09  10.11.1.6:50110 -> 192.0.2.24:443  tcp    70 paquetes      9.100 bytes
flujo   F2  15:20:02 a 15:20:09  192.0.2.24:443 -> 10.11.1.6:50110  tcp   640 paquetes    905.000 bytes
tls     T1  15:20:02  10.11.1.6:50110 -> 192.0.2.24:443  TLS 1.3  nombre pedido: tipografias.example
```

Un **flujo** resume los paquetes de un sentido: quién, hacia quién, cuándo y cuántos bytes. Una consulta de **DNS** pregunta qué dirección tiene un nombre: prueba que se preguntó, no que hubo una conexión. Y T1 sale del comienzo de **TLS**, el protocolo que cifra la conexión: antes de cifrar, el equipo pide el sitio por su nombre.

| Afirmación | Categoría | Por qué |
| --- | --- | --- |
| `diseno` recibió unos 905.000 bytes en paquetes IP desde `192.0.2.24` | Probada | F2 lo dice |
| `diseno` bajó una tipografía | Compatible | T1 y F2 apuntan a eso: ese nombre y muchos más bytes de vuelta que de ida. También pudo ser una página con fotos |
| La tipografía no tenía licencia | Sin evidencia | Ninguna línea habla de licencias |
| `diseno` le mandó un video de 80 MB a `192.0.2.24` en esa conexión | Refutada | F1 suma 9.100 bytes en todo ese rato |

Mirá la segunda y la tercera. Ninguna de las dos se puede afirmar, pero no están igual. Con la segunda sabés qué buscar: el registro de descargas de `diseno`. La tercera no salió de los registros, y no corresponde escribirla como sospecha.

## Lo que «probada» no promete

Probada quiere decir que **ese registro lo muestra**. Depende de que el registro esté completo, con la hora bien puesta y sin cambios. Un sensor que pierde paquetes o un programa que anota mal también dejan líneas prolijas. Por eso se cita la línea: quien lea puede ir a revisarla.
