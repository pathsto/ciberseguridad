# Elegir el registro que falta, no todos (8 min)

Ya sabés separar lo probado de lo que falta. Ahora hay que decidir si conviene conseguirlo, y de dónde.

## Tres saltos que se hacen sin querer

| Lo que hay | Lo que se escribe de más | Qué lo decidiría |
| --- | --- | --- |
| Muchos bytes de ida | «Subió un archivo» | El registro del programa que mandó, o el del servidor que recibió |
| Una cuenta en un registro | «Lo hizo esa persona» | Quién estaba en el equipo: turnos, o la propia persona |
| Un tamaño casi igual al de un archivo | «Mandó eso y nada más» | Qué otros programas usaron esa conexión |

En los tres, la primera columna es una buena pista. El error es saltear la palabra «compatible».

## El dato antes de cifrar

Un sensor mira desde afuera. El propio equipo está en otra posición: sabe qué archivo mandó antes de que se cifre. El registro de **un programa**, como el de copias, puede decir el nombre, la hora y si el servidor aceptó. El servidor que recibe también puede saberlo.

Para elegir entre varios registros, tres preguntas, en este orden:

1. **¿Qué afirmación quiero decidir?** Escribila antes de mirar opciones.
2. **¿Qué registro la contesta?** Si no la contesta, no importa cuánto junte.
3. **De los que la contestan, ¿cuál trae menos datos de personas?** Menos equipos, menos campos y menos días. Lo que no se junta no se puede filtrar ni usar para otra cosa.

> **Solo consulta:** los programas que miran en el propio equipo, antes de cifrar, en el [§4.1.1 de RFC 8404](https://www.rfc-editor.org/rfc/rfc8404.html#section-4.1.1). Juntar solo lo necesario, en el [§6.1 de RFC 6973](https://www.rfc-editor.org/rfc/rfc6973.html#section-6.1). En inglés. Paráfrasis; las tres preguntas son propias.

## Descifrar en el medio

Hay otra opción: un equipo que corta la conexión, la descifra, la mira y la vuelve a cifrar. Para que los navegadores no protesten, hay que instalar en cada equipo un certificado de autoridad propio, el que firma por todos los sitios.

| | Registro de un programa | Descifrar en el medio |
| --- | --- | --- |
| Qué junta | Los campos elegidos de ese programa | Todo lo que pasa: contraseñas, mensajes, turnos médicos |
| Qué hay que cambiar | La configuración de un programa | La confianza de todos los equipos |
| Si alguien entra ahí | Ve esos campos | Puede leer y cambiar el tráfico de todos |
| Quién comprueba al servidor | El propio equipo | El aparato del medio. El equipo solo comprueba al aparato |
| Qué sigue sin contestar | Lo que ese programa no anota | Quién estaba en el teclado, o si el archivo todavía se puede abrir |

Hay organizaciones que lo hacen después de evaluar el riesgo, a veces porque necesitan revisar contenido. CISA, la agencia de ciberseguridad de Estados Unidos, avisa que muchos de esos productos no comprobaban bien el certificado del servidor, y que quien usa el equipo no se entera. Para contestar una pregunta sobre **un** archivo de **un** equipo, casi siempre hay algo más chico.

> **Solo consulta:** [HTTPS Interception Weakens TLS Security](https://www.cisa.gov/news-events/alerts/2017/03/16/https-interception-weakens-tls-security), de CISA, de 2017, en inglés. Paráfrasis. La comparación con el registro de un programa es propia.

## Para decidir sin ayuda

**Caso ficticio.** En la fábrica de letreros, un cliente dice que nunca recibió el boceto. El flujo muestra 2 MB de ida, a la hora correcta, hacia el servicio de envíos. La jefa propone descifrar el tráfico de toda la fábrica «para que no vuelva a pasar».

Antes del chequeo, escribí qué afirmación hay que decidir, qué registro la contesta y qué le dirías a la jefa.

## Para llevarte

- Probada: una línea lo muestra. Compatible: una línea apunta a eso y admite otra explicación. Sin evidencia: ninguna habla de eso.
- Que nada contradiga una idea no la convierte en una pista.
- Con ECH, el nombre que se ve puede ser el del proveedor. Con un proxy, el origen que se ve puede ser el del proxy.
- Primero la pregunta, después el registro que la contesta con menos datos de personas.
