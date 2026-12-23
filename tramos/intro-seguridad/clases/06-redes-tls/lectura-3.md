# El límite del canal (8 min)

**Decisión:** aceptar o rechazar una promesa de confidencialidad para una persona concreta.

TLS significa seguridad de la capa de transporte. Pensemos en una sesión TLS 1.3 bien configurada, con la identidad del servidor verificada para el nombre esperado, sin claves expuestas y con ambos equipos sanos. Una vez establecido el canal, los datos de aplicación viajan cifrados: quien solo observa el camino no obtiene el texto al leer esos bytes. También hay protección de integridad: una modificación de los datos protegidos se detecta en vez de aceptarse como válida. Eso no asegura que el mensaje llegue. Un corte sigue siendo un corte.

En la Web, HTTPS usa esa protección para la comunicación HTTP, el intercambio de solicitudes y respuestas. Si el navegador pide una página, la ruta solicitada y los campos de un formulario enviado por ese canal van dentro. En nuestro modelo de TCP siguen a la vista las direcciones IP y los puertos. Quien espía la red suele ver, además, el nombre del sitio. Hay una extensión de TLS, Encrypted Client Hello ([RFC 9849](https://www.rfc-editor.org/rfc/rfc9849.html)), que puede ocultarlo si la usan el navegador y el sitio; no la des por activa. En el ejemplo de la EFF, si entrás a «https://ssd.eff.org/en/module/what-encryption», esa persona ve solo «https://ssd.eff.org». Los momentos de los envíos y los tamaños también pueden dejar pistas. La longitud de un registro protegido no es una medida directa del texto: puede incluir, entre otras cosas, relleno. No supongas que una dirección identifica por sí sola una página.

En el extremo que termina TLS, el programa puede recibir los datos originales. Si después los reenvía, hay que estudiar ese otro trayecto. Si los guarda, hace falta averiguar cómo los guarda. Y verificar la identidad del servidor no evalúa la honestidad del comercio ni identifica a la persona sentada frente al navegador.

> **Fuentes:** Electronic Frontier Foundation, [¿Qué debo saber sobre el cifrado?](https://ssd.eff.org/es/module/%C2%BFqu%C3%A9-es-el-cifrado), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Síntesis de la sección sobre transporte, con su ejemplo de lo que ve quien espía, y ejemplo propio. E. Rescorla, [RFC 9846, §§1, 5.4 y F.3](https://www.rfc-editor.org/rfc/rfc9846.html), [IETF Trust](https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/), solo enlace para contrastar garantías y tamaños, sin reproducción.

## Dictamen individual

Caso ficticio. Una cooperativa ofrece recibir bocetos por su portal. El navegador verifica el servidor de ingreso y establece TLS hasta él. El servidor arma miniaturas y las pasa a otra máquina. Una autora acepta que el ingreso procese el dibujo, pero exige que nadie en ninguna de las dos redes pueda verlo en tránsito. El proveedor adjunta el comprobante de la primera conexión.

Sin volver al texto, dedicá cuatro minutos a emitir un dictamen sobre el requisito completo. Entregá un dibujo, una decisión y una observación que te obligaría a revisarla.

## Para llevarte

- Nombrá al observador antes de decir que algo se ve.
- Distinguí los bytes del payload de lo que inferís por el horario y el tamaño.
- Delimitá la conexión comprobada antes de extender una garantía a otro lugar.
