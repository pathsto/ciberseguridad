# Lista para cotejar Arquitectura de computadoras y sistemas operativos

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase o la cuenta tuya que la muestra**. Una casilla sin frase no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase dice un hecho o una cuenta que los datos del caso o «Para comparar» desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los cinco criterios son esenciales.** Los cinco tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Leer la evidencia · esencial

Logrado:

- [ ] Nombré qué muestra cada salida que usé, con la línea o el número del caso. <!-- c01 -->
- [ ] Dije qué programa, proceso, archivo o carpeta es el que tiene el problema, y con qué dato lo sé. <!-- c02 -->
- [ ] Marqué por lo menos una cosa que se ve y una que deduje, como cosas distintas. <!-- c03 -->

Destacado:

- [ ] Dije qué no alcanza a mostrar una de las salidas del caso. <!-- c04 -->

## 2. Separar las causas · esencial

Logrado:

- [ ] Comparé por lo menos dos causas que darían el mismo síntoma en este caso. <!-- c05 -->
- [ ] Elegí una salida que da distinto según cuál sea la causa, y dije qué daría con cada una. <!-- c06 -->
- [ ] Nombré la causa que queda en pie y el dato del caso que la sostiene. Si el caso pide una cuenta, la hice y cierra con los datos. <!-- c07 -->

Destacado:

- [ ] Agregué una causa posible que ni las preguntas ni las propuestas del caso nombran, y dije qué dato la descarta o la deja abierta. <!-- c08 -->

## 3. Reparar · esencial

Logrado:

- [ ] Propuse un cambio que actúa sobre la causa, y no solo sobre el síntoma. <!-- c09 -->
- [ ] Separé lo que haría hoy para recuperar el servicio de lo que evita que vuelva. <!-- c10 -->
- [ ] De cada propuesta del caso, dije qué consigue y qué no. <!-- c11 -->
- [ ] Mi arreglo no borra datos ni abre permisos de más, y dije qué guardaría antes de tocar algo. <!-- c12 -->

Destacado:

- [ ] Dije cómo volvería atrás si mi arreglo sale mal, o cómo me enteraría si la falla vuelve. <!-- c13 -->

## 4. Explicar el mecanismo · esencial

Logrado:

- [ ] Expliqué por qué pasa, con lo que hacen el kernel, el proceso, el archivo o el montaje en este caso. <!-- c14 -->
- [ ] Expliqué por qué algo parecido sí funciona, o funcionaba antes, con el mismo mecanismo. <!-- c15 -->
- [ ] Usé los términos del caso (proceso, hilo, descriptor, inode, enlace, montaje) sin cambiar uno por otro. <!-- c16 -->

Destacado:

- [ ] Usé la misma explicación para decir qué pasaría en una situación que el caso no trae. <!-- c17 -->

## 5. Predecir y comprobar · esencial

Logrado:

- [ ] Antes de leer «Para comparar», escribí qué esperaba ver, con un número, un texto o una relación que podía salir mal. <!-- c18 -->
- [ ] Dije de dónde sale mi predicción: la cuenta o el paso del mecanismo. <!-- c19 -->
- [ ] Con el dato nuevo, dije si acerté y, si no, qué suposición estaba mal. <!-- c20 -->
- [ ] Dije algo que el dato nuevo no demuestra. <!-- c21 -->

Destacado:

- [ ] Propuse otra comprobación, que no traía el caso, para una duda que quedó abierta. <!-- c22 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Leer la evidencia | 4, qué dicen `ps` y sus columnas; 7, qué muestra una traza de `strace`; 8, nombres e inodes; 13, qué contesta un servidor. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 5, los hilos en `ps` |
| 2. Separar las causas | 8, el disco que no se vacía; 9, permisos de una ruta; 13, escrito, cargado y al arrancar. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15, qué cambia entre dos máquinas; 16, «Una prueba que separe, un cambio por vez» |
| 3. Reparar | 9, el cambio más chico que alcanza; 11, códigos de salida en Bash; 13, anotar cada cambio. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 14, scripts que se pueden correr dos veces; 16, práctica del vivero |
| 4. Explicar el mecanismo | 4, procesos; 7, descriptores; 8, archivos y enlaces; 10, contenedores. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 5, hilos; 6, procesos en Windows y Linux |
| 5. Predecir y comprobar | 13, la comprobación que vale y la foto de antes. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 15, comprobar en otra máquina; 16, «Los tres pasos del oral» |

Los casos no piden cuentas de caché, tablas de páginas, Windows ni PowerShell. De eso, el examen de verdadero o falso mira lo que enseñan las clases que te pide el tramo, con su mínimo por criterio.

## De dónde sale

- Los cinco criterios salen de lo que pide [el programa del tramo](../tramo.json): «cómo aislar la causa de una falla del sistema y qué prueba permite saber si la reparación funcionó», y su evaluación sin ayuda, que pide diagnosticar y reparar, explicar una decisión, predecir el efecto de un cambio y comprobarlo.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
- La devolución por criterio, que dice qué faltó y qué repasar en lugar de dar solo una nota, sigue a Hattie y Timperley (2007), [The Power of Feedback](https://doi.org/10.3102/003465430298487).
