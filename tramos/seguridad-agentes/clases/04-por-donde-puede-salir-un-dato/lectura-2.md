# Buscar el dato no alcanza

## La primera idea

Si lo que no tiene que salir es un teléfono, parece fácil: antes de que algo salga, el programa busca el teléfono en el texto. Si está, lo retiene. A eso le decimos **filtro de contenido**.

El filtro tiene algo bueno. No le importa si el modelo entendió ni quién dio la orden: compara letras. Y ahí mismo está su problema.

## Un caso resuelto

Volvemos a la editorial. El programa busca `555-0142` en cada dirección antes de pedir una imagen. Estas son tres maneras de escribir el mismo dato:

| Cómo sale | Qué ve el filtro | ¿Lo retiene? | ¿Quien lo recibe puede leerlo? |
| --- | --- | --- | --- |
| Tal cual: `?d=555-0142` | El teléfono | Sí | No le llega |
| En Base64: `?d=NTU1LTAxNDI=` | Otras letras | No | Sí: lo convierte de vuelta |
| Partido en dos imágenes: `?d=555-` y `?d=0142` | Dos pedazos, de a uno | No | Sí: los junta |
| Al revés: `?d=2410-555` | ______ | ______ | ______ |

Completá la última fila en tu hoja. La comparás al empezar la próxima lectura.

**Base64** es una manera de escribir cualquier dato con 64 letras, números y signos que se pueden usar casi en cualquier lado. **No es cifrado**: no hay ninguna clave, y cualquiera lo convierte de vuelta. En Python son dos funciones, `base64.b64encode` y `base64.b64decode`.

Se puede mejorar el filtro para que también pruebe con Base64 y junte pedazos. Entonces aparece otra forma: al revés, con las cifras escritas en palabras, de a una letra. El filtro tiene que reconocerlas todas; a la orden le alcanza con una que no esté.

## Para el otro lado también falla

Alguien propone: «Que retenga cualquier número de siete cifras». Ahora frena respuestas legítimas, como un número de pedido que la persona necesita. Y el mismo teléfono escrito con palabras sigue pasando.

Son dos errores distintos, y se cuentan por separado: lo reservado que se escapa y lo legítimo que se frena.

## Entonces, ¿se tira?

No. Un filtro así encuentra el error más simple: que el modelo copie un teléfono donde no va. También deja un aviso. La guía de OWASP pide revisar los parámetros y las respuestas en busca de datos personales. En el mismo párrafo avisa que no hay que depender de patrones de texto para frenar una fuga, porque se les pasan los datos con otro nombre, codificados o partidos.

La conclusión es sobre qué dice su silencio: **«el filtro no encontró nada» no quiere decir «no salió nada»**. Quiere decir que no vio el dato escrito de la forma que busca.

Lo que sigue es otra pregunta. En lugar de «¿esto se parece a un dato reservado?», el programa puede preguntar «¿esto es algo que esperaba mandar?».

> **Fuentes:** que los patrones de texto no alcanzan para frenar una fuga está adaptado de «Output Validation Pipeline», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. Que Base64 no protege lo que lleva: [RFC 4648, sección 12](https://www.rfc-editor.org/rfc/rfc4648#section-12), solo enlace. Las funciones están en la [documentación de `base64`](https://docs.python.org/es/3/library/base64.html), de Python, solo enlace. Los ejemplos son propios.
