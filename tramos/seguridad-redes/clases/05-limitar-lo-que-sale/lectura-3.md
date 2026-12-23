# Lo que la lista deja sin resolver

## Preguntar un nombre también es mandar algo

Una consulta de DNS sale de la red con un texto adentro: el nombre por el que se pregunta. Un programa puede poner ahí un dato, partido en muchas consultas. Por eso el DNS se limita como cualquier otra salida.

Hay varios caminos, y cada uno se frena en otro lugar. Esta tabla es del taller de barriletes, con el router y el proxy de la lectura 1:

| Camino | Por dónde sale | Qué lo frena |
| --- | --- | --- |
| DNS común, a un servidor de afuera | UDP 53 o TCP 53 | el router: solo deja llegar al DNS del taller |
| DNS cifrado con TLS | TCP 853 | el router, por la política |
| DNS adentro de HTTPS | 443, como cualquier página | directo, el router; por el proxy, la lista de nombres |
| DNS común, **al servidor del taller** | permitido | nada de lo anterior |

La última fila es la que se olvida. El servidor del taller recibe la pregunta y, si no sabe la respuesta, va a buscarla afuera. El dueño del nombre por el que se preguntó la recibe igual, con un intermediario. Elegir el servidor no limita **qué** se pregunta. Lo que se gana es un solo lugar donde anotar las consultas y poner un límite.

Acá hay un límite que conviene. Quien busca la dirección de `api.modelo.example` es el proxy, no el equipo `agente`. Ese equipo necesita un solo nombre, el del proxy. Entonces el servidor del taller puede contestarle **solo nombres internos** y no preguntar afuera por él.

## Un destino permitido sigue siendo una salida

El taller permite `correo.barriletes.example`. Con esa cuenta el agente manda presupuestos a quien le escriba, así que también puede mandar la lista de clientes a quien se la pida. Para el proxy los dos envíos son iguales: mismo nombre, mismo puerto, contenido cifrado. Puede notar que uno pesa mucho más. No puede saber por qué.

La lista contesta **a dónde**. No contesta **qué**, ni **con qué permiso**. Eso se limita en otro lado:

- **Qué hay para mandar.** Si la lista de clientes no está al alcance de ese equipo, no sale desde ahí.
- **Qué puede hacer la cuenta.** Una que lee mensajes y guarda borradores no puede enviar. El que envía es otro.
- **Quién confirma.** Una persona mira el destinatario y el texto, completos, antes de que salga.
- **Cuánto y cuándo.** Un tope de tamaño, o un aviso si algo sube mucho a una hora rara. Avisa; no siempre llega a tiempo, y lo chico no se nota.

Un agente que lee textos ajenos, alcanza datos privados y puede comunicarse hacia afuera junta las tres condiciones de la *lethal trifecta*. Limitar los destinos achica la tercera. No la elimina mientras quede uno por donde se pueda mandar algo.

## Qué puede decir un registro

Con la lista puesta, los rechazos se anotan. Un rechazo prueba que algo **intentó** salir y no pudo por ahí. No dice quién lo quiso: puede ser un mensaje engañoso o un programa mal configurado. Y que no haya rechazos no prueba que la lista esté bien: puede faltar una tarea que todavía no tocó, o puede haber una línea de más.

Por eso la prueba lleva las dos partes: pedidos que **tienen que pasar** y pedidos que **tienen que fallar**. Una lista vacía rechaza todo lo peligroso, y no sirve.

## Para decidir sin ayuda

Caso ficticio. Un taller de cestos de mimbre tiene un equipo donde un agente lee mensajes. El router deja llegar solo al proxy y al DNS del taller. El proxy permite el modelo y `planillas.example`, un servicio donde cualquiera puede abrir una cuenta y compartir planillas. El taller guarda ahí sus pedidos. Alguien dice: «el agente solo llega a nuestro servicio de planillas, así que los datos no salen del taller».

Antes del chequeo, escribí qué control conviene mirar primero y por qué la lista no lo puede resolver. La lectura no lo contesta.

## Para llevarte

- Un filtro que solo mira lo que entra no frena lo que empieza adentro. También la salida se descarta por defecto.
- El proxy decide por nombre y puerto. El router obliga a usarlo.
- La lista sale de las tareas. El registro ayuda a precisarla y no da permiso.
- Una dirección cambia y se comparte. Por eso corta lo necesario y deja pasar lo que no.
- Por un destino permitido puede salir un dato. Eso se limita con lo que el equipo alcanza, los permisos de la cuenta y una confirmación.

> **Fuente:** los puertos del DNS cifrado, limitar a qué servidores se pregunta y el paso de datos adentro de consultas, de los §§4.2.1, 4.2.2 y 4.2.4 de [SP 800-81r3](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-81r3.pdf), del NIST. Que quien recibe el pedido `CONNECT` es quien se conecta, del §9.3.6 de [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html). Las dos solo se enlazan. El menor permiso para la cuenta, la confirmación de una persona y las tres condiciones, de [LLM01:2026 Prompt Injection](https://genai.owasp.org/llm2026/llm012026-prompt-injection/), del OWASP GenAI Security Project, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es); cambios: paráfrasis en español. Que el servidor del taller conteste solo nombres internos, los casos y las tablas son propios.
