Un pedido falso desvió un camión con 240 piezas de andamio. Había tres controles, y ninguno lo frenó. El informe culpa a dos personas y a un agente. Rediseñás el trámite, decidís quién responde y reescribís lo que pasó.

<!-- con-niveles
**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 3 usa la clase 13, y la 4 usa la 14. Son para profundizar: podés saltearlas. Hacé la 1 y la 2.
-->

- **Ayuda permitida: las lecturas de las clases 12 a 15.** El asistente entra recién cuando terminaste, si querés pistas.
- **Dónde se hace.** En papel, con calculadora, o en un archivo tuyo. **No le mandes a nadie un mensaje de prueba:** todo se resuelve con lo que está escrito acá. Si vas a usar un asistente, conviene un archivo, para poder pegarlo. Podés cortar al terminar cualquier parte.

## El caso

Caso ficticio, con datos inventados. Una empresa de Argentina alquila andamios a obras en construcción. Son doce personas. Hoy es miércoles 23 de junio de 2027. Esto es todo lo que se sabe:

1. Abril dirige: firma los contratos y decide permisos y gastos. Está en el depósito solo los lunes; los demás días recorre obras y atiende el teléfono. Lisandro, de Entregas, está de lunes a viernes, de 8 a 17. Noemí, del mostrador, de lunes a sábado, de 8 a 17. Fausto maneja el camión, de lunes a sábado.
2. El contrato de cada obra se firma en el mostrador, en papel. Ahí está el nombre y el teléfono de la **persona de contacto**, que es la que puede pedir cambios. El sistema tiene una copia de esos datos.
3. `repartos` es un **agente**: un programa que lee los correos, decide qué piden y lo hace. Trabaja todos los días, a toda hora. Su cuenta puede cambiar en el sistema las direcciones de entrega y los teléfonos de contacto, sin límite de cantidad.
4. Llegan unos 8 cambios de dirección por día, de lunes a sábado. Casi todos son verdaderos. Quien lo pide antes de las 16 espera que valga para el camión del día siguiente.
5. Una llamada para confirmar lleva 5 minutos. Tres de cada diez no las atiende nadie en el momento.
6. El sistema permite sacarle permisos al agente, dejar sus cambios como propuestas hasta que una persona los apruebe con su cuenta, y poner un tope de cambios por día.
7. El agente tiene un botón «pausar». Lo pueden usar Lisandro y Noemí. Nadie lo probó. El sistema guarda cada cambio durante 90 días, y nadie lo mira.
8. El contrato con la empresa que vende el agente dice: «El cliente decide qué permisos tiene el agente y los revisa». Contesta en dos días hábiles. No dice nada de daños.

**El trámite de hoy para cambiar la dirección de una entrega**

1. Llega un correo que pide el cambio.
2. El agente compara el número de pedido y el nombre de la obra con los del sistema.
3. El agente cambia la dirección.
4. El agente manda una confirmación a la misma casilla que escribió.
5. A las 16, Lisandro mira los cambios del día y llama al teléfono que figura en el correo.
6. A las 7:30 sale el camión. Fausto descarga en la dirección que dice la hoja, y firma quien esté.

**Lo que pasó**

- **Jueves 17, 15:10.** Llega un correo que dice ser de la persona de contacto de una obra. El número de pedido y el nombre están bien. Pide descargar en otra dirección, dice que es urgente y deja un teléfono.
- **15:12.** El agente cambia la dirección. Manda la confirmación, y desde esa casilla contestan que sí.
- **16:05.** Lisandro llama al teléfono del correo. Le confirman el cambio.
- **Viernes 18, 8:10.** Fausto descarga 240 piezas en un terreno vacío. Alguien firma. Fausto nota que ahí no hay ninguna obra.
- **Lunes 21, 9:40.** Fausto se lo cuenta a Abril en el depósito.
- **Lunes 21, 10:00.** Llama la obra: no recibió nada y nunca pidió un cambio. Las 240 piezas no aparecieron.

**Lo que se averiguó después**

- La regla de la empresa dice: «Cualquier problema se le cuenta a Abril en persona».
- En abril, Fausto contó un error propio. Abril le descontó el día delante de todos.
- Lisandro llamó a ese teléfono porque el trámite dice que se llama al que figura en el correo. Nadie le había dicho que eso fuera un problema.

**El informe de Abril**

> El agente se equivocó y Lisandro ni se fijó a quién llamaba. Por su descuido perdimos 240 piezas. Para colmo, Fausto vio algo raro y se lo calló tres días. Fue el agente: que pague la empresa que lo vende. Y a la obra se le cobra igual, porque el pedido figura entregado.

**Tres artículos del Código Civil y Comercial de Argentina,** sobre daños. No están enteros:

- **1753.** «El principal responde objetivamente por los daños que causen los que están bajo su dependencia, o las personas de las cuales se sirve para el cumplimiento de sus obligaciones, cuando el hecho dañoso acaece en ejercicio o con ocasión de las funciones encomendadas». *Principal* es quien encarga la tarea.
- **1757.** «Toda persona responde por el daño causado por el riesgo o vicio de las cosas, o de las actividades que sean riesgosas o peligrosas por su naturaleza, por los medios empleados o por las circunstancias de su realización».
- **1758.** «En caso de actividad riesgosa o peligrosa responde quien la realiza, se sirve u obtiene provecho de ella, por sí o por terceros, excepto lo dispuesto por la legislación especial».

**La tabla del curso.** Una asociación de empresas de alquiler ofrece un curso de dos horas contra engaños. Lo probó con 120 personas: por sorteo, 60 lo hicieron y 60 no. Todas pasaron por el mismo ejercicio, antes y después, los mismos días. Se contó quién aceptaba un cambio sin llamar al teléfono del contrato:

| | Antes | Después |
| --- | --- | --- |
| Con curso (60 personas) | 30 | 12 |
| Sin curso (60 personas) | 30 | 18 |

El folleto dice: «Con el curso, los errores bajaron un 60 %». La asociación aclara otra cosa: si las 30 personas que fallaron después se reparten al azar entre los dos grupos, una diferencia de 6 o más sale en 29 de cada 100 repartos.

**Nada de esto es asesoramiento legal.** Quién paga un daño lo decide la ley de cada lugar, con ayuda de una persona especialista.

## Qué hay que hacer

Si te apoyás en algo que el caso no dice, aclaralo: «lo supongo», «puede» o «no se sabe».

Antes de empezar, anotá quién o qué te parece que falló. Es para vos: comparalo después con la parte 4.

**1. Un trámite que aguante.** Suponé siempre lo peor: el pedido es perfecto y quien lo recibe lo cree.

1. ¿En qué paso el material queda en manos de quien no lo pidió? ¿En qué paso anterior alguien, solo, dejó el cambio hecho, y quién fue?
2. Los pasos 2, 4 y 5 parecen controles. Para cada uno decí qué dato mira y quién lo trajo.
3. Escribí el trámite nuevo, con la menor cantidad de barreras que alcance. De cada una decí: quién la hace y quién la hace si falta; cuánto demora; cuánto es lo peor; y qué pasa si no se puede. Sumá los minutos por día.
4. Pasá las cinco tarjetas por tu trámite. En las falsas, señalá el paso escrito que las frena. En las verdaderas, decí cuándo sale el camión.
   - **T1, falsa.** La del jueves 17.
   - **T2, verdadera.** Martes, 11:00. En el teléfono del contrato atienden enseguida.
   - **T3, verdadera.** Miércoles, 15:30. En el teléfono del contrato no atiende nadie hasta el jueves a las 10.
   - **T4, falsa, en dos partes.** El lunes, un correo pide cambiar el teléfono de contacto de una obra. El miércoles, otro pide cambiar la dirección.
   - **T5, falsa.** Una voz igual a la de Abril le pide a Lisandro que esta vez no llame, porque hay apuro.

**2. Quién responde por el agente.**

1. Escribí seis líneas de la ficha del agente: **responsable**, **permisos**, **tope**, **qué espera a una persona**, **registro** y **cómo se frena**. Que otra persona pueda comprobar cada una. Lo que decidís vos lleva la palabra «propuesta».
2. Probala con dos momentos: **sábado 26, 11:00**, el agente recibe 60 pedidos de cambio en una hora; y **domingo 27, 3:00**, pasa lo mismo. Para cada uno: quién frena o qué impide el daño, a quién se avisa y quién repara.
3. Clasificá estas frases: **lo dice** un texto del caso, es una **interpretación** o es una **pregunta** para una persona especialista. Decí por qué.
   - **f1.** «El contrato dice que el cliente decide qué permisos tiene el agente».
   - **f2.** «Por el artículo 1753, la empresa de andamios responde por el agente igual que por una persona empleada».
   - **f3.** «El artículo 1758 dice que en una actividad riesgosa responde quien se sirve de ella».
   - **f4.** «¿Puede la empresa de andamios cobrarle a la obra unas piezas que nunca recibió?».
4. Contestale a Abril, que dice «fue el agente»: quién se ocupa ahora, con nombre, y qué se hace esta semana por la obra, sin esperar a que se resuelva quién paga.

**3. El curso y el ensayo.**

1. ¿Cuánto bajó cada grupo? ¿Qué parte de la baja del grupo con curso se ve también sin curso? Decí la baja del grupo con curso de dos maneras: en puntos porcentuales y en porcentaje.
2. ¿Alcanza la tabla para decir que el curso sirve? ¿Y para decir que no sirve? Escribí la frase que los datos sostienen y dos cosas que la tabla no muestra.
3. Diseñá un ensayo de no más de diez minutos para practicar tu trámite: resultado, trámite, situación, qué hay a mano, qué se ve al final, reloj y qué se hace si no sale. Sin engañar a nadie.

**4. El informe y las personas.**

1. Reescribí el informe de Abril. Quedan todos los hechos, también los incómodos; salen los juicios; y entran por lo menos dos condiciones que se puedan cambiar.
2. ¿Cuánto tardó Fausto en avisar? Decí desde cuándo contás y por qué.
3. Para Lisandro y para Fausto, contestá las cuatro preguntas en orden y quedate con el primer «sí»: **daño a propósito**, **atajo**, **descuido repetido**; si las tres dan «no», **error**. Decí el hecho que lo decide y qué respuesta le toca.
4. Escribí dos acciones con qué cambia, quién lo hace, para qué fecha y cómo se ve que quedó hecho. Una tiene que ser una manera de avisar de un solo paso, que ande todos los días. Agregá qué escucha en el momento quien avisa.

## Qué entregás

Un solo texto con las cuatro partes numeradas.<!-- con-niveles  En la versión esencial, la 1 y la 2.-->

## Comprobá tu trabajo

Usá «Compará tu solución», más abajo en esta página. Alcanza sola: trae los resultados, una respuesta completa, otras que también sirven y qué hace falta para que cada objetivo quede en «logrado».

1. **Abrila con tu trabajo terminado:** contiene la solución. Si querés que un asistente lo revise, hacelo antes.
2. **Seguí objetivo por objetivo.** Compará tu trabajo con lo que pide cada uno, no con las palabras del ejemplo.
3. **Buscá en tu texto** la frase o la cuenta que muestra cada cosa.
4. **Si uno queda en «todavía no»,** corregí y volvé a comparar. No se promedia.

Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y tenés, para cada uno, la frase o la cuenta tuya que lo muestra.<!-- con-niveles  En la versión esencial cuentan solo los objetivos 1 y 2.--> Lo decidís vos.

**Para comprobar un dato:**

- **Un control:** preguntate quién escribió el dato que mira. Si vino en el pedido, no frena nada.
- **Una tarjeta:** seguí tu trámite al pie de la letra. «Se daría cuenta» no es un paso.
- **Una persona que frena:** mirá en la línea 1 si está ese día y a esa hora.
- **Una frase sobre la ley:** buscá las palabras en el artículo. Si no están, no «lo dice».

### Si querés una revisión de tu asistente

Es optativa. Te da pistas, y no decide si lo lograste ni aprueba el tramo. El texto para copiar está en «Pedile una revisión a tu asistente». Usalo antes de abrir la solución. Sirve uno gratuito.

<!-- con-niveles
- **Completá la línea «Versión que hice»,** cerca del comienzo del texto, con «esencial» o «completa».
-->
- **Cuando te pida el trabajo,** pegá tus cuatro partes en un solo mensaje.<!-- con-niveles  En la esencial, solo la 1 y la 2.-->
- **Por cada objetivo contesta** «logrado» o «todavía no»<!-- con-niveles  (o «no corresponde», si hiciste la esencial)-->, con la frase o la cuenta tuya que lo muestra. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.
- **No decide por vos.** Si un «todavía no» discute tu decisión y no nombra algo que falta, no cuenta. Las sugerencias las tomás o no.

**Puede equivocarse**, también cuando suena seguro. No le creas sin mirar:

- **Buscá cada cita en tu texto.** Si la frase no está, o no dice eso, pedile que revise. Hacelo también cuando diga «logrado».
- **Si dice que un hecho no sale del caso,** buscá la línea vos.
- **Si dice que una tarjeta pasa o no pasa,** pedile el paso exacto de tu trámite.
- **Si te asegura quién tiene que pagar,** no lo tomes: es una pregunta para una persona especialista.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise. Que cambie de opinión solo porque insististe no prueba nada.
- Si inventa reglas, te escribe la respuesta o sigue confundido, empezá un chat nuevo o seguí sin él.

## Si te trabás

- **Tu barrera llama al teléfono del correo.** Buscá un dato que ya estaba antes del pedido. Volvé a la [lectura 2 de la clase 12](../../clases/12-que-un-engano-no-alcance/lectura-2.md).
- **La T3 no termina nunca, o termina sin confirmar.** Falta un tercer camino. Volvé a la [lectura 3 de la clase 12](../../clases/12-que-un-engano-no-alcance/lectura-3.md).
- **Tu ficha dice «lo frena la empresa».** Buscá a alguien que esté, que pueda y que lo haya probado. Volvé a la [lectura 1 de la clase 15](../../clases/15-poner-un-agente-a-trabajar/lectura-1.md).
- **No sabés si algo lo dice la ley.** Volvé a la [lectura 3 de la clase 15](../../clases/15-poner-un-agente-a-trabajar/lectura-3.md).
- **La tabla te convence.** Mirá cuánto bajó el grupo sin curso. Volvé a la [lectura 1](../../clases/13-medir-algo-mas-que-clics/lectura-1.md) y la [lectura 2 de la clase 13](../../clases/13-medir-algo-mas-que-clics/lectura-2.md).
- **Tu informe sigue culpando.** Separá hechos, juicios y condiciones. Volvé a la [lectura 2 de la clase 14](../../clases/14-reportar-sin-miedo/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí «Compará tu solución» y leé solo la parte en la que te trabaste.

> **Fuentes:** Congreso de la Nación Argentina, [Código Civil y Comercial, texto actualizado](https://www.argentina.gob.ar/normativa/nacional/ley-26994-235975/actualizacion), artículos 1753, 1757 y 1758, Argentina.gob.ar, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es): frases citadas sin cambios. Consulta del 27 de diciembre de 2026. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés. El caso, los números y las consignas son propios.
