# Lista para cotejar Seguridad de sistemas e identidad

Es la rúbrica del tramo, escrita como casillas que se pueden observar. Se usa después de responder un [caso](casos.md) o el [examinador](examinador.md):

- **Con un caso:** a partir de lo que escribiste o grabaste.
- **Con el examinador:** a partir de tus propias frases, copiadas de la charla. Las casillas las marcás vos.

**Cómo se marca.**

1. Antes de comparar, anotá tu confianza de 1 (muy poca) a 5 (mucha) en cada criterio.
2. Marcá una casilla solo si podés copiar, al lado y en tu hoja, **la frase tuya que la muestra**. Una casilla sin frase no cuenta. Lo que se dijo en general, sin usar el caso, tampoco.
3. Si tu respuesta es otra y se sostiene con los datos del caso, vale. «Para comparar» trae una respuesta de referencia, no la única.
4. Si la frase dice un hecho que los datos del caso desmienten, no marca la casilla, aunque esté bien escrita. Tampoco la marca si otra frase tuya sobre lo mismo la contradice. Corregirla sirve para aprender; para marcarla, volvé a mostrarlo en otro caso. La predicción es la excepción: puede no haberse cumplido, si la escribiste antes y decís qué suposición falló.
5. Después de marcar, compará con tu confianza: ¿dónde creías saber más de lo que mostraste?

No se suma por estilo, largo ni fluidez.

**Niveles.** Un criterio queda en **logrado** cuando están marcadas todas sus casillas de «Logrado», y en **destacado** cuando además está marcada la de «Destacado», hecho sin que te lo pidieran. Si falta alguna casilla de «Logrado», queda en **todavía no**.

**Los seis criterios son esenciales.** Los seis tienen que quedar en logrado o destacado en un caso nuevo **y** en su variante, otro día. La regla completa, con el examen de verdadero o falso, está en la [regla de la evaluación](README.md). No hay nota ni promedio: un criterio en «todavía no» no se compensa con otro destacado.

## 1. Encontrar qué se apartó · esencial

Logrado:

- [ ] Encontré las tres cosas que se apartaron, cada una con la fila que rompe y la salida que la muestra. <!-- c01 -->
- [ ] De cada una dije qué podría pasar por eso. <!-- c02 -->
- [ ] Nombré lo que cambió sin apartarse, y qué parte de la fila lo permite. <!-- c03 -->
- [ ] Nombré la fila que ninguna salida alcanza a comprobar, y con qué la miraría. <!-- c04 -->

Destacado:

- [ ] Señalé una salida que parece tranquila y dije qué parte del problema no muestra. <!-- c05 -->

## 2. Reparar, predecir y volver a probar · esencial

Logrado:

- [ ] Escribí un arreglo para cada cosa que se apartó, y ninguno abre algo que la tabla no permite. <!-- c06 -->
- [ ] Antes de leer «Para comparar», escribí qué esperaba en cada prueba de las dos rondas. <!-- c07 -->
- [ ] Dije de dónde sale mi predicción: qué se lee en cada ingreso y qué recién al recargar, reiniciar o retirar algo. <!-- c08 -->
- [ ] Con el dato nuevo, dije si acerté y, si no, qué suposición estaba mal. También dije algo que ese dato no demuestra. <!-- c09 -->
- [ ] Nombré otra cosa para volver a probar: algo que tiene que andar y algo que tiene que fallar. <!-- c10 -->

Destacado:

- [ ] Dije cómo volvería atrás si un arreglo sale mal, o en qué orden aplicarlos para no quedarme afuera. <!-- c11 -->

## 3. Leer lo que demuestra un registro · esencial

Logrado:

- [ ] Clasifiqué bien las cinco frases. <!-- c12 -->
- [ ] En las que se demuestran, cité la línea y el campo. <!-- c13 -->
- [ ] En las que no, dije qué línea las contradice o qué falta para saberlo. <!-- c14 -->

Destacado:

- [ ] Dije qué registro nuevo haría falta para decidir una de las que no se demuestran, juntando la menor cantidad de datos de personas. <!-- c15 -->

## 4. Decidir si se acepta un token · esencial

Logrado:

- [ ] Decidí bien los dos. <!-- c16 -->
- [ ] Nombré el campo que decide el rechazo, y con qué se lo compara. <!-- c17 -->
- [ ] Dije por qué algo raro del otro no alcanza para rechazarlo. <!-- c18 -->
- [ ] Dije dos cosas que el token aceptado no dice. <!-- c19 -->

Destacado:

- [ ] Dije qué cambiaría si quien lo recibe no hiciera esa comprobación, con un ejemplo del caso. <!-- c20 -->

## 5. Explicar una decisión de permisos · esencial

Logrado:

- [ ] De cada propuesta del caso dije qué consigue y qué no, o qué deja de más. <!-- c21 -->
- [ ] Mi elección da solo lo que hace falta: dije quién, qué y sobre qué. <!-- c22 -->
- [ ] Dije una prueba que tiene que pasar y una que tiene que fallar, con la cuenta que las hace. <!-- c23 -->

Destacado:

- [ ] Dije cuándo habría que volver a mirar ese permiso, o quién responde por él. <!-- c24 -->

## 6. Usar ideas de dos tramos anteriores · esencial

Logrado:

- [ ] Contesté la de Arquitectura de computadoras y sistemas operativos, y dije por qué con un dato del caso. <!-- c25 -->
- [ ] Contesté la de Introducción a la seguridad, y dije por qué con un dato del caso. <!-- c26 -->

Destacado:

- [ ] Usé una de esas ideas en otra respuesta del mismo caso. <!-- c27 -->

## Qué repasar si un criterio quedó en «todavía no»

| Criterio | Clases del tramo |
|---|---|
| 1. Encontrar qué se apartó | 1, cuentas; 3 y 4, ingreso; 5, sudo y setuid; 6, servicios; 9, versiones. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 7, perfiles; 15, igual, distinto o no lo pude comprobar |
| 2. Reparar, predecir y volver a probar | 4, recargar y probar con un cliente; 6, reiniciar; 10, rotar y retirar. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 7, cargar un perfil y reiniciar; 15, reparar y volver a probar |
| 3. Leer lo que demuestra un registro | 11, quién hizo qué; 14, el registro de un agente |
| 4. Decidir si se acepta un token | 14, el permiso de un servicio y de un agente. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 13, el token de identidad |
| 5. Explicar una decisión de permisos | 5, reglas de sudo; 6, lo que un servicio necesita; 8, permisos en Windows. <!-- con-niveles Para profundizar:--><!-- sin-niveles -->También:<!-- /sin-niveles --> 12, qué corta una baja |
| 6. Dos tramos anteriores | Las que nombra «Para comparar» en ese caso |

Los casos no piden calcular un código de un solo uso, ordenar un archivo de PAM ni comprobar la firma de un repositorio. De eso, el examen de verdadero o falso mira lo que enseñan las clases que te pide el tramo, con su mínimo por criterio.

## De dónde sale

- Los seis criterios salen del [programa del tramo](../tramo.json). Su evaluación sin ayuda pide encontrar y reparar un equipo que se apartó de su tabla en más de un punto, decir antes de cada cambio qué se espera, leer un registro, decidir dos tokens, explicar una decisión de permisos y contestar preguntas de dos tramos anteriores.
- Los tres niveles y la regla de calificar solo lo demostrado son los de las rúbricas de los desafíos ([la guía de desafíos de Paths To](https://github.com/pathsto/ciberseguridad/blob/main/DESAFIOS.md), sección 5).
- Pedir la frase que prueba cada casilla y anotar la confianza antes de comparar responde a un riesgo: una lista propia sin evidencia puede dar falsa seguridad. Es la regla del kit de validación de la misma guía, sección 10.
