# Una fila que se pueda revisar

## La escuela La Cuerda (9 min)

Una lista de amenazas sirve si otra persona puede leer una fila, buscar la constancia y decir «sí» o «falta esto». Cada fila lleva cinco datos:

| Lugar | Categoría | Qué podría pasar | ¿Consta un control? | Qué falta preguntar |
|---|---|---|---|---|
| Código del diagrama | Una sola | Un hecho, con «podría» o en presente: quién hace qué | Sí, En parte o No consta, con su código | Una pregunta concreta |

Un **control** es algo que frena la amenaza o permite notarla. La cuarta columna habla del control, no de si la amenaza ocurrió:

- **Sí.** Una constancia dice que hay un control para ese hecho, en ese lugar. Anotá si alguien lo dijo o si se probó: no pesa lo mismo.
- **En parte.** La constancia cubre un pedazo. Escribí cuál queda afuera.
- **No consta.** Ninguna constancia habla de eso. No quiere decir que el control falte: quiere decir que no lo sabés.

Tres frases que arruinan una fila:

- **«Nos hackearon la lista.»** Da por ocurrido algo que solo podría pasar, y no dice qué.
- **«Nunca pasó.»** Que nadie lo haya visto no muestra un control. La fila queda.
- **«Poner una clave más larga.»** Es una medida. Primero se escribe qué podría pasar.

Una fila con «Sí» tampoco se borra. Si mañana cambia el sistema, alguien tiene que saber qué volver a comprobar.

**Caso ficticio.** La Cuerda es una escuela de guitarra. Esto es lo que consta:

- **A.** El alumno pide su clase por la página, con nombre y correo. No tiene cuenta.
- **B.** El programa guarda los pedidos en la agenda.
- **C.** Cada profesor entra con su cuenta y ve solo a sus alumnos. La secretaria lo probó ayer con dos cuentas.
- **D.** Cada noche se copia la agenda en un disco. Nadie probó recuperarla desde ahí.

Y estas son las filas que escribió un voluntario:

| N.º | Lugar | Categoría | Qué podría pasar | ¿Consta un control? |
|---|---|---|---|---|
| 1 | Agenda | Information disclosure | Un profesor ve los alumnos de otro | No consta |
| 2 | Agenda | Denial of service | La agenda se pierde y no se puede usar | Sí: hay una copia (D) |
| 3 | Página | Tampering | Hackearon la página | No consta |
| 4 | Alumno | Spoofing | Alguien pide una clase con el nombre y el correo de otro | No consta |

Revisalas sin ayuda. Hay filas para corregir y también para dejar. Para cada una, escribí tu decisión y en qué constancia te apoyás. Guardá tu hoja: el chequeo vuelve sobre este caso.

## Para llevarte

- Una amenaza es algo que podría pasar. Escribí un hecho por fila y clasificá ese hecho.
- La categoría sale de lo que se pierde, no de lo grave que suena.
- El diagrama dice dónde preguntar; las seis categorías, qué preguntar.
- «No consta» es una pregunta abierta. No prueba que esté mal ni que esté bien.

> **Fuentes:** adaptado de [Threat Modeling Process](https://community.owasp.org/Threat_Modeling_Process), secciones «Threat Analysis» y «Determine Countermeasures and Mitigation», de OWASP, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es), sobre distinguir la amenaza del control que la frena. Cambios: traducción, síntesis, las tres respuestas, el formato de la fila y el caso, que son propios.
