# Arreglar la causa

## Por qué apagar la comprobación no arregla nada

Muchos programas tienen una opción para seguir aunque el certificado no valga. A veces se la recomienda con una frase tranquilizadora: «total, la conexión sigue cifrada».

Es cierto que sigue cifrada. La pregunta es **con quién**. Las claves se acuerdan con quien esté del otro lado, sea quien sea. Alguien metido en el camino puede contestar en lugar del servidor, con un certificado hecho por él mismo. El cliente que no comprueba lo acepta, cifra el pedido para esa persona y se lo manda.

Además:

- **No cambia el servidor.** El certificado sigue mal para todos los demás clientes.
- **Tapa lo que venga.** Si el mes que viene la falla es otra, nadie se entera.
- **Se queda.** Lo que se apagó «por un rato» no da ningún error que lo recuerde.

Por eso en esta clase no se apaga nunca, ni para probar. Un rechazo no es el problema: es el cliente avisando que hay uno.

## De la falla a la causa

| Lo que dice el cliente de esta clase | Causas posibles | El arreglo |
| --- | --- | --- |
| `Hostname mismatch` | Se pidió otro nombre, falta uno en el certificado, o contestó otro servidor | Pedir el nombre correcto, o emitir un certificado que lo incluya |
| `certificate has expired` | Nadie lo renovó, o el servidor sigue usando el viejo | Renovar **y** hacer que el servidor lo cargue |
| `certificate is not yet valid` | El reloj del cliente está atrasado, o el certificado empieza más adelante | Mirar primero el reloj |
| `unable to get local issuer certificate` | La autoridad no está en la lista del cliente, o falta el certificado del medio | Completar la cadena, usar una autoridad conocida, o sumar esa autoridad después de comprobar de quién es |

Los textos cambian con el programa y con la versión. `curl` sale con 60 en las tres fallas de la práctica, y el motivo está en el texto.

Fijate que en los cuatro casos la conexión TCP se abrió. El servidor está encendido, la ruta anda y el puerto acepta conexiones. Y no hay ningún código HTTP, porque el pedido no se mandó.

## Renovar no es cargar

Hay servidores que leen el certificado una sola vez, al arrancar. Si reemplazás el archivo, el programa sigue presentando el que tiene en la memoria. El disco está bien y los clientes siguen rechazando.

Hay que reiniciar el servidor o pedirle que relea su configuración. Y la comprobación se hace **desde un cliente**, no mirando el archivo.

## Sumar una autoridad es una decisión grande

Si la autoridad es desconocida, agregarla a la lista hace desaparecer el error. Pero el cliente no pasa a confiar en ese servidor: pasa a confiar en **todo lo que esa autoridad firme, para cualquier nombre**.

A veces es lo correcto, por ejemplo con la autoridad propia de una organización. Antes hay que saber de quién es, y averiguarlo por otro camino. Que la mande el mismo servidor que está en duda no prueba nada.

## Para decidir sin ayuda

Caso ficticio. En una biblioteca, tres equipos entran a `catalogo.biblio.test`:

- El de la entrada lo acepta.
- El del depósito dice `certificate is not yet valid`.
- El de la sala, instalado ayer, dice `unable to get local issuer certificate`.

Antes del chequeo, escribí qué mirarías primero en cada uno y si tocarías el servidor. La lectura no lo resuelve.

## Para llevarte

- TLS esconde el contenido. Quedan a la vista las direcciones, los tamaños, los horarios y, sin ECH, el nombre pedido.
- El cliente acepta solo si pasan las tres: autoridad, fecha y nombre. El error puede nombrar una y callar otra.
- La decisión depende también del cliente: de su lista, de su reloj y del nombre que pidió.
- Apagar la comprobación deja cifrado el canal y no dice con quién. Se arregla la causa y se comprueba desde un cliente.

> **Fuente:** que con la comprobación apagada un cliente acepta casi cualquier certificado, de la documentación del módulo [ssl](https://docs.python.org/es/3/library/ssl.html) de Python (`CERT_NONE` y «Verificación de certificados»); que conviene evitarlo y cómo indicar una autoridad propia, de [SSL CA Certificates](https://curl.se/docs/sslcerts.html), de curl. Que la firma del handshake es lo que prueba quién es el servidor, y que sumar una ancla de confianza pide mucho cuidado, del §4.5.2 y el apéndice C.2 del [RFC 9846](https://www.rfc-editor.org/rfc/rfc9846.html). Todo solo se enlaza. Las causas de la tabla y el caso son propios; los textos de los errores son del laboratorio de esta clase.
