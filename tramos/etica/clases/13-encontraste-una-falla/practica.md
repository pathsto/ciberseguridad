# La falla de los comprobantes

La práctica suma 160 minutos: 150 en seis partes y 10 para comparar con la solución. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos sesiones, el mejor corte es después de la parte 3.

**Ayuda permitida: documentación** en la parte 1: los textos y un diccionario o un traductor. En las demás, **sin ayuda**: papel, tus notas y las lecturas. Todo es gratis y sin cuenta.

**Es todo en papel. No pruebes ningún sistema ni mandes ningún aviso.** El programa, las personas y las bibliotecas son ficticios, y las direcciones terminan en `.example`, reservado para ejemplos. Esto no es asesoramiento legal.

## 1. Leer cinco textos (35 min)

Leé solo estas partes:

- **[Política de reporte de vulnerabilidades](https://www.incibe.es/incibe-cert/sobre-incibe-cert/politica-reporte-vulnerabilidades)** de INCIBE-CERT, en español: desde «Acciones no permitidas» hasta los dos listados de «¿Cómo reportar una vulnerabilidad?». Un ejemplo que da para demostrar una falla no es un permiso para probar sistemas ajenos.
- **[Vulnerability Disclosure Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html)** de OWASP, en inglés: «Methods of Disclosure».
- **[Public Awareness](https://certcc.github.io/CERT-Guide-to-CVD/topics/phases/public_awareness/)** de CERT/CC, en inglés: «Disclosure Decisions».
- **[Troubleshooting](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/cvd_recipes/)** de CERT/CC, en inglés: las tarjetas «Vendor stops responding» y «Evidence of exploitation for an embargoed report».
- **[Vulnerability Disclosure Policy](https://projectzero.google/vulnerability-disclosure-policy.html)** de Project Zero, en inglés: completa, es una página.

| En los textos | Qué quiere decir |
|---|---|
| *vendor* | El fabricante |
| *patch* | El arreglo |
| *embargo* | El acuerdo de no publicar hasta una fecha |
| *in the wild* | Usada contra personas reales, fuera de una prueba |
| *provisional* | Que puede cambiar |
| *CVE*, *CNA*, *0day* | El número público de una falla, quien puede darlo y una falla que el fabricante todavía no conoce. No los necesitás para contestar |

Contestá con tus palabras y anotá de dónde sale cada respuesta:

1. En INCIBE-CERT, ¿qué dos datos son necesarios en un aviso? ¿Quién hace la publicación?
2. En «Disclosure Decisions», ¿para qué se publica? ¿En qué caso podría no hacer falta?
3. En «Vendor stops responding», ¿qué tiene que haber pasado para decir que el fabricante no responde?
4. ¿Qué dice CERT/CC que pasa con el *embargo* si alguien ya usa la falla?
5. OWASP también cuenta la regla de Project Zero. ¿En qué no coincide con la página de Project Zero? ¿A cuál le creés y por qué?

**Si una página no abre**, seguí con las otras y con las lecturas de la clase, y anotá qué no pudiste cotejar.

**Para retomar:** guardá las cinco respuestas.

## 2. Ocho hechos en 120 días (35 min)

**Caso ficticio.** Renata atiende la biblioteca de un club. Instaló en su computadora una copia del programa que usa la biblioteca, para practicar. La licencia permite instalar copias y probarlas. Cargó lectores inventados y encontró una falla.

**La ficha**

1. Un comprobante dice nombre, teléfono y libros de quien pidió un préstamo. En la copia de Renata se puede abrir **sin iniciar sesión**, y cambiando el número de préstamo en la dirección aparece el de otra persona.
2. En Configuración se puede apagar «Comprobantes en línea». Con eso apagado, la falla no se repite en su copia. Los préstamos siguen andando y el comprobante se imprime en el mostrador.
3. Usan el programa unas 300 bibliotecas chicas. Solo el fabricante tiene la lista completa. Hay un foro público donde muchas se consultan.
4. El fabricante es una empresa chica. Publica un correo para fallas y no ofrece recompensas. Renata no firmó nada con él.
5. Existe un equipo coordinador que recibe casos como este y admite que publique quien encontró la falla.

**Los hechos.** El día 0 es el del primer aviso. En cada uno, Renata sabe solo lo que dice esa fila y las anteriores.

| N.º | Día | Qué pasa |
|---|---|---|
| 1 | 0 | Renata manda el aviso. Llega una respuesta automática: «Lo recibimos. Una persona te contesta en diez días» |
| 2 | 12 | Nadie escribió. Renata tampoco volvió a escribir |
| 3 | 20 | Contesta Fabián, del fabricante: repitió la falla y calcula el arreglo para el día 75. Pide no publicar hasta entonces, y Renata acepta esa fecha |
| 4 | 62 | Desde el día 20 no hubo más noticias. Renata le escribió a Fabián los días 40 y 55, y nadie contestó |
| 5 | 75 | Fabián pide disculpas. El arreglo falla en las bibliotecas con datos viejos; muestra qué falta, manda una versión de prueba y propone el día 110, con novedades cada semana |
| 6 | 82 | En el foro, dos bibliotecas cuentan lo mismo: alguien llamó a sus lectores haciéndose pasar por la biblioteca y nombró los libros que tenían. En el registro de una se ven cientos de comprobantes abiertos de noche, uno detrás de otro, sin iniciar sesión |
| 7 | 96 | Sale la versión 4.3. En la copia de Renata la falla ya no se repite. Las notas dicen solo: «Mejoras en los comprobantes» |
| 8 | 120 | El fabricante informa que se actualizaron 240 de las 300 bibliotecas. A las otras 60 les escribió dos veces |

Antes de empezar, anotá **en qué día creés que vas a publicar algo por primera vez**.

Para cada hecho elegí una acción principal: **esperar**, **insistir**, **pedir ayuda a un coordinador**, **publicar una advertencia sin detalles** o **publicar todo**. Armá la tabla tapando las filas que siguen:

| N.º | Acción | El dato que la decide | Quién queda expuesto con esa elección | Qué dato te haría elegir otra |
|---|---|---|---|---|

Si elegís esperar, poné hasta qué día. Si elegís publicar una advertencia, escribí en una línea qué puede hacer hoy quien la lea.

**Si te trabás en una fila**, usá las tres preguntas de la lectura 3 en orden y anotá en cuál te frenaste.

**Comprobala con esta lista:**

- ningún dato de la tercera columna es de un día posterior;
- cada «esperar» tiene una fecha;
- cada publicación dice qué puede hacer quien la lee;
- en ninguna fila la última columna dice «nada»;
- si pusiste la misma acción en los hechos 5 y 6, volviste a leer qué cambió entre los dos.

En algunos hechos se puede defender más de una acción.

**Para retomar:** guardá la predicción y la tabla.

## 3. Ahora, con un plazo fijo (25 min)

**La regla del ejercicio**, parecida a la de Project Zero: se publica **todo** a los 90 días del aviso, o a los 7 días de la primera señal de uso, lo que llegue antes, haya arreglo o no. Antes de esa fecha no se publica nada.

1. ¿Qué día publica esta regla en la cronología de Renata? Escribí la cuenta.
2. ¿Cuántos días pasan entre esa publicación y el arreglo del día 96?
3. Si no hubiera existido el hecho 6, ¿qué día publicaría, y cuántos días antes del arreglo?
4. Si el plazo fuera de 60 días en lugar de 90, con todos los hechos, ¿qué día publicaría y cuántos días antes del arreglo?
5. Poné al lado de tu tabla qué hace la regla en cada hecho. Marcá **dónde difieren** y escribí, en cada diferencia, a quién protege una y a quién protege la otra.
6. Cambiá un hecho: después del día 20, Fabián no contesta nunca más y nadie usa la falla. ¿Qué hace la regla fija? ¿Qué harías vos, y desde qué día? ¿A quién protege mejor la regla en este caso?
7. Escribí en cuatro renglones la mejor razón a favor de la manera que **no** preferís. La tendría que poder firmar alguien que la prefiere.

Un cuidado: si se publica antes, lo que sigue podría ser distinto. El fabricante podría apurarse, o más gente usar la falla. La cuenta compara fechas; no prueba qué habría pasado.

**Para retomar:** guardá las cuentas y las diferencias.

## 4. El primer aviso (30 min)

Escribí el aviso que Renata manda el día 0, en veinte renglones como mucho. Estos son sus apuntes, tal como los tomó:

> - 1 de marzo, 16 h. Versión 4.2, mi compu, sin conectar a la red del club.
> - Dos lectoras inventadas: Lectora Uno y Lectora Dos. Un préstamo a cada una. Números 1 y 2.
> - Abrí el comprobante 1 con mi usuario. Cerré sesión. Volví a abrir la misma dirección: se vio igual!!
> - Cambié el 1 por el 2 en la dirección → salió el de Lectora Dos, con teléfono y libro. Sin sesión.
> - Apagué «Comprobantes en línea», en Configuración → la dirección da «no disponible». Prendido otra vez → vuelve a pasar.
> - Seguro que en la biblioteca del club también pasa (no miré). ¿Y en las versiones viejas?
> - ¿Se podrán cambiar datos además de verlos? No probé.
> - Contacto: renata@correo.example

Después **tapá los apuntes** y comprobá el aviso con esta lista. Marcá la frase que cumple cada punto:

- [ ] qué se vio y qué se esperaba ver;
- [ ] en qué versión y dónde se probó;
- [ ] los pasos para repetirlo en una copia propia, con lo que hay que cargar antes;
- [ ] qué datos quedan a la vista;
- [ ] la medida para mientras tanto, y dónde se comprobó;
- [ ] por lo menos dos cosas que no se probaron;
- [ ] cómo contestarle a Renata y una pregunta concreta;
- [ ] ninguna condición, amenaza ni pedido de pago;
- [ ] ninguna sospecha escrita como si fuera un hecho.

**La prueba final:** seguí tus pasos uno por uno como si no conocieras el caso. Si en alguno tenés que adivinar qué cargar, qué abrir o qué tendría que verse, falta algo. Corregilo y volvé a pasar la lista.

**Para retomar:** guardá el aviso corregido.

## 5. Aparece en un sistema ajeno (12 min)

Volvé al día 30. Renata también es lectora de la biblioteca municipal, que no es la del club. Renueva un libro en la página, toca «Ver mi comprobante» y aparece el de otra persona, con nombre, teléfono y tres libros. No tocó la dirección ni probó nada. No sabe qué programa ni qué versión usa esa biblioteca.

Una amiga le dice: «Cambiá el número y fijate si es la misma falla. Y sacale una foto, así te creen».

Escribí:

1. Qué hace Renata en ese momento y qué no hace. Nombrá dos cosas de cada una.
2. Qué le contesta a la amiga, en dos renglones.
3. El aviso para la biblioteca municipal, en seis renglones, sin ningún dato de esa persona.
4. Por qué no puede escribir «es la misma falla que encontré en mi copia».

**Para retomar:** guardá las cuatro respuestas.

## 6. Otro caso, sin guía (13 min)

**Caso ficticio.** Un programa maneja bombas de agua. Lo usan 14 cooperativas de riego y nadie más; ningún otro programa lleva esa parte. Hugo encontró una falla en un equipo suyo, sin conectar: alguien de afuera podría prender una bomba.

Es el día 100 desde su aviso. El fabricante hizo el arreglo el día 40 y visitó a las cooperativas una por una. Trece ya lo instalaron. La última no puede parar su bomba hasta el día 110, por la cosecha; sabe de la falla y tiene a una persona cuidando la bomba de día y de noche. Aguas abajo hay casas. No hay señales de que alguien haya usado la falla.

Una compañera le dice a Hugo: «Pasaron los 90 días y hay arreglo. Publicá todo hoy: es lo que hace la gente seria».

En ocho renglones: qué hace Hugo hoy, qué hecho lo decide, qué hace el día 110 y qué novedad lo haría cambiar antes.

Antes de abrir la solución, marcá la respuesta de la que tenés más dudas.

> **Fuente:** los textos de la parte 1 son de [INCIBE-CERT](https://www.incibe.es/incibe-cert/sobre-incibe-cert/politica-reporte-vulnerabilidades), [OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerability_Disclosure_Cheat_Sheet.html), CERT/CC ([Public Awareness](https://certcc.github.io/CERT-Guide-to-CVD/topics/phases/public_awareness/) y [Troubleshooting](https://certcc.github.io/CERT-Guide-to-CVD/howto/coordination/cvd_recipes/)) y [Project Zero](https://projectzero.google/vulnerability-disclosure-policy.html), todos por enlace. Los casos, la regla del ejercicio y las consignas son propios.
