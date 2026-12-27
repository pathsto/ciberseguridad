# Lista para cotejar Seguridad en la nube y contenedores

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase o el dato tuyo que la muestra**. Una casilla sin frase no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase dice un hecho que los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La excepción es lo que anticipaste: los resultados de los ocho pedidos y los que iban a cambiar. Ahí puede haber hasta dos errores, si los escribiste antes de comparar y decís qué línea leíste mal en cada uno.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Decidir los pedidos · esencial

Logrado:

- [ ] Escribí los ocho resultados antes de comparar, y seis o más coinciden. <!-- c01 -->
- [ ] En cada pedido permitido o prohibido que acerté, nombré la línea o la lista que lo decide. Si no se podía evaluar, dije qué lo frenó. <!-- c02 -->
- [ ] En los dos pedidos rechazados, dije en cuál alcanza con sumar un `Allow` y en cuál no, y por qué. <!-- c03 -->
- [ ] En cada diferencia con los datos, escribí qué línea leí mal. Si no hubo ninguna, lo anoté. <!-- c04 -->

Destacado:

- [ ] Agregué un pedido que el caso no trae y que mostraría un permiso de más, con el resultado que da hoy. <!-- c05 -->

## 2. Volver a lo decidido · esencial

Logrado:

- [ ] Nombré todas las diferencias que se ven hoy y, para cada una, si vuelve o se queda. <!-- c06 -->
- [ ] Me apoyé en el pedido escrito: si está aprobado, si sigue vigente, si dice exactamente eso y si rompe otra decisión. Si no hay pedido, lo dije. <!-- c07 -->
- [ ] En la pregunta (b), dije qué dos piezas se juntan, y quién llega a qué si se hace ese cambio. <!-- c08 -->
- [ ] En mi orden, cada lugar tiene su motivo: quién llega a qué hoy, o qué trabajo se corta. Si algo está abierto a cualquiera, va primero, y nada se destapa antes de cerrar lo que había abajo. <!-- c09 -->
- [ ] Anticipé qué pedidos cambian de resultado al corregir. En cada uno que no acerté, dije qué leí mal. <!-- c10 -->
- [ ] Dije qué hago o qué escribo con lo que contesta el comando en la pregunta (e), y algo que esa respuesta no permite saber. <!-- c11 -->

Destacado:

- [ ] Sumé una prueba para que uno de estos cambios no se vuelva a escapar, y dije cómo compruebo que esa prueba avisa. <!-- c12 -->

## 3. El contenedor y el código de un agente · esencial

Logrado:

- [ ] Nombré los límites que se perdieron, también los que se pierden por no escribir nada. <!-- c13 -->
- [ ] Para cada uno dije qué queda al alcance y qué opción cambio, sin sacar algo que el programa necesita. <!-- c14 -->
- [ ] Contesté si es cierta la frase que dice alguien del caso, con el campo o el dato en que me apoyo. <!-- c15 -->
- [ ] Dije si un contenedor alcanza para el código del agente, con el motivo: de quién es el kernel y cuánto se confía en ese código. <!-- c16 -->
- [ ] Separé eso de lo que se le da: dije qué carpeta o qué clave le saco, porque otra separación no la protege. <!-- c17 -->

Destacado:

- [ ] Dije cómo comprobaría que el programa sigue haciendo su tarea después de sacarle algo. <!-- c18 -->

## 4. El registro · esencial

Logrado:

- [ ] Las cinco frases tienen uno de los tres veredictos: lo muestra, lo contradice o no se puede saber. <!-- c19 -->
- [ ] En las que el registro muestra o contradice, cité el evento y el campo, o por qué una ausencia alcanza como prueba. <!-- c20 -->
- [ ] En las que no se pueden saber, dije qué dato falta. <!-- c21 -->
- [ ] No dije qué persona hizo algo si el registro muestra solo una identidad o una sesión. <!-- c22 -->
- [ ] Escribí de nuevo las que no se sostienen, sin afirmar más de lo que hay. <!-- c23 -->

Destacado:

- [ ] Dije qué cambiaría en la configuración para poder contestar la próxima vez una de las que no se pueden saber. <!-- c24 -->

## 5. El proveedor · esencial

Logrado:

- [ ] En cada una de las cuatro tareas dije de quién es, según lo que se contrató. Donde el contrato no alcanza, escribí la pregunta en lugar de suponer. <!-- c25 -->
- [ ] En las otras tres dije si lo compruebo o lo pido, y con qué evidencia. <!-- c26 -->
- [ ] Para cada evidencia, dije algo que no muestra. <!-- c27 -->
- [ ] Contesté la frase de la pregunta (b) con lo que esa evidencia permite decir. <!-- c28 -->

Destacado:

- [ ] Dije, sin que me lo pidieran, qué haría mientras el proveedor no contesta. <!-- c29 -->

## 6. Usar los tramos anteriores · esencial

Logrado:

- [ ] Contesté todo lo que piden las dos preguntas, con los datos del caso y no solo con una definición. <!-- c30 -->
- [ ] En cada una di la razón, con una idea del tramo del que viene. <!-- c31 -->

Destacado:

- [ ] Agregué, sin que me lo pidieran, un límite de una de esas dos herramientas en este caso. <!-- c32 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Decidir los pedidos | 2, cómo se decide, los comodines y el dato que no viene; 5, la política, la lista y el bloqueo |
| 2. Volver a lo decidido | 8, las cuatro preguntas, las dos piezas y el orden; 3, los recortes y la tabla con los dos lados; 4, si la diferencia está en una credencial |
| 3. El contenedor y el código de un agente | 6, los límites, qué queda al alcance y cuándo no alcanza |
| 4. El registro | 7, quién es «quién» y los tres veredictos |
| 5. El proveedor | 1, las cuatro tareas, y comprobar o pedir |
| 6. Usar los tramos anteriores | Las que nombra «Para comparar», en la respuesta 6 de tu caso |

Los casos no preguntan por los enlaces firmados ni por los pasos para cambiar una clave sin cortar el trabajo. Eso lo mira el examen de verdadero o falso, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen del [programa del tramo](../tramo.json): su evaluación sin ayuda pide decidir pedidos de acceso, encontrar y corregir lo que cambió, explicar qué le toca al proveedor, qué se puede afirmar con el registro y si alcanza un contenedor para el código de un agente, y contestar preguntas de dos tramos anteriores.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
