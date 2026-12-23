# La página del día (8 min)

**Caso ficticio.** El Alero planea mostrar «Buscaste: lija» arriba de los resultados. Esta vez la palabra viaja hacia el navegador (*browser*), el programa que interpreta la página. Su trabajo no es buscar en la base de datos.

En una página escrita en HTML hay partes que organizan el documento y partes que leés como texto. La palabra de la búsqueda debe aparecer como texto común dentro de un párrafo. No le corresponde definir la estructura ni dar órdenes al navegador.

Un ataque de **cross-site scripting** (XSS, secuencias de comandos entre sitios) puede hacer que el navegador ejecute código no deseado como parte de la página. El daño puede recaer sobre quien la lee, aunque otra persona haya aportado el contenido. Ver una frase inesperada no demuestra por sí solo que se haya ejecutado código.

El **output encoding** (codificación de salida) representa los datos de manera adecuada al lugar donde se van a usar. Para el texto simple de nuestro párrafo, al preparar la página se usa una rutina probada de codificación para texto HTML. Así los caracteres especiales del valor se leen como texto y no como parte de las instrucciones de la página. No se trata de esconder palabras ni de cifrarlas. No extiendas esa receta a enlaces, código o contenido con formato: cambió el uso.

**Decidí sin guía.** En otra tienda ficticia, una nota escrita por el comprador aparece en el párrafo de un comprobante que lee su representante. El equipo ya documentó cómo guarda la nota y cómo decide quién puede ver el comprobante. Elegí qué constancia falta para justificar que la nota se leerá como texto. Defendela con un dibujo y explicá qué parte de la decisión seguiría abierta si solo te dieran un comprobante impreso.

## Para llevarte

- Para entregar un dato privado importan la persona, la acción y el objeto.
- Al consultar, una cosa es decidir la operación y otra aportar un valor.
- Al mostrar, importa el lugar donde el navegador va a interpretar ese valor.
- Una regla escrita describe una intención. Para afirmar qué pasó en un caso hace falta evidencia de ese caso.

**Para el chequeo.** Python Software Foundation, [urllib.parse, apartado quote](https://docs.python.org/es/3/library/urllib.parse.html#urllib.parse.quote), solo enlace. Compará el tratamiento de los caracteres de un dato cuando cambia su destino.

**Fuentes.** OWASP Developer Guide, [Codificar y Escapar Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/04-encode-escape-data/), §§1–2, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). OWASP Top 10 Proactive Controls, © OWASP Foundation 2024, [C3: Validate all Input & Handle Exceptions](https://top10proactive.owasp.org/the-top-10/c3-validate-input-and-handle-exceptions/), “Threats” y “Implementation” (en inglés), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Síntesis y adaptación al castellano llano. Casos y consignas propios.
