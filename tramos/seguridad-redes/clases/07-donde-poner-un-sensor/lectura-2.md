# Primero las preguntas

## El segundo sensor no es el segundo mejor

Se puede empezar por «¿dónde conecto esto?». Conviene empezar por «¿qué vamos a querer saber cuando algo salga mal?». Las preguntas se escriben antes, y después se busca qué lugar contesta cada una.

Caso ficticio. Una fábrica de campanas tiene cinco preguntas y tres lugares posibles:

| Pregunta | `fundicion` | `patio` | `calle` |
| --- | --- | --- | --- |
| 1 | sí | sí | |
| 2 | sí | sí | |
| 3 | sí | | |
| 4 | sí | sí | |
| 5 | | | sí |

Hay presupuesto para dos sensores. `fundicion` contesta cuatro. ¿Y el otro? `patio` contesta tres, y `calle`, una sola. Pero las tres de `patio` ya las contesta `fundicion`. El par `fundicion` y `patio` llega a cuatro; `fundicion` y `calle`, a cinco.

El segundo se elige por **lo que suma**, no por lo que contesta solo. Con pocos lugares, lo más seguro es escribir todos los pares y contar.

Que dos lugares contesten lo mismo no es inútil. Si uno falla o pierde paquetes, el otro sirve para notarlo. Es otra razón para ponerlo, y se escribe como tal.

Lo que ningún sensor elegido contesta **también se anota**. «No vemos lo que se mandan dos equipos de la misma subred» es una frase incómoda y muy útil: evita que alguien lea el silencio como tranquilidad.

## Qué se guarda de lo que pasa

Del mismo paquete se pueden guardar cosas muy distintas:

| Registro | Qué queda | Qué se pierde |
| --- | --- | --- |
| **Flujos** | Un renglón por conversación: direcciones, puertos, protocolo, inicio, fin, paquetes y bytes | Los flags de TCP (`SYN`, `RST`…), en el formato de este tramo, y el contenido |
| **Cabeceras** | Lo que agregan IP y TCP a cada paquete, con sus flags | El contenido |
| **Contenido** | Todo el paquete | Nada, pero si iba cifrado se guarda cifrado |

La regla es buscar **el registro más chico que contesta la pregunta**. «¿Quién le habló a esta dirección?» se contesta con flujos. «¿Rechazaron la conexión?» necesita el flag `RST`, así que pide cabeceras.

**Completá una razón.** Alguien propone guardar el contenido del lado de afuera, donde todo va por un túnel, «para poder leerlo si pasa algo». Terminá la frase en tu hoja: «Aunque sobre disco, no serviría para eso, porque…».

## El costo de guardar de más

El primer costo es el lugar. Supongamos, con números inventados, que en `fundicion` un día pesa 20 GB con contenido, 1,2 GB en cabeceras y 0,02 GB en flujos. En un disco de 60 GB entran tres días de contenido o más de ocho años de flujos. Si un problema se descubre a los tres meses, los tres días de contenido ya no están.

El segundo costo es para las personas. Un registro de quién le habló a quién, y a qué hora, cuenta bastante sobre alguien aunque no tenga una sola palabra de lo que dijo. El RFC 6973 define **minimizar los datos** como recolectar, usar, mostrar y guardar solo lo necesario para una tarea: lo que no se junta no se puede usar mal ni filtrar. También nombra el **uso secundario**: usar datos de alguien, sin su consentimiento, para algo distinto de aquello por lo que se juntaron. Una captura hecha para arreglar una falla, revisada después para ver a qué hora llega cada uno, es eso.

## El renglón que justifica un registro

Por cada registro se escriben cuatro cosas:

1. **Qué** se guarda y en qué lugar.
2. **Cuánto tiempo.**
3. **Para qué**, con las preguntas que contesta.
4. **Quién lo lee**, por puesto.

El plazo sale de cuánto se puede tardar en hacer la pregunta. La guía del centro de ciberseguridad del Reino Unido, el NCSC, recomienda en general seis meses como mínimo para lo que contesta preguntas sobre un incidente, porque muchos se descubren tarde. Con flujos eso suele costar poco. Lo que sirve para arreglar una falla de esta semana puede durar una.

Si un renglón no puede completar el «para qué», ese registro sobra. Si una pregunta no aparece en ningún renglón, falta algo o es un punto ciego declarado.

Qué obliga o prohíbe la ley donde trabajes es otra pregunta, y esta clase no la contesta.

> **Fuente:** partir de las preguntas, los seis meses y limitar quién lee, de los pasos A y B de [Introduction to logging for security purposes](https://www.ncsc.gov.uk/guidance/introduction-logging-security-purposes), del National Cyber Security Centre del Reino Unido, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Cambios: paráfrasis en español. Minimizar los datos y el uso secundario, de los §§6.1 y 5.2.3 del [RFC 6973](https://www.rfc-editor.org/rfc/rfc6973.html), que solo se enlaza. El caso, las tablas y los números son propios.
