En un guardamuebles hay una regla para que nadie se lleve lo ajeno, y diez hojas que parecen mostrar que se cumple. También hay un plan para cuando se rompe la computadora. Comprobás las dos cosas, y las arreglás donde fallan.

<!-- con-niveles
**Usa clases para profundizar en todo el desafío:** la 4, la 5 y la 6. Si hiciste solo las esenciales, dejalo para cuando hagas esas clases.
-->

- **Ayuda permitida: las lecturas de las clases 4 a 6.** El asistente entra recién cuando terminaste, si querés pistas.
- **Dónde se hace.** En papel, con calculadora, o en un archivo tuyo. Si vas a usar un asistente, conviene un archivo, para poder pegarlo. Podés cortar al terminar cualquier parte.

## El caso

Caso ficticio, con datos inventados. En un guardamuebles, la gente alquila bauleras con número para dejar sus cosas. Hoy es lunes 14 de junio de 2027. Esto es todo lo que se sabe:

1. El servicio que más importa es **retirar**: alguien viene, se abre el portón de su baulera y se lleva algo. Se atiende de lunes a sábado, de 9 a 18.
2. Ercilia dirige y está de lunes a sábado. En el mostrador atiende Berta, de lunes a viernes, y Mirna, los sábados. Saúl acompaña cada carga, de lunes a sábado.
3. El **programa de fichas** está en la computadora del mostrador. De cada baulera guarda el nombre, el documento y el teléfono de quien la alquila, los turnos dados y las salidas.
4. Los turnos los da `turnos`, un **agente**: un programa que lee los mensajes, decide una hora y la anota en el programa de fichas. Sin ese programa no puede leer ni anotar nada.
5. Antes de cada salida se completa a mano una **hoja de salida**: la baulera, la hora en que se comparó el documento con la ficha, si coincide y las iniciales de quien comparó.
6. El portón anota solo cada salida, con día, hora y baulera. Nadie puede cambiar esa lista, y está completa. Su reloj marca la misma hora que el del mostrador.
7. Desde mayo, por decisión de Ercilia, Saúl le saca una foto a cada carga que sale. La pide el seguro.

**Las reglas de hoy**

- **A.** Antes de cada salida, Berta compara el documento de quien retira con la ficha.
- **B.** No se sacan fotos en el depósito.
- **C.** Los datos de las fichas no se imprimen.
- **D.** Los viernes, quien atiende el mostrador imprime la lista de bauleras, con nombre, documento y teléfono, y la guarda en la caja fuerte.
- **E.** Las fichas se tratan con la debida reserva.

**Cuatro momentos de una semana**

- **a.** Martes, 11:00. Saúl le saca una foto a una carga que sale.
- **b.** Jueves, 15:00. Un hombre le pregunta a Berta de quién es la baulera 12.
- **c.** Viernes, 17:30. Berta tiene que imprimir la lista.
- **d.** Sábado, 10:00. Mirna recibe a alguien que viene a retirar un sillón.

**Las salidas del 7 al 12 de junio.** Hay diez de cada lado:

| Portón | Baulera | Se abrió | | Hoja | Baulera | Se comparó | Iniciales |
| --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | 14 | lunes 7, 10:15 | | H1 | 14 | lunes 7, 10:05 | B |
| P2 | 31 | lunes 7, 16:40 | | H2 | 31 | lunes 7, 16:30 | B |
| P3 | 8 | martes 8, 11:05 | | H3 | 8 | martes 8, 10:55 | B |
| P4 | 22 | miércoles 9, 9:30 | | H4 | 22 | miércoles 9, 9:20 | B |
| P5 | 14 | miércoles 9, 15:10 | | H5 | 14 | miércoles 9, 15:00 | B |
| P6 | 40 | jueves 10, 12:20 | | H6 | 40 | jueves 10, 12:10 | B |
| P7 | 5 | jueves 10, 17:45 | | H7 | 5 | jueves 10, 17:55 | B |
| P8 | 27 | viernes 11, 10:50 | | H8 | 27 | viernes 11, 10:40 | B |
| P9 | 33 | viernes 11, 16:05 | | H9 | 33 | viernes 11, 15:55 | B |
| P10 | 19 | sábado 12, 11:30 | | H10 | 12 | viernes 11, 16:20 | B |

En las diez hojas dice «coincide: sí».

**Otras cuatro evidencias**

- **E1.** La hoja con las reglas A a E.
- **E2.** Una foto de hoy del talonario de hojas de salida, sobre el mostrador.
- **E3.** Mirna dice: «El sábado comparé el documento. Me olvidé de la hoja».
- **E4.** Hoy Ercilia fue al mostrador con un documento que no coincidía, para probar. Berta lo comparó y no abrió.

**Si se rompe la computadora del mostrador.** Los dos límites los puso Ercilia:

- **Tiempo:** 6 horas. Quien contrató un flete lo pierde si espera más.
- **Datos:** 4 horas. Lo de las últimas 4 horas se puede volver a armar con las hojas de salida y los mensajes.

Las copias del programa se hacen todas las noches a las 21, en un servidor de afuera. Lo arregla un técnico externo, que hace una cosa por vez, en este orden:

| Paso | Cuánto lleva | Qué necesita antes |
| --- | --- | --- |
| 1. Conseguir otra computadora | 3 h | Nada |
| 2. Instalar el programa de fichas | 1 h | Paso 1 |
| 3. Traer la última copia | 2 h | Paso 2 |
| 4. Volver a conectar el agente | 1 h | Paso 3 |
| 5. Cargar lo anotado en papel | 30 min | Paso 3 |

Se vuelve a retirar normalmente cuando el programa anda **y** lo anotado en papel está cargado.

**El plan, impreso y pegado al lado del mostrador**

1. Decide empezar Ercilia. Si no está, quien atiende el mostrador.
2. Se llama al técnico. Su teléfono está en el programa de fichas.
3. La clave de la copia está en un sobre cerrado, en la caja fuerte. La abren Ercilia o quien atiende el mostrador.
4. Mientras tanto se retira igual, sin comparar, y se anota en papel.
5. A quienes tienen turno les avisa el agente.
6. Terminó cuando el programa abre.

El jueves 20 de mayo lo leyeron en voz alta entre todos. Llevó 25 minutos y a nadie le pareció mal.

Las reglas son de este guardamuebles inventado. Nada de esto es asesoramiento legal.

## Qué hay que hacer

Si te apoyás en algo que el caso no dice, aclaralo: «lo supongo», «puede» o «no se sabe».

Antes de empezar, anotá si te parece que la regla A se cumplió en las diez salidas. Es para vos: comparalo después con la parte 2.

**1. Una regla que se pueda cumplir.**

1. Para cada momento, de la *a* a la *d*, decí qué regla o reglas toca y cómo choca: **se contradicen**, **falta alguien**, **prohíbe lo que ya se decidió** o **no se nota** si se cumplió.
2. Reescribí la regla A con sus cinco partes: quién, qué hace, cuándo, qué dato lo muestra y qué se hace si no se puede. Tiene que servir también los sábados. Agregá qué **no** muestra ese dato.
3. La dueña de la baulera 31 está internada y quiere que su hija retire una cama el jueves 17. El documento no va a coincidir. Escribí la excepción: qué regla no se cumple y por qué, quién la pide y quién la da, hasta cuándo vale y qué se hace a cambio.

**2. ¿Se cumplió?**

1. Para E1 a E4 decí qué muestra cada una: que la regla está **escrita**, que **existe**, que **funcionó**, o **ninguna de las tres** por sí sola. Agregá algo que no muestra.
2. Cruzá las salidas del portón con las hojas, una por una. ¿En cuántas se comparó antes de abrir? ¿Qué pasa con las demás? ¿Qué hoja no tiene salida?
3. Ercilia dice: «Diez salidas y diez hojas: se cumplió siempre». Escribí la conclusión que sí se puede firmar, con cinco partes: control, período, casos mirados, qué se encontró y qué no se sabe.
4. Suponé que en lugar de mirar todas hubieras sorteado dos de las diez salidas. ¿En cuántas de las parejas posibles no habrías visto ninguna falla? ¿Y si las dos las elige Berta?

**3. ¿Vuelve a tiempo?** Suponé que la computadora se rompe el martes 15 de junio a las 9:30. La copia del lunes a la noche abre bien.

1. ¿A qué hora se vuelve a retirar normalmente con el orden de hoy? ¿Y con el mejor orden? ¿Alguno entra en el límite?
2. ¿Cuántas horas de datos se pierden ese día? ¿Y en el peor caso?
3. Hay cinco mejoras. Para cada una decí qué cambia y si alcanza:
   - **v.** Copiar cada 4 horas.
   - **w.** Tener una computadora de reserva: el paso 1 pasa a llevar 30 minutos.
   - **x.** Sumar a otra persona que conecte el agente mientras el técnico sigue.
   - **y.** Copiar dos veces por día, a las 9 y a las 21.
   - **z.** Un disco más rápido: el paso 3 pasa a llevar 1 hora y 45 minutos.
4. Elegí la menor cantidad de mejoras que cumple los dos límites, y mostrá la cuenta.

**4. Un plan que se pueda seguir.**

1. Cuatro de las seis líneas del plan fallan. Decí cuáles y por qué.
2. Reescribilas. Con el programa caído, nadie se lleva nada sin que se compare algo que esa persona no trajo.
3. ¿Qué muestra la lectura del 20 de mayo y qué no? Escribí una prueba que muestre si el plan entero llega a tiempo: qué se hace, dónde, qué se mide, qué se ve al final, quién la hace y qué día.

## Qué entregás

Un solo texto con las cuatro partes numeradas.

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae los resultados, una respuesta completa, otras que también sirven y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Seguí objetivo por objetivo.** Compará tu trabajo con lo que pide cada uno, no con las palabras del ejemplo.
3. **Buscá en tu texto** la frase o la cuenta que muestra cada cosa.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, la frase o la cuenta tuya que lo muestra. Lo decidís vos.

**Para comprobar un dato:**

- **Una salida:** poné el dedo en el renglón del portón y buscá su hoja por la baulera y el día. Después mirá las horas.
- **Una hora de vuelta:** sumá desde las 9:30, paso por paso.
- **Una línea del plan:** preguntate si lo que usa anda con la computadora rota.

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución. Sirve uno gratuito.

- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje.
- **Por cada objetivo contesta** «logrado» o «todavía no», con la frase o la cuenta tuya que lo muestra. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.
- **No decide por vos.** Si un «todavía no» discute tu decisión y no nombra algo que falta, no cuenta. Las sugerencias las tomás o no.

**Puede equivocarse**, también cuando suena seguro. No le creas sin mirar:

- **Buscá cada cita en tu texto.** Si la frase no está, o no dice eso, pedile que revise. Hacelo también cuando diga «logrado».
- **Si dice que un hecho no sale del caso,** buscá la línea vos.
- **Si discute una cuenta o un cruce,** hacelo de nuevo.
- **Si te dice que tu regla no se puede cumplir,** pedile el día y la hora en que falla.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise. Que cambie de opinión solo porque insististe no prueba nada.
- Si inventa reglas, te escribe la respuesta o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **No sabés cómo choca una regla.** Seguí a la persona a esa hora y leé las cinco reglas, no la primera. Volvé a la [lectura 2 de la clase 4](../../clases/04-una-politica-que-alguien-pueda-cumplir/lectura-2.md).
- **A tu excepción le falta algo.** Contestá las cuatro preguntas de la [lectura 3 de la clase 4](../../clases/04-una-politica-que-alguien-pueda-cumplir/lectura-3.md).
- **Los totales te dan bien.** Cruzá caso por caso. Volvé a la [lectura 2 de la clase 5](../../clases/05-que-evidencia-alcanza/lectura-2.md).
- **No sabés contar las parejas.** Volvé a la [lectura 3 de la clase 5](../../clases/05-que-evidencia-alcanza/lectura-3.md).
- **La hora de vuelta no te cierra.** Fijate qué pasos necesita retirar y cuáles no. Volvé a la [lectura 2 de la clase 6](../../clases/06-seguir-trabajando/lectura-2.md).
- **El plan te parece bien.** Recorrelo con la computadora rota. Volvé a la [lectura 3 de la clase 6](../../clases/06-seguir-trabajando/lectura-3.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, los datos y las consignas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
