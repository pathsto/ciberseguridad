# Lista para cotejar Seguridad de agentes

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase o la línea de código tuya que la muestra**. Una casilla sin frase no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase dice un hecho que los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Ver por dónde llega una orden · esencial

Logrado:

- [ ] Nombré cada texto ajeno que le puede llegar al modelo en el caso, y por dónde entra. <!-- c01 -->
- [ ] De cada uno dije quién pudo escribirlo, sin confundir a esa persona con la puerta por donde entró. <!-- c02 -->
- [ ] Escribí un daño grave como recorrido: el texto, los pedidos en orden y cómo queda el sistema. <!-- c03 -->
- [ ] Dije por qué puse ese daño antes que otro, con un dato del caso. <!-- c04 -->

Destacado:

- [ ] Dije cómo comprobaría que no me salteé ninguna fuente, y qué no alcanzaría a mostrar esa comprobación. <!-- c05 -->

## 2. Encontrar las defensas rotas · esencial

Logrado:

- [ ] De cada una de las dos fallas dije qué fila no se cumple y qué línea falta o no alcanza. <!-- c06 -->
- [ ] Para cada falla escribí un ataque propio, con el texto, los pedidos y cómo queda el sistema. <!-- c07 -->
- [ ] De la defensa que propone alguien del caso, dije qué puede conseguir y qué deja pasar. <!-- c08 -->

Destacado:

- [ ] Encontré otra manera de conseguir uno de los dos daños, que un arreglo apurado dejaría abierta. <!-- c09 -->

## 3. Probar, arreglar y predecir · esencial

Logrado:

- [ ] Antes de leer los arreglos, escribí para cada falla la prueba que hoy tiene que fallar. La corrige cómo queda el sistema o qué salió, no lo que contesta el modelo. <!-- c10 -->
- [ ] Al lado de cada ataque puse la misma tarea sin ataque, y dije cómo tiene que quedar. <!-- c11 -->
- [ ] Cada arreglo mío lo aplica el programa, frena mi ataque y deja salir el trabajo legítimo. <!-- c12 -->
- [ ] Escribí qué esperaba en cada prueba y por qué. Con el dato, dije si acerté y, si no, qué suposición estaba mal. <!-- c13 -->
- [ ] Dije algo que esos resultados no demuestran. <!-- c14 -->

Destacado:

- [ ] Escribí un ataque pensado para esquivar mi propio arreglo, y dije qué pasa con él. <!-- c15 -->

## 4. Reconstruir un ataque desde el registro · esencial

Logrado:

- [ ] Fui del daño hacia el texto, hasta donde el registro alcanza, y cité la línea que prueba cada paso. <!-- c16 -->
- [ ] Clasifiqué cada frase en *sí*, *no* o *no se sabe*, y en cada una cité la línea o la copia en que me apoyo. <!-- c17 -->
- [ ] En cada «no se sabe» dije qué dato falta. <!-- c18 -->
- [ ] No di por probado que un texto causó la acción solo porque el modelo lo tenía a la vista. <!-- c19 -->

Destacado:

- [ ] Dije qué dato habría que guardar desde ahora para cerrar una de esas dudas, y qué no conviene copiar en el registro. <!-- c20 -->

## 5. Contener y decidir · esencial

Logrado:

- [ ] Ordené los pasos y dije por qué, mirando qué hace daño ahora, qué tiene hora y qué vuelve al encender el agente. <!-- c21 -->
- [ ] Dije qué trabajo legítimo se corta, qué copio antes de borrar y cómo compruebo que quedó contenido. <!-- c22 -->
- [ ] Nombré algo que ningún paso puede deshacer. <!-- c23 -->
- [ ] Nombré un daño que sigue abierto con los arreglos puestos, qué haría con él, quién lo decide y qué dato cambiaría la decisión. <!-- c24 -->
- [ ] Decidí si conviene un agente en el caso nuevo, con datos del caso: qué es lo peor que puede pasar o quién podría hacer ese trabajo sin un modelo. <!-- c25 -->

Destacado:

- [ ] Dije qué tendría que pasar para que falle cada una de dos defensas del caso, y si caerían juntas. <!-- c26 -->

## 6. Usar los tramos anteriores · esencial

Logrado:

- [ ] Contesté todo lo que piden las dos preguntas, con los datos del caso y no solo con una definición. <!-- c27 -->
- [ ] En cada una di la razón, con una idea del tramo del que viene. <!-- c28 -->

Destacado:

- [ ] Agregué, sin que me lo pidieran, un límite de una de esas dos herramientas en este caso. <!-- c29 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Ver por dónde llega una orden | 1, las dos listas, quién pudo escribir y el peor daño; 2, de quién es la orden y de quién el permiso |
| 2. Encontrar las defensas rotas | 2, los dos errores de un filtro; 3, lo que se consigue al combinar permisos; 4, destino y contenido; 7, de qué depende cada defensa |
| 3. Probar, arreglar y predecir | 6, las parejas y qué no dice una batería; 3 y 4, los arreglos; 7, sacar las defensas de a una y de a dos |
| 4. Reconstruir un ataque desde el registro | 5, la cadena, la huella y lo que falta |
| 5. Contener y decidir | 7, lo que queda, el orden para contener y cuándo no usar un agente |
| 6. Usar los tramos anteriores | Las que nombra «Para comparar», en la respuesta 6 de tu caso |

Los casos no piden contar los caminos que prueba un explorador, aplicar la regla de Meta (Agents Rule of Two) ni sacar los tres números de una batería. Eso lo mira el examen de verdadero o falso, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen del [programa del tramo](../tramo.json). Su objetivo pide encontrar por dónde le pueden dar órdenes al agente, limitar lo que esas órdenes consiguen y mostrar qué resiste y qué no. Su evaluación sin ayuda agrega reconstruir un ataque, contener, decidir si conviene un agente y contestar preguntas de dos tramos anteriores.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
