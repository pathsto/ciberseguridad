# Seis avisos y una reunión

La práctica completa de esta clase tiene cuatro pasos: medir (50 min), reescribir (60 min), diseñar (50 min) y un caso nuevo (20 min). Podés cortar entre un paso y otro: cada uno trae lo que necesita. Este tiene dos partes.

**Ayuda permitida: documentación** en la parte 1: los textos enlazados, las lecturas y un diccionario o traductor. En la parte 2, **sin ayuda**: solo tus notas, las lecturas y una calculadora. Alcanza con papel. Todo es gratis y sin cuenta.

Los casos son ficticios. No agregues nombres ni datos de personas u organizaciones reales. Nada de esto es asesoramiento legal.

## 1. Leer las dos fuentes (25 min)

Las dos están en inglés.

**El principio 2 del NCSC.** Abrí [la página](https://www.ncsc.gov.uk/collection/cyber-security-culture-principles/principle-2) y leela completa: es corta.

1. ¿Qué tres conductas «para protegerse» aparecen cuando la gente no se siente segura?
2. ¿Qué pide hacer con los caminos para avisar, además de tenerlos?
3. ¿Qué dos cosas sugiere hacer con quien avisó?

**El capítulo 15 de *Site Reliability Engineering*.** Abrí [el capítulo](https://sre.google/sre-book/postmortem-culture/) y leé desde «Google’s Postmortem Philosophy» hasta el recuadro «Avoid Blame and Keep It Constructive», incluido. *Outage* es una caída del servicio; *on-call*, estar de guardia; *root cause*, causa de fondo.

4. ¿Por qué conviene decidir **antes** de un incidente cuándo se escribe un informe?
5. Compará los dos ejemplos, «Pointing fingers» y «Blameless». Los dos piden lo mismo. ¿Qué cambia?
6. ¿Qué supone ese texto sobre las intenciones de la gente?

**Si una página no abre**, seguí con la parte 2: las lecturas alcanzan. Anotá qué preguntas quedaron sin contestar.

## 2. ¿Se avisa más tarde que antes? (25 min)

**Ficha de la academia.** Caso ficticio. Esto es todo lo que se sabe:

1. Una academia enseña idiomas por videollamada. Trabajan 22 personas y hay 900 estudiantes adultos.
2. En la sede trabajan ocho personas, de lunes a viernes de 9 a 18: Elvira dirige; Darío es Soporte; Tomás coordina Inscripciones; Nora coordina Administración; Bruno coordina a los 14 docentes, que trabajan desde su casa.
3. Los sábados hay clases de 9 a 13. En la sede hay entonces dos personas, y una es Tomás o Nora. Elvira y Darío no trabajan los sábados. Los domingos no trabaja nadie.
4. Los docentes no tienen acceso a la plataforma. El resto, sí.
5. Hasta el domingo 8 de noviembre, quien tenía un problema le hablaba o le escribía a Darío.
6. El miércoles 4 de noviembre hubo una reunión general. Elvira nombró, delante de todos, a quien había dado el aviso 3, y contó lo que hizo. Terminó con «que no vuelva a pasar».
7. Desde el lunes 9 de noviembre, todo aviso se hace con un formulario de la plataforma. Tiene 14 campos obligatorios. Uno se llama «Responsable del incidente».

**Los avisos de octubre a diciembre de 2026**

| N.º | Quién | Qué fue | Pasó | La persona lo notó | Avisó |
| --- | --- | --- | --- | --- | --- |
| 1 | Administración | Mandó una planilla de cuotas al correo de otro estudiante | lun 5 oct, 16:10 | mar 6 oct, 10:20 | mar 6 oct, 10:32 |
| 2 | Docente | Dejó la computadora en un bar | mié 14 oct, 12:50 | mié 14 oct, 13:10 | mié 14 oct, 13:30 |
| 3 | Inscripciones | Escribió su contraseña en una página falsa | lun 2 nov, 9:05 | lun 2 nov, 9:40 | lun 2 nov, 9:55 |
| 4 | Docente | Compartió la lista de su grupo con un enlace que abre cualquiera | vie 13 nov, 10:00 | vie 13 nov, 11:00 | vie 13 nov, 12:30 |
| 5 | Docente | Perdió el teléfono con el que entra a los sistemas | sáb 21 nov, 11:40 | sáb 21 nov, 12:00 | lun 23 nov, 9:30 |
| 6 | Administración | Abrió un archivo malicioso | jue 3 dic, 9:40 | jue 3 dic, 9:45 | jue 3 dic, 12:45 |

La hora en que lo notó es la que contó cada persona. Después se les preguntó, a solas, a quienes dieron los tres últimos avisos: «¿Qué hiciste en ese rato?».

- **Aviso 4:** «Cerré el enlace enseguida. Como no entro a la plataforma, le pedí a Bruno que completara el formulario, y recién pudo a las 12:30».
- **Aviso 5:** «Los sábados no está Darío, y el formulario no lo puedo abrir. Pensé que no había a quién avisarle hasta el lunes».
- **Aviso 6:** «Me acordé de la reunión. Quise saber bien qué era antes de decir algo. Reinicié la computadora dos veces».

**Antes de calcular**, anotá cuánto creés que se tardaba en avisar antes de la reunión y cuánto después.

Después:

1. Calculá la demora de cada aviso, desde que la persona lo notó. Usá minutos.
2. Escribí la mediana de los tres de antes de la reunión y la de los tres de después. Calculá también el promedio de los tres últimos. ¿Cuál de los dos números los describe mejor?
3. Para cada uno de los avisos 4, 5 y 6, anotá qué demoró a la persona: miedo, traba u otra cosa, con la línea o la respuesta que lo muestra.
4. Elvira quiere escribir: «Los avisos tardan más porque la reunión asustó a la gente». Corregila para que diga solo lo que los datos sostienen.
5. ¿Qué otra explicación hay, y por qué esta tabla no la puede separar de la reunión? ¿Qué mirarías para separarlas?
6. ¿Qué incidentes no están en la tabla? ¿Cambia eso lo que podés decir?

**Si una demora te da más de un día**, contá primero los días completos y después el resto. **Si te da negativa**, cambiaste las columnas de lugar.

Guardá las seis demoras, las medianas y tus respuestas en el campo de la práctica. Recién ahí se abre la solución. Las vas a usar en el paso siguiente.
