# El paso donde se juega todo

## Suponer que el mensaje es perfecto

En Introducción a la seguridad miraste un correo buscando qué no encajaba. Hacerlo ayuda, pero tiene un límite: a veces no hay nada para encontrar. El mensaje sale de la casilla verdadera, porque alguien entró en ella. O llama una voz igual a la que conocés.

Acá empezamos por ahí: **quien recibe el pedido lo cree**. La pregunta deja de ser «¿se va a dar cuenta?» y pasa a ser «si no se da cuenta, ¿qué pasa?».

Eso no depende de la persona, sino del **trámite** (*process*): los pasos que van desde el pedido hasta que algo se hace. La **acción dañina** es el paso que no querés que ocurra por un pedido falso: que salga la plata, que se entregue una llave, que cambie un acceso.

## Un caso resuelto

Caso ficticio. Un taller arregla relojes antiguos. A veces, a buscarlos va otra persona. Hoy se hace así:

```text
1. Llega un mensaje: «Soy quien dejó el reloj. Va a pasar mi sobrino a buscarlo»
        |
2. Camilo busca la ficha: el nombre y el modelo coinciden
        |
3. Camilo le entrega el reloj a quien llega       <-- acción dañina
        |
4. Camilo archiva la ficha
```

Para encontrar el problema alcanzan tres preguntas, en orden:

1. **¿Qué es lo que no querés que pase, y en qué paso pasa?** Que el reloj se lo lleve alguien a quien su dueña no mandó. Pasa en el 3.
2. **¿Quién puede hacer ese paso sin nadie más?** Camilo, solo.
3. **¿Qué mira para decidir, y quién lo trajo?** El nombre y el modelo. Los trajo el mismo mensaje.

La tercera es la que más se pasa por alto. El paso 2 parece un control, y lo es para una confusión: evita entregar el reloj equivocado. Contra un engaño no frena nada, porque compara el mensaje con datos que quien engaña ya conoce.

## El arreglo más chico

En la ficha hay un teléfono. La dueña lo escribió el día que dejó el reloj, antes de cualquier mensaje. El trámite cambia en un solo lugar:

> **2 bis.** Antes de entregar, Camilo llama al teléfono de la ficha y pregunta quién va a venir. Sin esa llamada, el reloj no sale. Lleva unos 5 minutos.

Ahora volvé a suponer lo peor: el mensaje es falso y Camilo lo cree. Llama igual, porque el trámite se lo pide siempre. Atiende la dueña y dice que no mandó a nadie. El reloj se queda.

Mirá qué cambió y qué no:

- **No le pedimos a Camilo que sospeche.** La llamada se hace con todos los pedidos, también con los que parecen buenos.
- **El dato que decide ya estaba.** El teléfono no lo trajo el mensaje. Si Camilo llamara a un número que viene en el mensaje, le contestaría quien lo escribió.
- **La barrera va antes del paso 3.** Avisarle a la dueña después de entregar sirve para enterarse, no para frenar.

Un paso que impide llegar a la acción dañina, aunque el pedido se crea, es una **barrera**. Lo que sigue es saber cuáles hay y cuándo una que parece firme no frena nada.

> **Fuente:** la idea de armar trámites que resistan un pedido falso, y de no apoyarse en que la gente detecte todos los mensajes, está adaptada de [Phishing attacks: defending your organisation](https://www.ncsc.gov.uk/guidance/phishing), del National Cyber Security Centre del Reino Unido, en inglés, «Why you need a multi-layered approach» y capa 2. Contiene información del sector público con licencia [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: traducción y síntesis. Las tres preguntas y el caso son propios.
