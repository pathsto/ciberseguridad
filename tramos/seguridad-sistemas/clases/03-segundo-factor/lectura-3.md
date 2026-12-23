# El mismo engaño, dos resultados

Para comparar con tu tabla de la lectura 2: la del desafío de ayer se rechaza, la de banderas 29 se acepta (1 + 4 + 8 + 16) y la del otro RP ID se rechaza.

## Una página idéntica

Nadia y Omar reciben un correo con un enlace. Lleva a `https://panel-anillado.example`, una copia del panel con un guion donde va un punto. Ninguno lo nota.

**Nadia escribe el código.** Quien armó la página lo recibe y lo manda enseguida al panel verdadero. Es el código del paso actual y nadie lo usó. El panel lo acepta: no tiene cómo saber que pasó por otro lado. Rechazar los repetidos no la salva, porque el primero en llegar fue el otro.

**Omar intenta usar la passkey.** Pueden pasar tres cosas:

| Qué pide la página falsa | Qué pasa | Quién lo frena |
| --- | --- | --- |
| Una firma para `panel.anillado.example` | Ese nombre no es el suyo ni el que está por encima | El navegador |
| Una firma para su propio nombre | Omar no tiene ninguna passkey de ese sitio | El dispositivo |
| Un navegador descompuesto firma igual | La respuesta dice `https://panel-anillado.example` en el origen | El panel, si lo mira |

Quien armó la página no puede corregir el origen después: está adentro de lo firmado, y la firma dejaría de pasar. Omar no tuvo que darse cuenta de nada. A esto se le dice **resistir el phishing**, el engaño de un sitio que se hace pasar por otro.

La regla del navegador tiene una excepción: el sitio verdadero puede publicar una lista de otros orígenes suyos que también pueden pedir su passkey.

## Lo que una passkey no arregla

- **Otra puerta más débil.** Si el panel dice «¿no anda tu passkey? Usá un código», la página falsa va a decir lo mismo. La cuenta queda tan protegida como su camino más débil, incluida la recuperación.
- **Lo que pasa después de entrar.** Quien roba una sesión abierta no necesita volver a entrar.
- **Los permisos.** Saber quién entró no dice qué puede hacer.

## Tocar no es lo mismo que comprobar quién es

Una llave USB puede firmar con solo tocarla. Eso es presencia: alguien estaba ahí. No dice quién. Con verificación, la llave pidió además un PIN o una huella. Si el sitio quiere que la passkey valga por dos factores, tiene que pedir la verificación **y** mirar la bandera en la respuesta.

## Qué algoritmo se acepta

Cada passkey nace con un algoritmo y no lo cambia. El panel lo guarda al registrarla y tiene una lista de los que acepta. En esta clase la lista tiene uno: **ES384**, que firma con la curva P-384.

P-384 se usa **por ahora**. No es **poscuántica**: no está pensada para resistir a una computadora cuántica grande, y habrá que reemplazarla. OWASP pide ofrecer primero ML-DSA, que sí lo está, donde el dispositivo y el sitio lo admitan. El 3 de diciembre de 2026, el NIST pidió acelerar ese cambio.

Retirar un algoritmo deja afuera a personas reales. Cuando el centro sacó de la lista a **ES256**, que usa la curva P-256, las passkeys viejas siguieron firmando bien y el panel empezó a rechazarlas. Cada una se reemplaza registrando otra, no cambiando un dato en el panel.

## Para decidir sin ayuda

Caso ficticio. Un club de aeromodelismo acepta passkeys. Comprueba el tipo, el desafío, el origen, el RP ID y la firma. Pide verificación al navegador, pero no mira la bandera cuando vuelve la respuesta. En su página dice: «entrás con dos factores».

Antes del chequeo, escribí si esa frase se sostiene y qué cambiarías. La lectura no lo resuelve.

## Para llevarte

- Un código dice que alguien tiene el secreto o consiguió el código recién. No dice dónde se escribió.
- Una passkey firma el desafío y el origen. La firma vale si el servidor comprueba que son los suyos.
- Que la firma pase es una de ocho comprobaciones, no el resultado.
- La cuenta queda tan protegida como el camino más débil que siga abierto.

> **Fuente:** por qué un código escrito a mano no resiste el phishing y una respuesta atada al nombre del sitio sí, del §3.2.5 de la [SP 800-63B-4](https://pages.nist.gov/800-63-4/sp800-63b.html), del NIST, que solo se enlaza. Lo que una passkey no arregla, el riesgo del camino alternativo, la verificación como segundo factor y el retiro de algoritmos, de la [Passkey Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Passkey_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), adaptada: traducción, recorte y casos propios. El calendario de retiro de ES256 es una política de ese proyecto. La regla del navegador y su excepción, de los §§5.1.4 y 5.11 de [Web Authentication, nivel 3](https://www.w3.org/TR/webauthn-3/), del W3C, que solo se enlaza. El pedido de acelerar el cambio, del [aviso del NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security) del 3 de diciembre de 2026, dominio público en Estados Unidos.
