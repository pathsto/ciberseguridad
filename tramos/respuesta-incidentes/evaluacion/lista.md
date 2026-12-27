# Lista para cotejar Respuesta a incidentes y forense digital

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase o el dato tuyo que la muestra**. Una casilla sin frase no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase dice un hecho que los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Declarar y anotar · esencial

Logrado:

- [ ] Miré si algo anotado antes explica lo que pasa, y lo dije. <!-- c01 -->
- [ ] Mi declaración tiene los seis datos. No afirma una causa que todavía no se sabe, y lo que pide para cerrar se puede comprobar. <!-- c02 -->
- [ ] Dije qué fila sostiene el nivel, y puse el próximo control dentro de su límite. <!-- c03 -->
- [ ] Con lo que se supo después, dije qué cambia en la declaración y qué no. <!-- c04 -->
- [ ] En la bitácora, la hora del hecho y la hora en que se anotó son dos datos. Un anuncio no figura como algo hecho, y una corrección va en otra entrada. <!-- c05 -->

Destacado:

- [ ] Dije dónde conviene guardar la bitácora en este caso, y por qué. <!-- c06 -->

## 2. Frenar · esencial

Logrado:

- [ ] Dije si el daño sigue y si se puede reparar, con un dato del caso para cada cosa. <!-- c07 -->
- [ ] Mi medida corta el camino por donde pasa el daño, y la comparé con la que propone otra persona. <!-- c08 -->
- [ ] Dije qué junto antes y qué dejo para después, y por qué en ese orden. <!-- c09 -->
- [ ] Dije qué se pierde y a quién deja sin trabajar. <!-- c10 -->
- [ ] Dije quién autoriza la medida, cómo se vuelve atrás, a qué hora se revisa y qué dato mostraría que frenó. <!-- c11 -->

Destacado:

- [ ] Dije qué rastro mío agrego al equipo al juntar esas cosas, y cómo lo dejo anotado. <!-- c12 -->

## 3. Reconstruir · esencial

Logrado:

- [ ] Dije qué muestran los hashes del caso, algo que no muestran, y si la copia sirve. <!-- c13 -->
- [ ] Escribí cinco hechos en UTC, en orden, cada uno con su fuente. <!-- c14 -->
- [ ] En cada hecho separé lo que se ve de lo que deduzco, y dije qué falta. <!-- c15 -->
- [ ] Dije qué cuenta de verdad la fecha del archivo por la que pregunta el caso. <!-- c16 -->
- [ ] De las dos preguntas del final, dije cuál no se puede contestar con este disco y qué otra fuente haría falta. <!-- c17 -->

Destacado:

- [ ] Dije cómo le pasaría un archivo sospechoso a otra persona sin abrirlo, y qué anotaría con él. <!-- c18 -->

## 4. Cambiar las credenciales · esencial

Logrado:

- [ ] Nombré todas las credenciales expuestas, con el camino que lleva a cada una, y dije por qué las otras no. <!-- c19 -->
- [ ] Escribí mi predicción antes de ver el dato. Después dije si acerté y, si no, qué suposición estaba mal. <!-- c20 -->
- [ ] En mi orden, ninguna credencial nueva se escribe donde quien entró todavía puede leerla. <!-- c21 -->
- [ ] Dije desde qué equipo hago los cambios, y por qué ese. <!-- c22 -->
- [ ] Decidí si conviene cortar un servicio, con lo que se pierde si se corta y si no. <!-- c23 -->
- [ ] Comprobé tres cosas: que lo viejo no abre, que quien trabaja puede seguir y que no cambió lo que no hacía falta. <!-- c24 -->

Destacado:

- [ ] Dije por qué no alcanza con borrar una clave del archivo donde la leyeron. <!-- c25 -->

## 5. Volver · esencial

Logrado:

- [ ] Separé lo que dejaron de la entrada, y dije cómo cierro cada cosa. <!-- c26 -->
- [ ] Decidí entre limpiar y reinstalar con los permisos que tuvo quien entró y con lo que no se revisó o no se puede saber. <!-- c27 -->
- [ ] Elegí la copia por el primer dato alterado, y dije por qué no la más nueva. <!-- c28 -->
- [ ] Dije qué hago con cada una de las cinco operaciones, con el dato en que me apoyo. <!-- c29 -->
- [ ] Escribí cuántas filas y qué total esperaba, y mostré la cuenta. <!-- c30 -->

Destacado:

- [ ] Dije qué señal, después de abrir, me haría volver atrás, y hasta cuándo la miro. <!-- c31 -->

## 6. Usar los tramos anteriores · esencial

Logrado:

- [ ] Contesté todo lo que piden las dos preguntas, con los datos del caso y no solo con una definición. <!-- c32 -->
- [ ] En cada una di la razón, con una idea del tramo del que viene. <!-- c33 -->

Destacado:

- [ ] Agregué, sin que me lo pidieran, un límite de una de esas dos herramientas en este caso. <!-- c34 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Declarar y anotar | 1, los seis datos, los niveles y la bitácora |
| 2. Frenar | 2, qué se pierde primero y los rastros propios; 3, las seis medidas, el camino del daño y el permiso |
| 3. Reconstruir | 4, los tres hashes y qué no muestran; 5, las fechas, la hora UTC, hecho y deducción, y lo que un disco no cuenta |
| 4. Cambiar las credenciales | 6, hasta dónde llega lo expuesto, el orden y las tres comprobaciones |
| 5. Volver | 8, lo que dejaron y la entrada, limpiar o reinstalar, la copia y las operaciones |
| 6. Usar los tramos anteriores | Las que nombra «Para comparar», en la respuesta 6 de tu caso |

Los casos no piden separar lo que hizo un agente ni deshacerlo, que es la clase 7. Tampoco preguntan qué cambia al montar un disco de solo lectura. Eso lo mira el examen de verdadero o falso, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen del [programa del tramo](../tramo.json). Su objetivo pide decidir qué se frena, conservar la evidencia, explicar qué ocurrió y qué no se sabe, y volver a trabajar en un estado comprobado. Su evaluación sin ayuda agrega ordenar el cambio de las credenciales y contestar preguntas de dos tramos anteriores.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
