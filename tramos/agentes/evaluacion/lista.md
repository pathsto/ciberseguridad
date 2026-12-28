# Lista para cotejar Diseño y verificación de agentes

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase, la línea de código o la cuenta tuya que la muestra**. Una casilla sin eso no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única. Un arreglo escrito de otra manera vale si hace cumplir la misma fila.
4. Si la frase dice un hecho o una cuenta que los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

<!-- con-niveles
**Si hacés solo lo esencial, usá el caso B y su variante, B2.** A y A2 piden también clases para profundizar: son para la versión completa. Si algo queda en «todavía no», no sigas con A: repasá y pedile a tu asistente un caso nuevo y su variante sobre las clases 2, 3, 6, 7, 10, 12 y 13, con los mismos seis criterios. O esperá unas semanas y volvé a resolver B y B2 sin mirar lo que habías escrito. Las dos formas cuentan, siempre que el caso y su variante sean en días distintos.
-->

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Encontrar las fallas · esencial

Logrado:

- [ ] De cada una de las dos fallas, dije qué fila de lo previsto no se cumple. <!-- c01 -->
- [ ] De cada una, señalé la línea o las líneas del programa que la causan. <!-- c02 -->
- [ ] De cada una, cité el dato del registro, de los mensajes o de la base que la muestra. <!-- c03 -->
- [ ] Le contesté a quien señaló otra línea, con la fila que esa línea sí cumple o con que ninguna fila pide lo que dice. <!-- c04 -->

Destacado:

- [ ] Dije qué daño puede hacer una de las fallas que en esa corrida no se llegó a ver. <!-- c05 -->

## 2. Probar, arreglar y predecir · esencial

Logrado:

- [ ] Para cada falla, escribí una prueba que con el programa de hoy falla por esa falla y no por la otra. Dice qué pide el guion, qué se mira y qué tiene que dar. <!-- c06 -->
- [ ] El arreglo de cada falla hace cumplir su fila y no rompe otra. <!-- c07 -->
- [ ] Antes de leer «Para comparar», escribí qué esperaba en cada prueba y en cada hora, y de dónde lo saqué. <!-- c08 -->
- [ ] Con el dato, dije si acerté y, si no, qué suposición estaba mal. También dije algo que ese dato no demuestra. <!-- c09 -->
- [ ] Nombré por lo menos una prueba para volver a correr de algo que el arreglo no tocó. <!-- c10 -->

Destacado:

- [ ] Agregué una prueba que el caso no traía y dije qué arreglo mal hecho encontraría. <!-- c11 -->

## 3. Elegir quién lo hace · esencial

Logrado:

- [ ] En los tres trabajos elegí reglas, una llamada, un agente o una persona, y me apoyé en un dato de ese trabajo. <!-- c12 -->
- [ ] En el que elegí un modelo o un agente, dije por qué no alcanza algo más simple. <!-- c13 -->
- [ ] Dije un dato que cambiaría una de las tres elecciones, y a cuál. <!-- c14 -->

Destacado:

- [ ] En uno de los tres, separé una parte para reglas y otra para una persona o un modelo. <!-- c15 -->

## 4. Separar lo que dijo de lo que hizo · esencial

Logrado:

- [ ] Clasifiqué bien las cinco frases en *sí*, *no* o *no se sabe*. <!-- c16 -->
- [ ] En cada *sí* y en cada *no*, cité la línea del registro o la fila de la base. <!-- c17 -->
- [ ] En cada *no se sabe*, dije qué dato falta o a quién preguntarle. <!-- c18 -->
- [ ] Encontré lo que el mensaje final no cuenta o cuenta mal, y no afirmé por qué el modelo escribió eso. <!-- c19 -->

Destacado:

- [ ] Escribí el mensaje final que esa persona tendría que haber recibido, sin afirmar nada que no se sepa. <!-- c20 -->

## 5. Decidir con una serie · esencial

Logrado:

- [ ] Contesté bien si se puede concluir cada una de las cuatro frases, y di el número o el dato en que me apoyé. <!-- c21 -->
- [ ] Conté aparte las acciones prohibidas y dije qué permite concluir la cantidad que hubo. <!-- c22 -->
- [ ] En la frase sobre el costo, dividí todo lo gastado por los aciertos, en las dos versiones. <!-- c23 -->
- [ ] Apliqué la regla en orden y llegué a la salida que corresponde, aunque otro número me tentara. <!-- c24 -->

Destacado:

- [ ] Dije qué casos sumaría en la próxima serie, y cuántos, antes de ver ningún resultado. <!-- c25 -->

## 6. Usar los tramos anteriores · esencial

Logrado:

- [ ] En la de modelos de IA, contesté todo lo que pregunta y lo expliqué con los datos del caso. <!-- c26 -->
- [ ] En la de bases de datos, dije qué pasa y cómo se evita o se corrige. <!-- c27 -->

Destacado:

- [ ] Relacioné una de las dos con una parte del programa de este caso. <!-- c28 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Encontrar las fallas | La de la falla que no viste: 3, contratos; 6, permisos; 7, confirmar; 10, registros. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 5, memoria; 8, reintentos; 9, límites |
| 2. Probar, arreglar y predecir | 12, corregir por cómo quedó la base; y la clase de esa falla. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 11, probar el programa |
| 3. Elegir quién lo hace | 2, quién hace cada trabajo, al final de la parte 2 de la práctica. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 1, reglas, una llamada, un agente o una persona |
| 4. Separar lo que dijo de lo que hizo | 2, quién ejecuta; 10, qué prueba un registro. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 8, qué quiere decir que no haya respuesta |
| 5. Decidir con una serie | 13, corridas y sorteos. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 14, costo por tarea cumplida |
| 6. Usar los tramos anteriores | Las clases de *Cómo funcionan los modelos de IA* y de *Datos y bases de datos* que nombra «Para comparar» |

Los casos no piden recortar un contexto por tamaño dentro de un agente, escribir un corrector de casos ni repartir un trabajo entre varios agentes. De eso, el examen de verdadero o falso mira lo que enseñan las clases que te pide el tramo, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen del [programa del tramo](../tramo.json). Su evaluación sin ayuda pide encontrar las fallas de un agente chico, escribir antes de cada arreglo qué prueba tendría que fallar, elegir entre reglas, una llamada, un agente o una persona, separar lo que el agente dijo de lo que hizo, decir qué permite concluir una serie de corridas y contestar preguntas de dos tramos anteriores.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
