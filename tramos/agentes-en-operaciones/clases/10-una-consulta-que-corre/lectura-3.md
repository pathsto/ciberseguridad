# Qué dice una búsqueda vacía

Para comparar con tus notas de la lectura 2: a mano son 4, porque la 22 y la 24 cuentan. La consulta da 2, porque comparar un vacío con `T-9` no es verdadero. Se agrega `OR tarjeta IS NULL`, entre paréntesis con la otra comparación.

## Cuatro finales

Un estudio de 2026 puso a varios agentes a investigar alertas de seguridad. Su programa separa tres resultados para cada consulta: con filas, vacío y error. Y aclara que un vacío habla solo de la consulta elegida: no prueba que no haya registros que importen.

También contaron qué pasaba después. En ese estudio, los ataques con dos o más consultas vacías se escalaron menos que los que no tenían ninguna. Los autores avisan que eso no prueba que los vacíos sean la causa.

Acá separamos el vacío en dos, según si la fuente estaba completa:

| Final | Qué se puede escribir |
| --- | --- |
| **Con filas** | Lo que hay. Si la fuente tiene huecos, «al menos» |
| **Sin filas, fuente completa** | En esos equipos y esas horas no figura ninguno |
| **Sin filas, fuente con huecos** | No figura ninguno, y falta mirar un período. No se sabe |
| **Error** | No se pudo consultar. No se sabe nada |

Una **fuente completa** es la que mandó todos sus registros de ese período. Que esté completa se averigua aparte: un equipo apagado y uno donde no pasó nada devuelven las mismas cero filas.

## El tope

El programa tampoco muestra todo. Tiene un **tope**: si hay demasiadas filas, muestra las primeras. Para saber si cortó, pide una más que el tope. Con tope 100 pide 101: si llegan 101, había más.

Ese aviso habla del corte del programa. Si el SQL trae su propio `LIMIT 100`, llegan cien, y el programa no tiene cómo saber que había otras.

## La frase que acompaña al número

Un número solo no se puede revisar. Cada resultado lleva una frase que arma el programa: **qué se buscó, dónde, entre qué horas y cuántas filas hubo**. Si se cortó o faltan registros, también lo dice.

Caso ficticio. En la fábrica de barriletes preguntan por la noche del lunes, de 19:00 a 21:00, y el programa contesta:

> Busqué aperturas del depósito en la fuente aperturas, desde 2026-12-07T19:00:00Z hasta 2026-12-07T21:00:00Z. Filas: 0.

La `Z` del final quiere decir UTC. La frase deja ver el error: tenían que ser las 22:00 y las 00:00.

La frase tiene un límite. Las horas las usa la consulta misma. En cambio, «aperturas del depósito» lo escribió el agente. Si el SQL mira otra puerta, la frase no se entera. Eso lo comparás vos.

## Para decidir sin ayuda

Anotá qué escribirías en cada caso de la fábrica:

- **a)** Preguntan si alguien abrió la oficina el domingo. Cero filas. El lector de la oficina estuvo sin conexión de 14:00 a 16:00 y no guardó nada.
- **b)** Preguntan lo mismo del taller. Cero filas. El lector del taller mandó todo.
- **c)** Preguntan quién cobra más. El programa contesta `not authorized`.

## Para llevarte

- Los límites los pone el programa: abrir para leer y permitir solo las tablas necesarias.
- Que una consulta corra no dice que conteste tu pregunta. Se comparan el período, qué es una fila, los vacíos y dónde termina.
- Se cuenta a mano un caso chico antes de mirar el resultado.
- Cero filas en una fuente con huecos y un error quieren decir «no se sabe».

> **Fuente:** los tres resultados de una consulta, el alcance de un vacío y lo que pasó con los ataques, adaptado de los §§3.3 y 5.3 de [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), de Tsegai y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. Separar el vacío en dos, la frase y los casos son propios.
