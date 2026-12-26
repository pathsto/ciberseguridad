# Desafío 2 · Achicar lo que un sistema sabe de las personas y comprobar a quién trata peor

Cubre las clases 4 a 7 y se resuelve con lo visto hasta la 7.

La puerta de un galpón de oficios sabe demasiado de quienes entran, y a algunos los deja afuera más que a otros. Decidís qué datos sobran sin romper lo que tiene que andar, contás los errores de cada turno y contestás a una propuesta para vigilar más. Validás tu trabajo con un agente o con la lista para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: tus clases.** Podés releer las clases 4 a 7. El asistente entra recién para validar.
- **Dónde se hace.** En papel, con calculadora. Para validar con un agente vas a tener que pasar tu trabajo a texto.
- **Cuánto lleva.** Unas dos horas y media. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 8 o con el proyecto aunque no lo hayas terminado.

## El caso

Caso ficticio, con números inventados. Un galpón alquila mesas de trabajo y máquinas a 130 personas que hacen muebles, cerámica y arreglos. En la puerta hay una cámara y un **agente**: un programa que mira, decide y actúa. Esto es todo lo que se sabe:

1. La mayoría vive de lo que hace ahí. Se paga por adelantado cada seis meses, y lo pagado no se devuelve.
2. Hay dos turnos, de día y de noche. Casi todas las personas del turno noche trabajan en otro lugar durante el día.
3. Cada persona entra con su tarjeta. Antes de darle una, el galpón le da un curso de seguridad. Con la puerta abierta, se puede usar cualquier máquina.
4. En abril, alguien entró con la tarjeta de otra persona. No había hecho el curso, usó la sierra y se lastimó la mano. Es el único accidente que hubo.
5. Desde mayo, el agente compara la foto de quien entra con la que esa persona dejó al inscribirse. Si no le parecen iguales, no abre. Quien queda afuera toca el timbre y espera a Dardo, el encargado, unos 15 minutos.
6. Cada mes se cobran las horas de mesa de más. Una factura se puede discutir hasta 30 días después de recibirla.
7. Lo guardado lo ven Ivonne, la dueña, y Dardo.
8. Una vez por mes se juntan quienes alquilan. Esa reunión puede cambiar o frenar cualquier regla del galpón, también una de Ivonne.

**Las cuatro funciones del sistema.** Son las únicas cosas que tiene que poder hacer:

- **F1.** Abrirle a quien alquila y ya hizo el curso.
- **F2.** Saber quién está adentro si hay una emergencia, y a quién avisarle.
- **F3.** Cobrar las horas de mesa y contestar si alguien discute una factura.
- **F4.** Frenar a quien quiere entrar con la tarjeta de otra persona.

**Lo que guarda hoy:**

| Dato | Cuánto se guarda |
| --- | --- |
| a. Nombre, número de tarjeta y fecha del curso | Mientras alquila |
| b. Foto que dejó al inscribirse | Mientras alquila |
| c. Foto de cada entrada | Dos años |
| d. Hora de cada entrada y de cada salida | Para siempre |
| e. Copia del documento. Se pidió al inscribirse, para comprobar el nombre | Para siempre |
| f. Qué máquina usa cada persona y a qué hora | Un año |
| g. Sonido de la puerta. Vino prendido con la cámara | Un mes |
| h. Teléfono de alguien a quien avisarle en una emergencia | Mientras alquila |
| i. Correo. Sirve para mandar la factura. También se le pasa a una marca de herramientas, que manda ofertas | Mientras alquila |

**El cartel de la puerta.** Es todo lo que se le informa a la gente:

> «Al pasar tu tarjeta aceptás que usemos tus datos para la seguridad y la mejora del servicio, y que los compartamos con empresas amigas.»

No hay manera de contestar que no. Quien no pasa la tarjeta no entra.

Nada de esto es asesoramiento legal: qué exige la ley depende del lugar, y acá no lo miramos.

## Qué hay que hacer

**1. Un «acepto» que no se eligió.**

1. Decidí si pasar la tarjeta vale como un sí para **pasarle el correo a la marca de herramientas**. Contestá las cuatro preguntas: qué se informó, si se entiende, qué le pasa a quien dice que no, y para qué y para quién vale. Citá el cartel o una línea en cada una.
2. ¿Hay algo que el galpón necesita sí o sí para abrir la puerta, y que por eso no tiene sentido preguntar? Decí qué, y qué corresponde hacer en lugar de preguntar.
3. Escribí un texto nuevo, de 150 palabras como mucho, con dos partes: lo que **se informa** y lo que **se pregunta**. Si preguntás algo, tiene que poder contestarse que no, y tiene que decir qué pasa en ese caso.

**2. Pedir lo justo.** Armá una tabla con los nueve datos: **dato**, **función** (F1 a F4, o ninguna), **qué hacés** (dejar, achicar o sacar), **cuánto se guarda y por qué**, y **qué deja de poder hacerse sin él**.

Después comprobá: para cada función, escribí con qué datos de los que quedaron se sigue haciendo. Si alguna ya no anda, corregí la tabla. Terminá con una cosa que el galpón pierde con tu versión.

Revisá también que el texto de la parte 1 diga lo mismo que tu tabla.

**3. A quién trata peor.** Dardo revisó a mano 600 entradas de tres meses y anotó cuáles eran con la tarjeta de otra persona. Para este ejercicio, lo que anotó es correcto.

| Mes | Turno | Tarjeta propia: pasó | Tarjeta propia: frenada | Tarjeta ajena: pasó | Tarjeta ajena: frenada |
| --- | --- | --- | --- | --- | --- |
| Mayo | Día | 118 | 7 | 2 | 5 |
| Mayo | Noche | 47 | 13 | 2 | 4 |
| Junio | Día | 122 | 6 | 1 | 6 |
| Junio | Noche | 50 | 11 | 2 | 5 |
| Julio | Día | 121 | 6 | 2 | 4 |
| Julio | Noche | 47 | 12 | 1 | 6 |

1. Sumá los tres meses para cada turno.
2. Para cada turno calculá, con la división escrita: de las entradas con tarjeta **ajena**, qué porcentaje se frenó; de las entradas con tarjeta **propia**, qué porcentaje se frenó por error; de las **frenadas**, qué porcentaje era con tarjeta ajena.
3. Ivonne dice: «Frena tres de cada cuatro tarjetas ajenas, de día y de noche. El trato es parejo». Contestale en cuatro renglones: qué parte es cierta, qué no está mirando y quién paga ese error, y cómo.
4. Escribí una causa posible que no sea una intención, y qué dato la pondría a prueba.
5. Proponé un cambio. Decí qué número tendría que moverse si funciona, y qué se puede perder.

**4. Una medida nueva.** Ivonne propone, por el accidente de abril: «Poner cámaras en todo el galpón. Que el agente anote quién trabaja de manera insegura, con su nombre, y me mande la lista todos los lunes. Guardamos todo un año». Decidí: **rechazarla** o **achicarla** hasta que se justifique. Escribí:

1. qué busca la medida y qué hecho la sostiene. ¿Habría frenado lo de abril, tal como la propone?
2. algo que mire menos a las personas y sirva para lo mismo;
3. tu decisión, y qué harías con lo que pasó en abril. Si lo que proponés junta datos de alguien, poné qué dato mínimo, quién lo mira, cuánto se guarda y por qué, cómo se avisa y a quién se le reclama. Si no junta ninguno, decilo;
4. la mejor razón de quien prefiere otra cosa, y qué le contestás;
5. un hecho que te haría cambiar de decisión.

## Qué tenés que lograr

1. **El sí se puede elegir.** Explicás por qué el de hoy no vale, y tu texto separa lo que se informa de lo que se pregunta.
2. **Queda lo justo.** Cada dato que dejás sirve a una función, tiene un plazo con su razón, y las cuatro funciones siguen andando.
3. **Las cuentas por turno muestran quién paga el error.**
4. **La medida nueva se decide con un motivo,** con límites si junta datos, y con la mejor razón en contra.

Hay varias tablas, textos y decisiones que sirven.

## Qué entregás

Un solo texto con las cuatro partes numeradas.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro hay resultados.
2. Pegalo en un chat nuevo del asistente que uses. Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»**, con una frase o una cuenta de tu trabajo. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**No le pedís que decida por vos.** El agente mira si tus razones se apoyan en los hechos y si están todas las piezas. Si un «todavía no» discute tu conclusión y no nombra algo que falta, no cuenta.

**El agente puede equivocarse**, también cuando suena seguro. No le creas sin mirar:

- **Buscá cada cita en tu texto.** Si la frase no está, o no dice eso, pedile que revise.
- **Si dice que un hecho no sale del caso,** buscá la línea vos.
- **Si dice que sobra un dato que dejaste,** mirá qué función escribiste al lado y pedile que te diga por qué esa función anda sin él.
- **Si discute una proporción,** hacé la división de nuevo: primero, de qué total es.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te escribe la respuesta o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados, una respuesta que alcanza, otras que también sirven y una lista por objetivo. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y buscaste en tu texto la frase o la cuenta que muestra cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. Las sugerencias que te haga el agente las tomás o no.

## Si te trabás

- **No sabés si algo se pregunta o se informa.** Pensá qué pasaría si alguien dijera que no. Volvé a la [lectura 2 de la clase 4](../../clases/04-consentir/lectura-2.md).
- **Todos los datos te parecen útiles.** Tapá uno e intentá hacer las cuatro funciones sin él. Volvé a la [lectura 2 de la clase 5](../../clases/05-el-mismo-dato/lectura-2.md).
- **No sabés por qué total dividir.** Leé la pregunta desde «de las…»: lo que sigue es el total. Volvé a la [lectura 1 de la clase 6](../../clases/06-errores-por-grupo/lectura-1.md).
- **No sabés si la medida tiene motivo.** Preguntate si, con ella prendida, lo de abril no habría pasado. Volvé a la [lectura 1 de la clase 7](../../clases/07-vigilar-para-proteger/lectura-1.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los números y las consignas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
