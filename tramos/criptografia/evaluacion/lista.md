# Lista para cotejar Criptografía aplicada

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste, corriste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase, la prueba, la salida o la cuenta tuya que la muestra**. Una casilla sin eso no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase dice algo que el programa o los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

<!-- con-niveles
**Si hacés solo lo esencial:** elegí el par A y A2. B y B2 son para la versión completa. Si algo queda en «todavía no», no sigas con B: repasá y pedile a tu asistente un caso nuevo y su variante sobre las clases 1, 5, 6, 7, 8, 9, 11 y 12, con los mismos seis criterios. O esperá unas semanas y volvé a resolver A y A2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.
-->

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Leer el programa y decir qué promesa rompe · esencial

Logrado:

- [ ] Encontré por lo menos dos fallas distintas del programa, y de cada una señalé la línea que la causa o lo que falta. <!-- c01 -->
- [ ] De cada una dije qué promesa del caso rompe. <!-- c02 -->
- [ ] De cada una dije qué haría alguien para aprovecharla, sin suponer que adivina una clave o rompe el algoritmo. <!-- c03 -->
- [ ] Nombré una decisión bien tomada y qué evita. <!-- c04 -->

Destacado:

- [ ] Encontré todas las fallas que nombra «Para comparar» antes de leerlo y antes de correr nada. <!-- c05 -->

## 2. Escribir la prueba que tiene que fallar · esencial

Logrado:

- [ ] Antes de tocar el programa, escribí una prueba por cada falla que encontré, o dije qué línea la delata y por qué ningún resultado la muestra. <!-- c06 -->
- [ ] Cada prueba tiene un control que tiene que pasar, y cambia una sola cosa respecto de ese control. <!-- c07 -->
- [ ] Escribí qué da un programa bien hecho y qué creía que iba a dar este. <!-- c08 -->

Destacado:

- [ ] Nombré una prueba que parece servir y que este programa ya pasa, y dije por qué no ve la falla. <!-- c09 -->

## 3. Corregir y comprobar · esencial

Logrado:

- [ ] Corrí cada prueba antes y después del arreglo, o la seguí en papel y anoté «leído», y comparé el resultado con lo que había escrito. <!-- c10 -->
- [ ] Después del arreglo, mis pruebas dan lo que tiene que dar un programa bien hecho, y los controles siguen pasando. <!-- c11 -->
- [ ] Mi arreglo usa piezas de la biblioteca o las que ya estaban, sin inventar un algoritmo. <!-- c12 -->
- [ ] Dije algo que no queda demostrado aunque todas las pruebas pasen. <!-- c13 -->

Destacado:

- [ ] Dije si un arreglo cambia el resultado de otra prueba o si son independientes, y con qué salida lo sé. <!-- c14 -->

## 4. Elegir herramientas y decir qué queda sin proteger · esencial

Logrado:

- [ ] De cada pedido dije qué hay que proteger y contra quién. <!-- c15 -->
- [ ] De cada pedido elegí una herramienta, o ninguna, y dije quién tiene cada clave, si hay alguna. <!-- c16 -->
- [ ] En por lo menos uno, dije por qué otra herramienta conocida no alcanza o sobra. <!-- c17 -->
- [ ] De cada herramienta que elegí, dije algo que queda sin proteger. <!-- c18 -->

Destacado:

- [ ] Dije qué dato del caso, si fuera distinto, me haría elegir otra herramienta. <!-- c19 -->

## 5. Predecir qué pasa con una clave expuesta o un nonce repetido · esencial

Logrado:

- [ ] Antes de leer «Para comparar», escribí qué esperaba en cada situación que pide el caso. <!-- c20 -->
- [ ] Dije de dónde sale cada predicción: quién tiene qué clave, o qué valor se repitió. <!-- c21 -->
- [ ] Con el dato, dije si acerté y, si no, qué suposición estaba mal. <!-- c22 -->
- [ ] Dije qué no se arregla con cambiar la clave o el nonce, o qué más hay que hacer. <!-- c23 -->

Destacado:

- [ ] Propuse otra prueba, que no traía el caso, para una duda que quedó abierta, y dije qué espero de ella. <!-- c24 -->

## 6. Usar ideas de dos tramos anteriores · esencial

Logrado:

- [ ] Contesté las dos preguntas, y las dos respuestas se sostienen con una cuenta, una traza o un dato. <!-- c25 -->
- [ ] Mostré los pasos de una y la razón de la otra: no puse solo el resultado. <!-- c26 -->
- [ ] Una de las dos la usé para decir algo del caso o de la herramienta que hay detrás. <!-- c27 -->

Destacado:

- [ ] Usé en otra pregunta del caso una idea de un tramo anterior que nadie me pidió, y dije cuál. <!-- c28 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Leer el programa y decir qué promesa rompe | 5, 6, 7 y 11, qué promete cada pieza. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 4, qué promete un MAC; 15, fallas que no se ven; 16, la tabla de campos |
| 2. Escribir la prueba que tiene que fallar | 1, 5 y 11, la «prueba mínima» de cada afirmación equivocada, en la solución de la guía con errores. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15, la prueba y su control; 16, cambiar una sola cosa |
| 3. Corregir y comprobar | 5, corregir y volver a correr la misma prueba, en la práctica. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15, corregir y repetir; 16, usar, mover o sacar |
| 4. Elegir herramientas y decir qué queda sin proteger | 1, contra quién y quién tiene la clave; 5 y 11, una por una. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 3, 4 y 10, las otras herramientas; 16, lo que sobra |
| 5. Predecir qué pasa con una clave expuesta o un nonce repetido | 6, nonces; 8, claves derivadas; 11 y 12, claves retiradas. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 13, qué cambia y qué ya no se recupera |
| 6. Usar ideas de dos tramos anteriores | Las clases de los otros tramos que nombra «Para comparar». En el caso A, la cuenta del resto está también en la clase 9 de este tramo |

Los casos no piden contar intentos ni bits, comprobar una cadena de certificados ni armar un inventario de algoritmos. De eso, el examen de verdadero o falso mira lo que enseñan las clases que te pide el tramo, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen de la evaluación sin ayuda del [programa del tramo](../tramo.json): leer un programa con más de una falla y decir qué promesa rompe cada una; escribir, antes de corregir, qué prueba tendría que fallar; correrlas antes y después; elegir herramientas y decir qué queda sin proteger; predecir el efecto de repetir un nonce o exponer una clave; y contestar preguntas de dos tramos anteriores.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
