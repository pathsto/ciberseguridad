# Desafío 3 · Reconstruir una decisión automática que salió mal: quién podía frenarla, quién la explica y quién repara

Cubre las clases 8 a 11 y se resuelve con lo visto hasta la 11.

**Alcanza con las clases esenciales.** La 8, la 10 y la 11 ayudan, pero son para profundizar: no hacen falta.

Catorce personas que habían pagado perdieron su puesto en un mercado, y el mensaje dice que fue «un error del sistema». Reconstruís qué pasó, repartís lo que le toca a cada parte, escribís el mensaje que debió llegar y cambiás el procedimiento. Validás tu trabajo con un agente o con la lista para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: tus clases.** Podés releer las clases 8 a 11. El asistente entra recién para validar.
- **Dónde se hace.** En papel, con calculadora. Para validar con un agente vas a tener que pasar tu trabajo a texto.
- **Cuánto lleva.** Entre dos horas y media y tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con la clase 12 o con el proyecto aunque no lo hayas terminado.

## El caso

Caso ficticio, con números inventados. Un mercado de flores les alquila puestos a 400 personas, que venden ahí de martes a sábado. Desde enero usa un **agente**: un programa que recibe un objetivo, decide los pasos y los hace. Esto es todo lo que se sabe:

1. El alquiler del mes se paga hasta el día 10, por transferencia o en efectivo, en la ventanilla del mercado. Quien paga en efectivo se lleva un recibo con número.
2. Las transferencias se cargan solas en el sistema. Los recibos de la ventanilla se cargan a mano, los lunes a las 8.
3. El reglamento dice: «Pierde el puesto quien no pagó». A eso le dicen dar de baja. El puesto de una baja del viernes se le puede dar a otra persona desde el sábado a las 6.
4. En enero, Perla, la administradora, puso a trabajar el agente. Todos los viernes a las 9 busca los alquileres sin pago cargado y propone las bajas. A las 12 las hace, también las que nadie contestó.
5. La guía del agente dice: «No distingue un pago que falta de uno que todavía no se cargó. Si los pagos se cargan con demora, active la opción *Esperar a la próxima carga*». Perla leyó la guía antes de ponerlo a trabajar. Es la única que puede cambiar las opciones.
6. Antes, este trabajo lo hacían Ramón, 20 horas por semana, y Vilma, 3 horas, los viernes de 9 a 12. Si un pago no figuraba, llamaban a la ventanilla.
7. Perla calculó que el agente dejaba libres esas 23 horas. Pasó a Ramón a otro sector. Vilma sigue los viernes de 9 a 12, ahora para revisar lo que propone el agente.
8. Revisar bien una propuesta lleva 6 minutos: hay que llamar a la ventanilla, que atiende de lunes a viernes de 9 a 18, y preguntar por el recibo. En una semana común hay 90 propuestas.
9. La pantalla de Vilma muestra el número de puesto y «alquiler sin pagar». No dice que puede faltar cargar un recibo. Vilma puede rechazar cualquier propuesta. Nadie le pasó la guía.
10. Quien pierde el puesto recibe este mensaje en el teléfono: «Su puesto fue dado de baja por incumplimiento. Mensaje automático. Consultas: consultas@mercado.example». Ese correo lo leía Ramón. Desde enero no lo lee nadie.
11. Perla puede anular una baja en el momento. También la comisión del mercado, que atiende todos los días de 6 a 20 en el teléfono 555-0163. El mensaje no la nombra. Si alguien debe de verdad y paga antes de las 20 del viernes, la comisión también anula la baja.

**Lo que pasó en junio.** Está desordenado:

- **a.** Sábado 12, 6:30. Elba llega con sus flores y encuentra a otra persona en su puesto. Muestra el recibo 2207. El portero le dice: «Escriba al correo de consultas». Escribe, y nadie contesta.
- **b.** Viernes 11, 9:00. El agente propone 120 bajas.
- **c.** Enero. Ramón le escribe a Perla: «Los pagos de la ventanilla entran los lunes. Si el agente mira los viernes, va a echar a gente que pagó». Perla contesta: «Lo vemos sobre la marcha».
- **d.** Lunes 14, 8:00. Se cargan los recibos. Catorce de las 120 bajas eran de personas que habían pagado en la ventanilla antes del 10. Las otras 106 no habían pagado.
- **e.** Viernes 11, 12:00. El agente hace las 120 bajas: 96 aprobadas por Vilma y 24 sin contestar. A las 12:05 manda los mensajes.
- **f.** Miércoles 9. Elba paga el alquiler en la ventanilla. Le dan el recibo 2207.
- **g.** Viernes 11, 11:40. Vilma le escribe a Perla: «Son 120 y no llego a llamar por ninguna. ¿Freno todo?». Perla lo lee a las 11:50 y no contesta.
- **h.** Lunes 14, 10:00. Perla publica: «Por un error del sistema se dieron de baja algunos puestos».
- **i.** Sábado 12, 7:00. Las catorce personas que habían pagado encontraron su puesto ocupado. No pudieron vender, y las flores que llevaban se echaron a perder.

Nada de esto es asesoramiento legal: qué exige la ley depende del lugar, y acá no lo miramos.

## Qué hay que hacer

Si te apoyás en algo que el caso no dice, aclaralo: «lo supongo», «puede» o «no se sabe».

Antes de empezar, anotá quién te parece el mayor responsable. Es para vos: comparalo después con la parte 2.

**1. Reconstruir.**

1. Ordená los hechos, de la *a* a la *i*, en una línea de tiempo.
2. Marcá **tres momentos** en los que alguien podía frenar el daño. Para cada uno: quién, qué podía hacer y qué línea o letra lo muestra. Por lo menos uno tiene que ser posterior a las 12 del viernes.
3. Hacé estas cuentas: cuántos minutos tuvo Vilma para cada propuesta, en promedio; cuántas horas hacían falta para revisar bien las 120; cuántas revisiones completas entraban en su turno.
4. Hacé la cuenta de una semana común: cuántas horas lleva revisar bien, cuántas horas quedan libres de verdad de las 23, y cuántas horas le faltan a Vilma.
5. ¿La aprobación de Vilma podía frenar el error? Contestá por separado si tuvo **información**, **tiempo** y **poder**.

**2. Repartir.** Contestá las cuatro preguntas, con la línea o la letra que apoya cada respuesta:

1. ¿Qué lo **causó**? Por lo menos cuatro causas.
2. ¿Quién tenía que **prevenirlo**? Mirá a Perla, a Vilma, a Ramón y a la empresa que hizo el agente. A alguien le toca si sabía o podía saber, podía hacer algo **y** era su tarea. Si falta una de las tres, decí cuál. Si el caso no alcanza para saberlo, decilo.
3. ¿Quién **repara**, y qué hace por las catorce personas?
4. ¿Quién **rinde cuentas**, ante quién, y qué tiene que explicar?

Después reescribí el mensaje de Perla (*h*) para que diga quién hizo o decidió qué. Y nombrá un hecho que, si fuera otro, cambiaría tu reparto.

**3. Explicar.** Escribí el mensaje que tendría que recibir quien pierde el puesto un viernes, con el procedimiento y los horarios de hoy, en 120 palabras como mucho. Donde vayan los datos de cada persona, poné un hueco, como `[mes]`. Tiene que decir qué se decidió y quién lo decidió, con qué dato, cómo se corrige, quién revisa, hasta cuándo y qué pasa mientras tanto. No prometas nada que el caso no permita.

Probalo con dos personas. Para cada una, copiá la frase de tu mensaje que le sirve en cada paso:

- **Elba** pagó en efectivo y tiene el recibo.
- **Toribio** no pagó, y puede pagar hoy a la tarde.

**4. Que no vuelva a pasar.** Escribí cómo van a funcionar las bajas desde ahora:

1. qué hace solo el agente, qué espera a una persona y qué ve esa persona antes de contestar;
2. la cuenta de las horas, para una semana común y para una como la del 11 de junio: tienen que entrar. Si hacen falta más horas, decí de dónde salen y quién lo decide;
3. por qué las catorce personas no habrían perdido el puesto;
4. con las horas que queden libres de verdad, si queda alguna, qué hacés y quién lo decide. Decí quién gana y quién pierde con tu plan;
5. la mejor razón en contra de tu plan, y qué le contestás.

## Qué tenés que lograr

1. **Reconstruís qué pasó** y mostrás quién podía frenarlo, con las cuentas del tiempo.
2. **El reparto tiene hechos.** Alguien repara, alguien rinde cuentas y nadie carga con lo que no podía saber o frenar.
3. **El mensaje lleva a alguien que puede cambiar la decisión.**
4. **Tu procedimiento frena el error** y entra en las horas que hay.

Hay más de un reparto y más de un procedimiento que se pueden defender.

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
- **Si discute una cuenta,** hacela de nuevo con las líneas 6 a 8.
- **Si carga o descarga a alguien,** pedile la línea que muestra qué sabía, qué podía hacer y qué le tocaba.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te escribe la respuesta o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados, una respuesta que alcanza, otras que también sirven y una lista por objetivo. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y buscaste en tu texto la frase o la cuenta que muestra cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. Las sugerencias que te haga el agente las tomás o no.

## Si te trabás

- **Las horas libres te dan 23.** Falta restar lo que lleva revisar. Volvé a la [lectura 1 de la clase 8](../../clases/08-que-cambia-en-un-trabajo/lectura-1.md).
- **No sabés si la aprobación de Vilma cuenta.** Mirá las tres condiciones por separado. Volvé a la [lectura 1 de la clase 9](../../clases/09-aprobar-no-es-decidir/lectura-1.md).
- **Tu mensaje se corta con Elba.** Seguí solo lo que dice, como si no conocieras el caso. Volvé a la [lectura 2 de la clase 10](../../clases/10-explicar-y-reclamar/lectura-2.md).
- **Todo te apunta a una sola persona.** Contestá las cuatro preguntas de a una. Volvé a la [lectura 2 de la clase 11](../../clases/11-quien-responde/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los números y las consignas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
