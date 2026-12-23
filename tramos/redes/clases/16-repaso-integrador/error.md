# El informe de los videos

Caso ficticio. Una escuela de circo publica los videos de sus clases en `https://videos.circo.test/`. Ayer los pasó de un servidor a otro. Hoy, desde la computadora `sala`, el navegador dice que el certificado no vale para ese nombre. Alguien juntó estos datos y escribió un informe. Los datos están bien. Los armamos a mano para este ejercicio: no son de una red de verdad.

## Los datos

| Equipo | Dirección |
| --- | --- |
| `sala` | `10.144.38.20/21`, con el router `10.144.32.1` y el resolver `10.144.33.53` |
| servidor anterior | `10.144.50.7`; ahora atiende solo `fotos.circo.test` |
| servidor nuevo | `10.144.50.9` |
| servidor con autoridad de `circo.test` | `10.144.60.53` |

Todo se probó desde `sala`, a las 10:00:

| Prueba | Resultado |
| --- | --- |
| preguntarle al resolver por `videos.circo.test`, tipo A | `10.144.50.7`, TTL 212 |
| preguntarle lo mismo al servidor con autoridad | `10.144.50.9`, TTL 900 |
| pedir la página, como siempre | se conecta a `10.144.50.7`; certificado vigente, de una autoridad conocida, para `fotos.circo.test`; rechazado |
| pedir la página y obligar al cliente a ir a `10.144.50.9` | `200 OK`, con el certificado comprobado |
| `ping` por IPv4 a `10.144.50.9`, con DF y 1408 bytes de datos | contesta |
| lo mismo, con 1409 | no contesta |

El router tiene estas reglas en `forward`, con política `drop`:

```text
1  ct state established,related accept
2  iifname "sala" udp dport 53 accept
3  iifname "sala" ip daddr { 10.144.50.7, 10.144.50.9 } tcp dport 443 accept
4  iifname "sala" icmp type echo-request accept
```

La interfaz `sala` es la de la red de esa computadora.

## El informe

1. `sala` y el resolver están en la misma red, así que se hablan sin pasar por el router.
2. El navegador no está llegando al servidor nuevo, sino al anterior.
3. Si nadie toca nada, hay que esperar 900 segundos desde las 10:00: es el TTL que tiene el registro.
4. En la zona no hay nada que corregir: la dirección nueva ya está cargada.
5. El certificado de los videos está mal emitido. Hay que pedir otro que incluya ese nombre.
6. La conexión TCP con `10.144.50.7` se abre: sin ella no habría certificado para mirar.
7. La pregunta de `sala` al resolver llega porque la regla 2 permite UDP 53.
8. Entre `sala` y el servidor nuevo, un paquete IPv4 de 1436 bytes pasa entero.
9. La regla 3 no le permite al servidor nuevo empezar una conexión con `sala`.

## Qué tenés que hacer

**Ayuda permitida: documentación,** como en la práctica. **Tres** de las nueve afirmaciones no se sostienen con los datos. Encontralas. Para cada una:

- decí con qué dato choca;
- escribí la versión correcta;
- explicá qué haría de más, o qué dejaría sin hacer, quien le crea.

Después elegí **dos** de las que están bien y escribí el dato o la cuenta que las sostiene. Marcá tus tres antes de abrir la solución. Son 20 minutos.
