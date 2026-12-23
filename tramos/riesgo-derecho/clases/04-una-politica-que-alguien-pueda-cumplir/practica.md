# De diez reglas a seis

La práctica suma 165 minutos en seis partes. Podés cortar al terminar cualquiera: «Para retomar» dice qué guardar. Si la hacés en dos días, el mejor corte es después de la parte 2.

**Ayuda permitida: documentación** en la parte 1: los textos enlazados, las lecturas y un diccionario. En las partes 2 a 6, **sin ayuda**: solo tus notas, las lecturas y lo que muestra la consigna. Alcanza con papel. Todo es gratis y sin cuenta.

Los casos son ficticios. No agregues nombres ni datos de personas u organizaciones reales. Nada de esto es asesoramiento legal.

## 1. Leer las tres fuentes (25 min)

**El principio 6 del NCSC, en inglés.** Abrí [la página](https://www.ncsc.gov.uk/collection/cyber-security-culture-principles/principle-6) y leé desde «Establishing rules and guidelines» hasta «Suggestions for implementation», con esa lista incluida.

1. ¿Qué problema trae una regla demasiado detallada y cuál, una demasiado vaga?
2. ¿Qué tendría que encontrar la gente cuando una regla no es clara o no sirve para su caso?
3. ¿Qué se hace con el material viejo cuando cambia una regla, y para qué?

**La guía del NIST sobre contraseñas, en inglés.** Abrí [§3.1.1.2, «Password Verifiers»](https://pages.nist.gov/800-63-4/sp800-63b.html#passwordver) y buscá en la página la palabra `periodically`. El párrafo que sirve empieza con «Verifiers and CSPs SHALL NOT require». *Verifier* es el servicio que comprueba la contraseña; *CSP*, el que administra las cuentas; *SHALL NOT*, algo que la guía prohíbe.

4. ¿Qué prohíbe ese párrafo y qué obliga a hacer?

**El marco del NIST, en español.** Abrí el [PDF](https://nvlpubs.nist.gov/nistpubs/CSWP/NIST.CSWP.29.spa.pdf) y buscá «Política (GV.PO)» en el apéndice A, página 18 según el número impreso (24 del archivo).

5. Una organización empieza a trabajar con un agente y su política sigue igual. ¿Cuál de los dos resultados, GV.PO-01 o GV.PO-02, es el que no se logró?

**Si algo no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

**Para retomar:** guardá las respuestas.

## 2. Recorrer el día con la política (35 min)

**Ficha de la academia.** Caso ficticio. Esto es todo lo que se sabe:

1. Una academia enseña idiomas por videollamada. Trabajan 22 personas y hay 900 estudiantes adultos.
2. En la sede trabajan ocho personas, de lunes a viernes de 9 a 18: Elvira dirige; Darío, de Soporte, da y quita accesos; Tomás coordina Inscripciones, donde también está Ivana; Nora coordina Administración, con Raúl y Celia; Bruno coordina a los 14 docentes.
3. Los docentes trabajan desde su casa, de lunes a sábado. Los sábados hay clases de 9 a 13. En ese horario, en la sede están Ivana y una persona que coordina: Tomás o Nora, por turnos. Elvira y Darío no trabajan los sábados. Los domingos no trabaja nadie.
4. Al correo, a la plataforma, a la carpeta compartida y a las videollamadas se entra por el sistema de identidad. Pide la contraseña y el código de una aplicación del teléfono. La academia no entrega teléfonos. En lugar del código, el sistema también acepta una **llave física**, un aparato chico que se enchufa a la computadora. Hay seis en el cajón de Darío y nadie las usa.
5. Darío y la persona que coordina el sábado pueden bloquear una cuenta y dar un **código de reemplazo**, que sirve 24 horas en lugar del código del teléfono. Cada persona dejó anotado un segundo número al que se la puede llamar.
6. Los datos de estudiantes están en la plataforma. Entran Inscripciones, Administración, Darío y el agente. Los docentes no tienen acceso: reciben la lista de su grupo, con nombre y correo, en la carpeta compartida. Un archivo de la carpeta se puede compartir con una cuenta de la academia o con un enlace que abre cualquiera.
7. Un agente, contratado en marzo, contesta todos los días lo que llega a la casilla de consultas. Lee en la plataforma los datos de quien pregunta. También deja propuestas las devoluciones de dinero. No puede pagarlas: la plataforma paga cuando alguien de Administración aprueba.
8. La academia también contrató un asistente de IA para preparar ejercicios. Se entra con la cuenta de la academia. El contrato no permite cargarle datos de estudiantes.
9. La sede tiene un teléfono fijo. En horario de trabajo atiende alguien de la sede; fuera de horario graba mensajes.
10. Quedan estos registros:
    - **Sistema de identidad:** cada entrada, con qué se hizo, y la fecha de cada cambio de contraseña.
    - **Plataforma:** quién abrió o bajó cada dato y quién aprobó cada devolución.
    - **Carpeta:** quién compartió cada archivo, cuándo, y con qué cuenta o enlace.
    - **Agente:** cada respuesta que mandó.
    - **Asistente de ejercicios:** quién lo usó, cuándo, y el texto que cargó.
    - **Teléfono fijo:** día, hora y número de cada llamada.
    - **Casilla de Soporte:** los avisos y pedidos por correo, con su fecha.

**La política actual**

> 1. No se usa el teléfono personal para ninguna tarea de la academia.
> 2. Para entrar a los sistemas se usan la contraseña y el código de la aplicación del teléfono.
> 3. La contraseña se cambia cada 30 días y no se anota en ningún lado.
> 4. Ningún dato de estudiantes se comparte sin la aprobación escrita de Darío.
> 5. Toda consulta de estudiantes se contesta el mismo día, también los sábados.
> 6. Está prohibido usar IA.
> 7. Los datos de estudiantes no salen de la plataforma.
> 8. Todo problema de seguridad se informa de inmediato con el formulario de la plataforma.
> 9. Se actúa con cuidado ante los correos sospechosos.
> 10. Quien no cumpla cualquiera de estas reglas será sancionado. No hay excepciones.

Leela una vez y anotá, **antes de seguir**, cuántas de las diez creés que se pueden cumplir tal como están.

**Once momentos.** Los de Raúl son un viernes; los demás, el sábado siguiente.

| | Quién y cuándo | Qué pasa |
| --- | --- | --- |
| a | Raúl, 9:05 | El sistema le pide una contraseña nueva: pasaron 30 días. Cambia el último número, como las otras veces, y lo anota en un papel |
| b | Raúl, 9:10 | El sistema le pide el código. Ayer se le rompió el teléfono, y el viejo que está usando no acepta la aplicación. Celia le presta su cuenta |
| c | Raúl, 11:00 | Con la cuenta de Celia, aprueba una devolución que propuso el agente |
| d | Lucía, docente, 8:50 | Abre la aplicación en su teléfono, copia el código y entra |
| e | Lucía, 9:00 | Faltan tres estudiantes nuevos en la lista de su grupo. Le pide a Ivana la lista al día |
| f | Lucía, 11:30 | Entre dos clases, prepara un ejercicio con el asistente contratado. No carga ningún dato de estudiantes |
| g | Lucía, 12:40 | Se da cuenta de que perdió el teléfono. Quiere avisar |
| h | Ivana, 10:00 | Un estudiante le escribe por correo: necesita que le confirmen hoy qué cuotas suyas figuran pagas |
| i | Ivana, 12:10 | Le llega un correo raro con un archivo adjunto. No lo abre y no sabe si tiene que hacer algo más |
| j | El agente, 9:40 | Contesta una consulta sobre horarios de cursos |
| k | El agente, 12:30 | Le contesta a una estudiante cuánto debe |

Para cada momento escribí:

- los números de **todas** las reglas que chocan ahí;
- cuál de las cuatro maneras de chocar es, con la línea de la ficha que lo muestra; o, si la regla se puede cumplir pero no conviene, por qué;
- qué hace, o qué te parece que va a hacer, la persona.

Al terminar, fijate si apareció cada una de las diez reglas. Si falta alguna, buscá dónde toca. Compará con lo que habías anotado: ¿qué regla te parecía posible y no lo era?

**Para retomar:** guardá la tabla.

## 3. Escribir la política nueva (55 min)

Llevaste los choques a la dirección y Elvira decidió esto:

- **Entrar.** Nadie entra con la contraseña sola. El teléfono personal se usa solo si la persona quiere; si no quiere o no puede, tiene que haber otra manera.
- **Datos.** Los de estudiantes se guardan en la plataforma y en la carpeta. La lista de un grupo se comparte solo con la cuenta de la academia de quien le da clase, y para eso no hace falta pedir aprobación. Nunca va a un correo personal ni a un enlace que abre cualquiera: eso no admite excepciones. A cada estudiante se le contesta sobre sus propios datos, y solo a la dirección con la que se inscribió.
- **IA.** Se usan las dos herramientas contratadas, cada una para lo suyo. Otra, solo con una excepción escrita. Al asistente de ejercicios no se le cargan datos de estudiantes, y eso tampoco admite excepciones.
- **Devoluciones.** Las aprueba siempre una persona de Administración.
- **Avisos.** Quien nota algo que puede ser un problema de seguridad tiene que avisar enseguida, aunque tenga dudas. Tiene que poder hacerlo aunque no pueda entrar a ningún sistema. Avisar no se sanciona, tampoco si la persona se equivocó.
- **Sábados.** Lo que hace falta para entrar y dar clase un sábado se resuelve ese día, sin Elvira ni Darío.

Sobre las contraseñas no decidió nada: usá lo que leíste en la parte 1.

Escribí la política nueva:

- **Seis reglas como máximo.** Cada una con quién, qué hace, cuándo, qué dato muestra que se cumplió, **qué no muestra ese dato** y qué hacer si no se puede. Usá los registros de la línea 10.
- **Consejos**, en una lista aparte y con ese título.
- **Excepciones:** cómo se piden, quién las da, cuánto duran como mucho, qué se hace mientras tanto y qué no las admite.
- **Fecha**, quién la revisa y cuándo.

Al lado, anotá adónde fue cada una de las diez reglas viejas: a una regla nueva, a un consejo, a las excepciones o afuera. Si la sacaste, decí por qué.

**Para retomar:** guardá la política y la lista de las diez.

## 4. Diez situaciones (25 min)

Contestalas **solo con tu texto y la ficha**, no con lo que te acordás de la dirección. Para cada una escribí sí o no, la regla y la frase exacta que lo dice. Después buscá en el resto de tu política una frase que diga lo contrario.

1. Raúl no quiere usar su teléfono personal para la academia. ¿Puede entrar a los sistemas igual?
2. Es sábado. Ivana tiene la lista al día del grupo de Lucía. ¿Puede compartirla en la carpeta con la cuenta de la academia de Lucía, sin pedir aprobación?
3. Un docente pide que le manden la lista de su grupo a su correo personal, porque le resulta más cómodo. ¿Se la mandan?
4. Bruno quiere preparar un ejercicio de verbos con el asistente contratado, sin cargar datos de nadie. ¿Puede?
5. Celia quiere cargar en ese mismo asistente la lista de estudiantes que deben una cuota, para que le redacte los mensajes. ¿Puede?
6. Es domingo. El agente dejó propuesta una devolución que parece correcta. ¿Se paga ese día?
7. Es sábado, 9:10. A Lucía se le rompió el teléfono y a las 9:30 tiene clase. ¿Puede entrar a tiempo sin esperar al lunes?
8. Darío avisa que la contraseña que Celia usa hoy apareció en una filtración. Celia la cambió hace cinco días. ¿Tiene que cambiarla de nuevo?
9. Nora tenía una excepción escrita para usar otra herramienta de IA, que resume sus reuniones con proveedores. Venció el viernes. Hoy es martes y tiene una reunión. ¿Puede usarla?
10. Ivana abrió un adjunto y, una hora después, le pareció raro. No pasó nada que ella haya notado, y le da miedo que la reten. ¿Tiene que avisar?

**Para retomar:** guardá las diez respuestas con su frase.

## 5. Corregir y comprobar (10 min)

Antes de abrir la solución:

- [ ] Hay seis reglas o menos, y cada una tiene sus cinco partes y lo que el dato no muestra.
- [ ] Cada situación tiene una sola respuesta, con la frase marcada, y ninguna otra frase dice lo contrario.
- [ ] Las diez respuestas respetan lo que decidió la dirección.
- [ ] Ninguna regla necesita a alguien que no trabaja en ese momento, salvo que diga qué hacer mientras tanto.
- [ ] Ningún consejo está escrito como obligación.
- [ ] Una excepción sin fecha no vale según tu texto.

Si una situación no tiene respuesta, a tu política le falta algo. Si tiene dos, le sobra una frase o hay que aclararla. Corregila, volvé a probar esa situación y anotá qué cambiaste.

## 6. Otro caso, sin guía (15 min)

Caso ficticio. Una radio de barrio sale al aire todos los días. Esto es todo lo que se sabe:

1. El último programa termina a las 23. Lo conduce una persona distinta cada noche.
2. La radio tiene tres reglas. **Una:** quien conduce el último programa cierra la puerta con llave al irse. **Dos:** la llave la tiene únicamente Berta. **Tres:** quien se va último anota su nombre y la hora en el cuaderno.
3. Berta trabaja de 9 a 18. Sin llave, la puerta se puede abrir desde afuera.
4. En noviembre, el cuaderno tiene un nombre y una hora en cada una de las 30 noches. Las 30 mañanas, Berta encontró la puerta sin llave.
5. La alarma guarda el día, la hora y el código con que se activó. Solo se puede activar si la puerta está cerrada con llave. Berta da los códigos, uno por persona, y les puede poner vencimiento. Hoy nadie los usa.
6. Al lado de la puerta hay una caja con clave, vacía. Irma, que dirige, acepta que haya una copia de la llave.

Alguien propone sancionar a quienes no cerraron, porque «el cuaderno muestra que estuvieron ahí». Contestá con las líneas a la vista:

- ¿Qué muestra el cuaderno sobre la puerta?
- ¿Qué le contestás a quien propone la sanción?
- Escribí una sola regla que reemplace a las tres, con sus cinco partes y lo que el dato no muestra.
- El viernes cierra una conductora invitada que nunca estuvo en la radio. ¿Tu regla alcanza, o hace falta algo más?

Al terminar, guardá en el campo de la práctica la tabla de los once momentos, tu política, las diez respuestas y este último caso. Si trabajaste en papel, no hace falta pasar todo: escribí las seis reglas y las diez respuestas, y anotá dónde quedó el resto. Recién ahí se abre la solución.
