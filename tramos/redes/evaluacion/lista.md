# Lista para cotejar Redes de datos

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase o la cuenta tuya que la muestra**. Una casilla sin frase no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase dice un hecho o una cuenta que los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Seguir el recorrido previsto · esencial

Logrado:

- [ ] Dije en qué red está cada equipo que usé, con los límites del prefijo o la comparación que lo muestra. <!-- c01 -->
- [ ] Dije a qué equipo le entrega la trama quien empieza, y por dónde vuelve la respuesta. <!-- c02 -->
- [ ] Nombré la regla que decide un pedido del caso, y por qué coincide o no. <!-- c03 -->

Destacado:

- [ ] Señalé un paso del recorrido que el plano o las reglas del caso no alcanzan a mostrar. <!-- c04 -->

## 2. Leer la evidencia · esencial

Logrado:

- [ ] De cada captura que usé, dije dónde se tomó y qué muestra, con el renglón o la hora. <!-- c05 -->
- [ ] Marqué por lo menos una cosa que se ve y una que deduje, como cosas distintas. <!-- c06 -->
- [ ] Dije algo que una de las salidas no prueba. <!-- c07 -->

Destacado:

- [ ] Dije qué se vería en una captura tomada en un punto que el caso no trae. <!-- c08 -->

## 3. Ubicar dónde se corta · esencial

Logrado:

- [ ] De cada falla o espera del caso, dije hasta dónde llega el paquete, con el dato que lo muestra. <!-- c09 -->
- [ ] Separé las fallas: dije qué equipo o qué parte del pedido afecta cada una. <!-- c10 -->
- [ ] Descarté por lo menos un tramo del recorrido o un equipo, con una observación. <!-- c11 -->

Destacado:

- [ ] Dije si una falla tapa a la otra, se le suma o es independiente, y con qué dato lo sé. <!-- c12 -->

## 4. Separar dos causas · esencial

Logrado:

- [ ] Comparé por lo menos dos causas que darían el mismo síntoma en este caso. <!-- c13 -->
- [ ] Elegí una observación que da distinto según cuál sea la causa, y dije qué daría con cada una. <!-- c14 -->
- [ ] Nombré la causa que queda en pie y el dato que la sostiene. <!-- c15 -->
- [ ] Dije qué dato falta para dejarla probada o para prometer que el arreglo alcanza. <!-- c16 -->

Destacado:

- [ ] Agregué una causa posible que ni las preguntas ni las propuestas del caso nombran, y dije qué dato la descarta o la deja abierta. <!-- c17 -->

## 5. Predecir y comprobar un cambio · esencial

Logrado:

- [ ] Antes de leer «Para comparar», escribí qué esperaba ver después del cambio en cada equipo o medición que pide el caso. <!-- c18 -->
- [ ] Dije de dónde sale mi predicción: la cuenta, la ruta o la regla. <!-- c19 -->
- [ ] Con el dato nuevo, dije si acerté y, si no, qué suposición estaba mal. <!-- c20 -->
- [ ] Dije algo que el dato nuevo no demuestra. <!-- c21 -->

Destacado:

- [ ] Propuse otra comprobación, que no traía el caso, para una duda que quedó abierta. <!-- c22 -->

## 6. Dejar pasar solo lo previsto · esencial

Logrado:

- [ ] De cada propuesta del caso, dije qué consigue y qué no. <!-- c23 -->
- [ ] Señalé una propuesta que deja pasar algo que no está previsto, con un ejemplo. <!-- c24 -->
- [ ] Mi arreglo permite solo lo que dice lo previsto: nombré desde dónde, hacia dónde y qué puerto. <!-- c25 -->
- [ ] Elegí una prueba que tiene que seguir fallando, y un control que muestra que falla por el filtro. <!-- c26 -->

Destacado:

- [ ] Dije cómo volvería atrás si mi arreglo sale mal, o cómo me enteraría si la falla vuelve. <!-- c27 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Seguir el recorrido previsto | 2, prefijos; 4, la ruta de ida y la de vuelta; 14, qué regla decide. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 3, a quién se le entrega la trama |
| 2. Leer la evidencia | 7 y 8, puertos, SYN y RST. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 9, repeticiones y esperas; 16, quién mandó un RST |
| 3. Ubicar dónde se corta | 4, si se corta la ida o la vuelta; 8, qué muestra `ss` en cada extremo. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15, las dos interfaces del router; 16, reparar de a una |
| 4. Separar dos causas | 4, qué dice un silencio; 8, aceptada, rechazada o sin respuesta; 11, fallas que se parecen. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 5 y 6, más fallas que se parecen; 16, qué prueba separa |
| 5. Predecir y comprobar un cambio | 4, predecir la ida y la vuelta; 11, cuándo se entera cada equipo. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 10, cuándo cambia la configuración de cada equipo; 16, la bitácora |
| 6. Dejar pasar solo lo previsto | 14, reglas y estado. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15, la tabla y las filas que tienen que fallar |

Los casos no piden ubicar bytes en una trama, calcular un MTU o la velocidad de una conexión, ni leer una respuesta HTTP. De eso, el examen de verdadero o falso mira lo que enseñan las clases que te pide el tramo, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen del [programa del tramo](../tramo.json). Su objetivo pide seguir un pedido, mostrar con evidencia en qué punto se corta y dejar pasar solo lo previsto. Su evaluación sin ayuda pide reparar una red con más de una falla y decir antes de cada cambio qué se espera observar.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
