# Cerrar por destino y por contenido

Para comparar con tu tabla: escrito al revés, el filtro ve otras letras y lo deja pasar. Quien lo recibe lo da vuelta y lo lee.

## Dos límites distintos

Volvé a las tres preguntas. Cada respuesta que sea «lo eligió el modelo» es algo que se puede sacar de sus manos:

| | Qué hace el programa | Ejemplo |
| --- | --- | --- |
| **Por destino** | Pone él a quién va, con un dato que el texto ajeno no puede cambiar | Contesta a quien mandó el correo que se atiende, diga lo que diga el modelo |
| **Por contenido permitido** | Manda solo valores que conoce: una lista, un número de pedido que existe | A la empresa de envíos le llegan la dirección y el día. Las «notas» que agregó el modelo, no |

Con el destino fijo todavía puede viajar cualquier texto. Con el contenido cerrado y el destino libre, alguien recibe algo que no le tocaba. Por eso se miran los dos.

En los enlaces y las imágenes, destino y contenido van juntos en la dirección. Lo más firme es que la arme el programa con partes conocidas: su sitio, una página de la lista y un número que existe. Si la escribió el modelo, se compara **entera** con las que el programa podría armar. Mirar cómo empieza no sirve: `https://editorial.example.imagenes.example/` empieza con `https://editorial.example` y va a otra computadora. Y una dirección del sitio propio con un agregado al final lleva el agregado.

## Un mensaje de error también habla

Un programa que falla suele contar qué recibió: «no existe el cliente 555-0142». Si ese aviso va a otra empresa, a una pantalla pública o a quien escribió, repite lo que mandó el modelo. Para arreglar el problema suele alcanzar con qué parte falló y un número de caso. El detalle completo se guarda adentro.

## Qué dice OWASP

La guía de seguridad de agentes propone tratar lo que escribe el modelo como el pedido de un cliente en el que no se confía, y revisarlo en un orden fijo, afuera del modelo. Uno de los pasos se llama **Destination**. Pide que el texto del modelo no haga salir pedidos por sí solo, como pasa con las imágenes. También, que las herramientas lleguen solo a destinos aprobados y que no viaje lo que el destinatario no puede recibir. En la práctica vas a leer los seis pasos.

Un control de red hace otra parte. En Seguridad de redes y monitoreo 5 se limita a qué destinos llega un equipo. Si el destino está permitido, ese control lo deja pasar y no pregunta qué viaja ni quién lo eligió.

## Lo que no se cierra del todo

Un agente que atiende personas tiene que poder contestar. Si el texto de la respuesta es libre, puede llevar cualquier cosa que el modelo haya visto. Quedan dos caminos, y los dos cuestan algo:

- **Que no lo vea.** Lo que el modelo no recibió no lo puede escribir. ¿Qué tarea necesitaba ese dato?
- **Que otra persona mire antes de mandar.** ¿Quién, cuántas veces por día y con qué datos a la vista?

Una lista cerrada también deja algo. Si el modelo elige entre cuatro valores, la elección misma puede decir algo. Es mucho menos que un texto libre, y no es cero.

Y siempre se miran dos columnas: lo que dejó de salir y lo legítimo que sigue saliendo.

## Para llevarte

- Una salida es cualquier punto donde lo que escribió el modelo llega a otra computadora o a otra persona, se llame como se llame.
- Preguntá quién recibe, quién eligió ese destino y quién eligió lo que viaja.
- Un filtro que busca el dato encuentra una forma de escribirlo. Un límite por destino y por contenido no necesita reconocerlo.
- Decí qué salida queda abierta, y por qué.

> **Fuente:** los pasos y lo que pide «Destination» están adaptados de «Output Validation Pipeline», en la [AI Agent Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/AI_Agent_Security_Cheat_Sheet.html), de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. La tabla y los ejemplos son propios.
