# Una dirección prestada

## Por qué hay un plazo

El servidor tiene una cantidad limitada de direcciones. Si una notebook se va sin avisar, su dirección quedaría ocupada para siempre. Por eso no la regala: la presta por un tiempo, el **lease**. Al vencer, el servidor se la puede dar a otro.

Quien sigue conectado no espera al vencimiento. Pide renovar antes, en dos momentos:

- **T1, a la mitad del plazo.** Le manda un REQUEST a **su** servidor, directo y desde su propia dirección, que todavía es suya.
- **T2, a los siete octavos (87,5 %).** Si su servidor no contestó, el REQUEST va a **todos**, también desde su propia dirección: le sirve cualquier servidor que pueda extender el préstamo.

Son los valores por defecto. El servidor puede mandar otros, en las opciones 58 y 59.

Con un plazo de 8 horas y el ACK recibido a las 09:00:

| Hora | Qué pasa |
| --- | --- |
| 13:00 | T1: pide renovar a su servidor |
| 16:00 | T2: si no contestó, les pide a todos |
| 17:00 | Vence |

Si le contestan con un ACK, el plazo empieza de nuevo. Ese ACK trae otra vez todos los datos: así llega un cambio de configuración a un equipo que ya estaba conectado.

## Si el servidor no contesta

Depende de en qué momento está cada equipo.

- **El que acaba de llegar** no recibe ningún OFFER. Repite el DISCOVER con esperas cada vez más largas: unos 4 segundos, 8, 16, hasta un tope de 64. Mientras tanto no tiene una dirección de esa red.
- **El que ya tiene una** sigue usándola. Entre T1 y T2 insiste, y el resto de la red no se entera.
- **El que llega al vencimiento sin respuesta** tiene que dejar de usarla y empezar de cero.

Por eso una caída del servidor DHCP casi nunca deja a todos sin red de golpe. Primero la sufren los que llegan. Que las demás computadoras «anden» no prueba que el servidor esté bien.

Y al revés: si corregís un dato en el servidor, los que ya estaban conectados siguen con el dato viejo hasta que vuelvan a pedir. Se los puede hacer pedir de nuevo, por ejemplo desconectando y volviendo a conectar. Si no, hay que esperar a T1.

## Otro silencio: no quedan direcciones

Un servidor encendido también puede callar. Si todas las direcciones del rango están prestadas, no tiene qué ofrecer. Desde el cliente se ve igual que un servidor apagado: DISCOVER que se repite. Los separa el servidor: en su registro el pedido aparece, y en su lista no hay direcciones libres.

## Un segundo servidor

El cliente no comprueba quién le ofrece. Un servidor DHCP que no corresponde puede entregarle datos malos.

- **Para detectarlo**, capturá en el equipo que pide y compará, en cada oferta, el servidor (opción 54) y la dirección física de origen con los del tuyo. Si el servidor está en otra red, la dirección física es la del *relay agent*. Si algo no coincide, averiguá quién contestó. Que coincida no lo descarta: esos datos los escribe quien contesta.
- **Para evitarlo**, hay switches que dejan pasar respuestas de DHCP solo desde los puertos autorizados.

## Para decidir sin ayuda

Caso ficticio. En una lavandería, el servidor DHCP presta direcciones por 12 horas. Alguien lo apagó a las 10:00 y nadie se dio cuenta. A las 15:00, `planchado` anda perfecto y `cajas`, que se acaba de enchufar, no llega a ningún lado. Quien atiende dice: «si fuera el servidor, tampoco andaría `planchado`. Es el cable de `cajas`».

Antes del chequeo, escribí qué está mal en ese razonamiento y qué mirarías para decidir entre el cable y el servidor. La lectura no lo resuelve.

## Para llevarte

- El primer pedido sale de `0.0.0.0` hacia todos, porque el equipo no sabe quién es ni a quién pedirle. La dirección es suya recién con el ACK.
- Una dirección no es toda la configuración. La máscara, el router y el DNS fallan por separado, y cada uno deja un síntoma distinto.
- «No recibió nada» y «recibió un dato malo» se investigan en lugares distintos.
- Lo entregado dura. Un servidor caído y una corrección en el servidor tardan en notarse en los que ya estaban conectados.

> **Fuente:** el préstamo, T1, T2 y qué hace el cliente al vencer, de los §§2.2 y 4.4.5 de [RFC 2131](https://www.rfc-editor.org/rfc/rfc2131.html); las esperas del que empieza, de su §4.1; que un servidor sin direcciones libres puede limitarse a avisarle a quien lo administra, del §4.3.1; que un servidor no autorizado puede dar datos falsos, del §7. Que un switch puede aceptar respuestas de DHCP solo de los puertos autorizados, del §4.2.2 de [RFC 7513](https://www.rfc-editor.org/rfc/rfc7513.html). Todo eso solo se enlaza. La forma de detectar un segundo servidor, los casos y la tabla son propios.
