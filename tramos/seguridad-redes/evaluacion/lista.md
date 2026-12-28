# Lista para validarte Seguridad de redes y monitoreo

Esta es la rúbrica del tramo, escrita como casillas que se pueden observar. Usala después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** desde lo que escribiste o grabaste.
- **Con el examinador:** desde tus propias frases, copiadas del chat. Las casillas las marcás vos.

**Cómo marcar.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar al lado, en tu hoja, **la frase o la cuenta tuya que la muestra**. Una casilla sin frase no vale. Tampoco vale algo dicho en general, sin usar el caso.
3. Si tu respuesta es otra y los datos del caso la sostienen, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase afirma un hecho o una cuenta que los datos del caso desmienten, no marca la casilla, por bien escrita que esté. Tampoco si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, mostralo de nuevo en otro caso. Las predicciones son la excepción: pueden no haberse cumplido, si las escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿en qué creías saber más de lo que mostraste?

El estilo, el largo y la fluidez no suman.

**Niveles.** Un criterio queda **logrado** cuando están marcadas todas sus casillas de «Logrado», y **destacado** cuando además está la de «Destacado», hecha sin que nadie la pidiera. Si falta alguna de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro en destacado.

## 1. Escribir lo esperado antes de mirar · esencial

Logrado:

- [ ] Escribí qué pedidos tenían que pasar y cuáles no, antes de ver los resultados. <!-- c01 -->
- [ ] De cada pedido que tenía que pasar, dije qué fila de lo previsto lo permite. <!-- c02 -->
- [ ] Dije qué pedidos tenían que dar un aviso, y cuáles no. <!-- c03 -->

Destacado:

- [ ] Señalé un acceso o un aviso que hace falta comprobar y que ninguno de los pedidos de la ronda prueba. <!-- c04 -->

## 2. Ubicar las tres fallas · esencial

Logrado:

- [ ] Encontré la regla de más en el filtro y el pedido que la muestra. <!-- c05 -->
- [ ] Encontré qué tráfico no ve el sensor y el renglón o el lugar que lo explica. <!-- c06 -->
- [ ] Encontré por qué una alerta no llega, y en qué paso se corta. <!-- c07 -->
- [ ] En las fallas del sensor y de la alerta, cité dos datos que encierran el corte: dónde el pedido está y dónde ya no está. <!-- c08 -->
- [ ] Dije por qué las pruebas del sensor dieron bien aunque hubiera fallas. <!-- c09 -->

Destacado:

- [ ] Dije cómo hacer que una prueba del sensor note una de las tres fallas. <!-- c10 -->

## 3. Arreglar, predecir y volver a probar · esencial

Logrado:

- [ ] Escribí un arreglo para cada falla, y ninguno deja pasar algo que no estaba previsto ni corta algo que sí. <!-- c11 -->
- [ ] Antes de leer «Para comparar», escribí qué esperaba en cada ronda que pide el caso, y de dónde sale: la regla, el lugar del sensor o el script. <!-- c12 -->
- [ ] Con el dato nuevo, dije si acerté y, si no, qué suposición falló. <!-- c13 -->
- [ ] Dije algo que el dato nuevo no demuestra. <!-- c14 -->
- [ ] Nombré qué hay que volver a probar: algo permitido, algo prohibido y algo que tiene que avisar. <!-- c15 -->

Destacado:

- [ ] Dije cómo volvería atrás si un arreglo corta algo necesario. <!-- c16 -->

## 4. Contar el incidente con citas · esencial

Logrado:

- [ ] Conté los hechos en orden y cité la línea de cada uno. <!-- c17 -->
- [ ] Pasé las horas a la misma referencia y mostré la cuenta. <!-- c18 -->
- [ ] Uní registros distintos por un dato en común, como la dirección, el puerto o la hora, y lo nombré. <!-- c19 -->
- [ ] Dije algo que esos registros no alcanzan a decir. <!-- c20 -->

Destacado:

- [ ] Dije qué error habría cometido alguien que no revisara la hora, el préstamo o el lugar de la captura. <!-- c21 -->

## 5. Separar lo probado de la sospecha · esencial

Logrado:

- [ ] Clasifiqué las cinco frases, y ninguna línea del caso desmiente mi clasificación. <!-- c22 -->
- [ ] En las probadas y en las refutadas, cité la línea que lo muestra. <!-- c23 -->
- [ ] En las compatibles, di otra explicación que los datos también admiten. <!-- c24 -->
- [ ] Para una compatible, elegí un registro que la decidiría y dije por qué junta menos datos de personas que otro. <!-- c25 -->

Destacado:

- [ ] Reescribí una de las frases que no están probadas para que diga solo lo que muestran los registros. <!-- c26 -->

## 6. Usar ideas de dos tramos anteriores · esencial

Logrado:

- [ ] Contesté la pregunta de Redes de datos con las direcciones, los equipos o los paquetes del caso. <!-- c27 -->
- [ ] Contesté la pregunta de Introducción a la seguridad con un ejemplo del caso. <!-- c28 -->
- [ ] Contesté todas las partes de las dos preguntas. <!-- c29 -->

Destacado:

- [ ] Conecté una de las dos respuestas con una de las tres fallas o con el incidente, sin que la pregunta lo pidiera. <!-- c30 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Escribir lo esperado antes de mirar | 1, quién usa cada servicio; 2, qué se alcanza. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15, la tabla de pruebas |
| 2. Ubicar las tres fallas | 4 y 5, reglas de entrada y de salida; 8, qué pasa por el sensor. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 7, qué ve cada lugar; 12 y 13, reglas y excepciones; 15, los cinco pasos |
| 3. Arreglar, predecir y volver a probar | 4, antes y después. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 13, qué se pierde al callar; 15, probar todo de nuevo |
| 4. Contar el incidente con citas | 8, flujos; 9, préstamos, consultas y zonas horarias. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 7, relojes y zonas |
| 5. Separar lo probado de la sospecha | 9, qué prueba cada registro; 14, qué se escribe de una alerta. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 10, qué prueba el tráfico cifrado |
| 6. Usar ideas de dos tramos anteriores | Los números de clase están en «Para comparar» del caso |

Los casos no piden calcular una línea de base, comparar respuestas de ARP o leer la configuración de un túnel. De eso, el examen de verdadero o falso mira lo que enseñan las clases que te pide el tramo, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen del [plan del tramo](../tramo.json). Su evaluación sin ayuda pide escribir qué se espera, encontrar tres fallas, repararlas, explicar un incidente, separar lo probado de la sospecha y contestar preguntas de dos tramos anteriores.
- Los tres niveles y la regla de calificar solo lo que se muestra son los de las rúbricas de los desafíos ([guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar una seguridad falsa. Es la regla del kit de validación de la misma guía, sección 10.
