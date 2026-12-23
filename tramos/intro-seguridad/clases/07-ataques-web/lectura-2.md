# Dos recorridos (8 min)

**Caso ficticio.** La ferretería El Alero recibe dos búsquedas del catálogo. Una persona busca «lima», otra busca «lija». En ambos casos hay que pedir a la base de datos que devuelva los productos cuyo nombre coincide con el valor elegido.

Una **consulta** (*query*) es un pedido a la base de datos. SQL es un lenguaje para expresar pedidos como ese. En una hoja, trazá dos columnas:

| Trabajo acordado | Valor enviado por la persona |
| --- | --- |
| Buscar por nombre | lima |
| … | lija |

Completá la segunda fila. Después tapá la columna derecha. Deberías poder describir todo el trabajo aunque desconozcas la palabra. Ahora tapá la izquierda: «lija» por sí sola no te dice si había que buscar, contar o reservar productos.

El riesgo de **SQL injection** (inyección SQL) aparece cuando un dato aportado por alguien puede convertirse en parte de las instrucciones que interpreta la base. La consecuencia podría ser una consulta distinta de la prevista, incluso una que revele información privada. No hace falta reconocer palabras raras para explicar el problema. Lo importante es quién fija el trabajo.

En una **consulta parametrizada** (*parameterized query*), el programa fija la estructura de la instrucción y entrega por separado los valores que ocupan los lugares previstos. Así, para esa búsqueda, la palabra ocupa el lugar de un dato y no decide qué operación se realiza. Las dos columnas del papel representan esa separación; dibujarlas no prueba que la tienda la implemente.

**Completá la razón.** La tienda documentó que el nombre debe tener entre dos y cuarenta letras. Un equipo propone dar por resuelta la separación con esa regla. Antes de seguir escribí: «Conozco … sobre el nombre. Para saber cómo lo recibe la base, todavía necesito …».

Guardá esa razón para contrastarla con la explicación del segundo caso del chequeo. Conservá el dibujo. En la hoja siguiente la misma palabra va a cambiar de destino.

**Fuentes.** OWASP Developer Guide, [Acceso Seguro a Bases de Datos](https://devguide.owasp.org/es/04-design/02-web-app-checklist/03-secure-database-access/), parametrización, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). OWASP Top 10 Proactive Controls, © OWASP Foundation 2024, [C3: Validate all Input & Handle Exceptions](https://top10proactive.owasp.org/the-top-10/c3-validate-input-and-handle-exceptions/), “Threats” y “Implementation” (en inglés), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Síntesis y adaptación al castellano llano. Casos y consignas propios.
