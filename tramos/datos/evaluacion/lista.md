# Lista para cotejar Datos y bases de datos

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase, la cuenta o la instrucción tuya que la muestra**. Una casilla sin eso no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única. Dos consultas distintas que dan las filas pedidas valen lo mismo.
4. Si la frase dice un hecho o una cuenta que los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez. Tampoco se resta por un punto y coma o un nombre mal copiado, si la instrucción hace lo que decís.

<!-- con-niveles
**Si hacés solo lo esencial:** elegí cualquiera de los dos pares, A y A2 o B y B2. Las partes marcadas «para profundizar» son optativas y no frenan ninguna casilla.
-->

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Consultar sin perder ni repetir filas · esencial

Logrado:

- [ ] Dije qué pasa con la consulta o el arreglo que propone alguien del caso, y nombré las filas que faltan, se repiten o se mezclan. <!-- c01 -->
- [ ] Escribí una consulta (o más de una) que contesta lo pedido. <!-- c02 -->
- [ ] Dije cuántas filas tiene que dar y por qué, a partir de las tablas. <!-- c03 -->

Destacado:

- [ ] Agregué una cuenta de control y dije qué error no vería. <!-- c04 -->

## 2. Escribir una regla y probarla · esencial

Logrado:

- [ ] Dije qué deja pasar, qué frena de más o por qué no se puede escribir así una regla propuesta en el caso. <!-- c05 -->
- [ ] Escribí una regla que cumple lo pedido, con una fila que acepta y otra que rechaza. <!-- c06 -->
- [ ] Dije qué hay que resolver antes de agregarla, o qué queda sin cuidar aunque esté. <!-- c07 -->

Destacado:

- [ ] Mostré un caso permitido que una regla más estricta que la mía rechazaría. <!-- c08 -->

## 3. Todo o nada · esencial

Logrado:

- [ ] Dije qué quedó guardado en la base del caso, con los datos que lo muestran. <!-- c09 -->
- [ ] Dije qué queda si la operación se corta o falla en el punto que pregunta el caso. <!-- c10 -->
- [ ] Nombré todos los lugares que hay que mirar para saber si quedó a medias. <!-- c11 -->

Destacado:

- [ ] Dije qué falla no vería ese control. <!-- c12 -->

## 4. Reconstruir un cambio con el registro · esencial

Logrado:

- [ ] Dije qué valor había en cada momento que pregunta el caso, con la anotación que lo muestra, o que no se sabe y por qué. <!-- c13 -->
- [ ] Dije algo que el registro prueba y algo que no. <!-- c14 -->
- [ ] Separé lo que se sabe de quién hizo un cambio de lo que no: el rol, la persona o el motivo. <!-- c15 -->

Destacado:

- [ ] Nombré un dato de afuera, que el caso no trae, que confirmaría o desmentiría ese valor. <!-- c16 -->

## 5. Quitar un permiso y decir qué cambia · esencial

Logrado:

- [ ] Dije qué deja de funcionar y qué sigue andando con cada cambio propuesto. <!-- c17 -->
- [ ] Los permisos que dejé cumplen lo previsto, sin nada de más. <!-- c18 -->
- [ ] Escribí un intento que tiene que fallar y uno que tiene que andar, con el rol y el código que espero. <!-- c19 -->

Destacado:

- [ ] Agregué un control que muestra que el intento falla por el permiso y no por otra cosa. <!-- c20 -->

## 6. Recuperar desde una copia · esencial

Logrado:

- [ ] Dije de dónde conviene recuperar, y qué tiene y qué le falta a cada copia según la hora en que se hizo. <!-- c21 -->
- [ ] Antes de leer «Para comparar», escribí lo que pide predecir el caso y de dónde sale. <!-- c22 -->
- [ ] Mi plan no pisa datos que están en uso ni deshace algo que se cambió después. <!-- c23 -->
- [ ] Con el dato nuevo, dije si acerté y, si no, qué suposición estaba mal. También dije algo que ese dato no demuestra. <!-- c24 -->

Destacado:

- [ ] Propuse otra comprobación, que no traía el caso, para una duda que quedó abierta. <!-- c25 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Consultar sin perder ni repetir filas | 3, lo que no se sabe; 4, unir tablas; 5, contar por grupos |
| 2. Escribir una regla y probarla | 3, reglas de una tabla, al final de la parte 3 de la práctica. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 1, claves; 8, restricciones; 16, limpiar antes de poner la regla |
| 3. Todo o nada | 12, lectura 2, dos escrituras que valen juntas; 14, lectura 1, todos los cambios o ninguno. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 9, transacciones; 10, dos sesiones a la vez |
| 4. Reconstruir un cambio con el registro | 15, registros de auditoría |
| 5. Quitar un permiso y decir qué cambia | 14, quitar un permiso, al final de la parte 5 de la práctica. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 13, roles y permisos |
| 6. Recuperar desde una copia | 14, copias que se restauran. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 16, comprobar después de reparar |

Los casos no piden partir una planilla en tablas, elegir un índice, pasar parámetros desde un programa ni armar un `DELETE` a partir de un `SELECT`. De eso, el examen de verdadero o falso mira lo que enseñan las clases que te pide el tramo, con su mínimo por criterio. Las dos preguntas de tramos anteriores tampoco llevan casilla: si una no te sale, volvé a ese tramo.

## De dónde sale

- Los seis criterios salen del [programa del tramo](../tramo.json). Su evaluación sin ayuda pide una consulta que una tres tablas, una regla nueva, una operación cortada por la mitad, un permiso que se quita, una tabla que se recupera desde una copia y un valor que se reconstruye con el registro. También pide escribir antes qué se espera y decir qué no demuestra cada resultado.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
