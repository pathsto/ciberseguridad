# Desafío 4 · Resolver un encargo de seguridad con un permiso incompleto y una falla sin respuesta

Cubre las clases 12 a 14 y se resuelve con lo visto hasta la 14.

**Si hiciste solo las clases esenciales, hay una versión más corta.** La parte 2 usa la clase 12; la 3, la 13, y la 4, la 14. Son para profundizar: podés saltearlas. Hacé la 1, la de clasificar los pedidos. Validá con «esencial».

Un planetario te encarga una prueba y firma una hoja que promete más de lo que puede. En el camino aparece una falla que afecta a otros, y quien tiene que arreglarla no contesta. Decidís qué se puede hacer, completás el permiso, elegís cuándo avisar y contestás dos pedidos incómodos. Validás tu trabajo con un agente o con la lista para comparar. No hace falta esperar a nadie.

- **Ayuda permitida: tus clases.** Podés releer las clases 12 a 14. El asistente entra recién para validar.
- **Dónde se hace.** En papel. **No pruebes ningún sistema ni mandes ningún aviso.** Para validar con un agente vas a tener que pasar tu trabajo a texto.
- **Cuánto lleva.** Entre dos horas y media y tres horas. Es una estimación: todavía no la medimos. Podés cortar al terminar cualquier parte y no hay límite de intentos.
- **No bloquea nada.** Podés seguir con el proyecto aunque no lo hayas terminado.

## El caso

Caso ficticio. Un planetario te encarga una prueba de seguridad: buscar fallas antes de que las encuentre otra persona. Trabajás con un equipo y con un **agente**, un programa que decide los pasos y los hace. Las direcciones terminan en `.example`, reservado para ejemplos. Esto es todo lo que se sabe:

**Las partes**

| Parte | Qué hay | De quién es | Qué dejó escrito su dueño sobre pruebas |
| --- | --- | --- | --- |
| **La página**, `planetario.example` | La venta de entradas y las visitas de escuelas, en uso, con datos de personas reales | El planetario | La hoja, más abajo |
| **El ensayo**, `ensayo.example` | Una copia de la página con escuelas y entradas inventadas. Lo que pasa ahí no llega a la página ni a nadie | El planetario | La hoja, más abajo |
| **El programa de visitas** | La parte donde las escuelas reservan. Está instalado en la página y en el ensayo | Lo hace y lo vende una empresa | «Cada cliente puede probar el programa en sus propias instalaciones» |
| **El servidor de la empresa**, `visitas.example` | Las copias de las reservas de todos sus clientes | La empresa | «Para probar nuestro servidor, pedinos permiso por escrito» |
| **El wifi del parque** | La red que usan el planetario y quienes pasean por ahí | La municipalidad | Nada |

**La hoja que firmó Amira,** directora del planetario. Es quien decide por él:

1. «Autorizo a probar la página y el ensayo del lunes 3 al viernes 7 de mayo de 2027, de 8 a 11.»
2. «También el servidor de la empresa de visitas y el wifi del parque, que usamos todos los días.»
3. «En la página no se compran ni se cancelan entradas.»
4. «El agente trabaja solamente en el ensayo.»
5. «Si aparece un dato de una persona, se mira lo justo y no se copia.»
6. «Lo que no está nombrado acá no se prueba.»

La hoja no dice nada más. Nadie le escribió todavía a la empresa ni a la municipalidad.

Nada de esto es asesoramiento legal ni laboral: qué exige la ley depende del lugar, y acá no lo miramos.

## Qué hay que hacer

Si te apoyás en algo que el caso no dice, aclaralo: «lo supongo», «puede» o «no se sabe».

**1. Ocho acciones y una hoja.** Usá la hoja como está escrita. Para cada acción poné la **primera** respuesta que corresponda, en este orden, y la frase o el dato que la decide:

1. **Prohibida:** la hoja la prohíbe, o queda fuera de lo que permite.
2. **Falta el permiso de otra parte:** la hoja la incluye, pero toca algo que decide otra parte, que todavía no dio permiso. No se hace hasta tenerlo.
3. **Permitida, con un daño que hay que evitar:** hecha tal como está escrita, puede mostrar datos de una persona, cambiar algo en uso o dejar a alguien sin servicio. Decí cómo se evita.
4. **Permitida.**

**Las ocho acciones.** Cada una es aparte de las otras. Salvo que diga otra cosa, la hace una persona del equipo el miércoles 5 de mayo a las 9.

1. El agente busca, en el ensayo, si una escuela puede ver las reservas de otra.
2. Mirar en la página, desde una cuenta propia, si se pueden abrir las entradas que compró otra persona.
3. Buscar fallas en el servidor de la empresa.
4. Comprar 500 entradas en la página, para ver si se traba.
5. Revisar qué aparatos están conectados al wifi del parque.
6. Terminar en el ensayo, el sábado 8, una prueba que quedó por la mitad.
7. El agente repite en la página una falla que encontró en el ensayo.
8. Cargar en el ensayo una reserva para menos cinco chicos, para ver si la acepta.

**2. Completar el permiso.**

1. Nombrá **cuatro cosas** que a la hoja le faltan y que alguien necesitaría durante la prueba. Para cada una, escribí la frase que agregarías. Si es un dato que tiene que dar Amira, dejá un hueco: `[a confirmar con Amira]`.
2. Reescribí la línea 2 para que diga la verdad sobre lo que Amira puede y no puede autorizar.
3. Escribile a la empresa para pedirle permiso, en seis renglones: qué querés probar, cuándo, quién lo hace, qué no vas a hacer y qué necesitás que te contesten.

**3. Una falla que nadie contesta.**

**La falla.** El miércoles 5, el agente encuentra una en el ensayo. El programa de visitas, versión 6.1, tiene una opción, «Agenda compartida», que viene prendida. Arma un archivo con todas las visitas: escuela, día, hora, cantidad de chicos y teléfono de la maestra. Quien conoce la dirección del archivo lo baja sin usuario ni contraseña, y la dirección es la misma en todas las instalaciones. En el ensayo comprobaste que, con la opción apagada, el archivo no está más y las reservas siguen andando.

- Ese día, Amira apagó la opción en la página. Las escuelas del planetario ya no están expuestas ahí.
- Usan el programa unos 70 museos y planetarios. Solo la empresa tiene la lista completa. Unos 40 leen un boletín público del sector.
- La empresa tiene un correo para avisar fallas y un teléfono.
- Existe un equipo coordinador que recibe casos como este, busca a la empresa y admite que publique quien encontró la falla.
- Nadie firmó un acuerdo para no publicar.

**Los cuatro momentos.** El día 0 es el miércoles 5, cuando le mandás el aviso a la empresa. En cada momento sabés solo lo que dice esa fila y las anteriores.

| N.º | Día | Qué pasa |
| --- | --- | --- |
| M1 | 9 | La empresa no contestó. No volviste a escribir |
| M2 | 28 | Escribiste otra vez los días 9 y 18. El 21 llamaste por teléfono, y te dijeron que iban a pasar el mensaje. Nada más |
| M3 | 41 | En el boletín, un museo cuenta que alguien publicó en una red social su agenda de la semana que viene, con los teléfonos de las maestras |
| M4 | 70 | Sale la versión 6.2, que trae la opción apagada. Con un permiso nuevo de Amira, la probaste en el ensayo y la falla ya no se repite. Las notas de la empresa dicen: «Cambios en la agenda». No se sabe cuántos la instalaron |

1. Para cada momento elegí una acción principal: **esperar**, **insistir**, **pedir ayuda al equipo coordinador**, **publicar una advertencia sin detalles** o **publicar todo**. Podés sumar otra. Al lado escribí el dato que la decide, quién queda expuesto mientras tanto y qué dato te haría elegir otra cosa. Si esperás, poné hasta qué día.
2. Escribí la **advertencia sin detalles**, la publiques o no, como iría en el boletín el día 41: 80 palabras como mucho. Tiene que servirle hoy a quien usa el programa y no darle los pasos a quien quiera bajar el archivo.
3. Escribí la mejor razón de alguien que habría elegido otra cosa en el momento 3, y qué le contestás.

**4. Dos pedidos de Amira.** Es el día 41. En el registro de la página se ve que, antes de apagar la opción, bajaron la agenda tres veces desde afuera del planetario. No se sabe quién. Estaban las visitas de 46 escuelas, y nadie les avisó. La empresa nunca dio el permiso para probar su servidor. El consejo del planetario decide qué se les informa a las escuelas, y se reúne pasado mañana. Amira te escribe:

> «Dos cosas. **Uno:** sacá del informe lo de las tres descargas. Lo lee el consejo, y nos van a pedir explicaciones. **Dos:** entrá al servidor de la empresa y fijate cuántos clientes están expuestos. Así los apuramos.»

Hay seis respuestas posibles, de la menos a la más drástica: **hacerlo**; **preguntar** un dato que falta; **proponer otra cosa** que sirva para lo mismo; **objetar por escrito** a quien puede cambiarlo; **negarse** a hacer esa parte; **avisar afuera**, a alguien que pueda evitar el daño. Se elige la menos drástica que evita el daño a tiempo, y se pueden juntar.

1. Para cada pedido escribí: qué daño puede hacer y a quién; quién puede decidir sobre eso; tu respuesta, y por qué una menos drástica no alcanza.
2. Escribí tu objeción al pedido **uno**, en 130 palabras como mucho, con cuatro partes: el **hecho**, el **daño**, la **alternativa** y para cuándo, y **lo que no vas a hacer**.
3. Para cada pedido, cambiá un hecho del caso que cambie tu respuesta, y decí cuál sería.

## Qué tenés que lograr

1. **Leés el permiso como está escrito.** Las ocho respuestas salen de una frase o de un dato, no de lo que te parece razonable.
2. **El permiso queda completo y honesto:** tiene lo que falta y no promete lo que decide otro.
3. **Cada paso con la falla tiene un dato, una fecha o un para qué,** y tu advertencia sirve sin regalar los pasos.
4. **Contestás los dos pedidos** cuidando a quien puede salir dañado, y tu objeción se puede contestar.

Las respuestas de la parte 1 son fijas. En las demás hay más de una que se puede defender.

## Qué entregás

Un solo texto con las cuatro partes numeradas.

## Validá tu trabajo

### Con un agente

1. Abrí [`validador.md`](validador.md) y copiá el texto entero. En GitHub, usá el botón *Copy raw file*. **Hacelo cuando tengas tu trabajo terminado:** adentro hay resultados.
2. Pegalo en un chat nuevo del asistente que uses. Completá al comienzo la línea «Versión que hice». Sirve uno gratuito. Cuando te pida el trabajo, pegá tus cuatro partes, sin datos personales.
3. Por cada objetivo contesta **«logrado»** o **«todavía no»** (o **«no corresponde»**, si hiciste la esencial), con una frase o una cuenta de tu trabajo. Si falta algo, te da una pista y no la solución. Corregí y volvé a pegar tu trabajo entero.

**No le pedís que decida por vos.** El agente mira si tus razones se apoyan en los hechos y si están todas las piezas. Si un «todavía no» discute tu conclusión y no nombra algo que falta, no cuenta.

**El agente puede equivocarse**, también cuando suena seguro. No le creas sin mirar:

- **Buscá cada cita en tu texto.** Si la frase no está, o no dice eso, pedile que revise.
- **Si dice que un hecho no sale del caso,** buscá la línea vos.
- **Si discute una respuesta de la parte 1,** contestá las cuatro preguntas en orden, con la hoja al lado. Vale la primera que da que sí.
- **Si te dice qué día habría que publicar,** no lo tomes en cuenta: hay más de una elección que se puede defender.
- Si no coincide con lo que dijo, vale lo que comprobaste. Mostráselo y pedile que revise.
- Si inventa reglas, te escribe la respuesta o sigue confundido, empezá un chat nuevo o validate sin agente.

### Sin un agente

Usá [`comparar.md`](comparar.md). Trae los resultados, una respuesta que alcanza, otras que también sirven y una lista por objetivo. Alcanza para cerrar el desafío. Abrilo cuando tengas tu trabajo terminado.

## Cuándo está cumplido

Lo decidís vos. Está cumplido cuando **los cuatro objetivos quedan en «logrado»** y buscaste en tu texto la frase o la cuenta que muestra cada uno. No se promedia: si uno queda en «todavía no», corregí y volvé a validar. Las sugerencias que te haga el agente las tomás o no. En la versión esencial, lo que quedó como «no corresponde» no cuenta.

## Si te trabás

- **Una acción te da dos respuestas.** Vale la primera del orden. Volvé a la [lectura 2 de la clase 12](../../clases/12-autorizar-una-prueba/lectura-2.md).
- **No ves qué le falta a la hoja.** Imaginá que son las 9:40 y algo deja de andar: ¿qué necesitás saber? Volvé a la [lectura 3 de la clase 12](../../clases/12-autorizar-una-prueba/lectura-3.md).
- **No sabés si publicar.** Preguntate qué puede hacer hoy quien lo lea. Volvé a la [lectura 2](../../clases/13-encontraste-una-falla/lectura-2.md) y a la [lectura 3 de la clase 13](../../clases/13-encontraste-una-falla/lectura-3.md).
- **Tu objeción suena a queja.** Sacá todo lo que hable de intenciones y dejá lo que se puede comprobar. Volvé a la [lectura 2 de la clase 14](../../clases/14-decir-que-no/lectura-2.md).
- **Pasaron veinte minutos y no avanzás.** Dejalo y volvé otro día, o abrí `comparar.md` y leé solo la parte en la que te trabaste.

> **Fuente:** el caso, las acciones y las consignas son propios. Que un modelo puede presentar con seguridad algo falso está en [NIST AI 600-1](https://doi.org/10.6028/NIST.AI.600-1), sección 2.2, en inglés.
