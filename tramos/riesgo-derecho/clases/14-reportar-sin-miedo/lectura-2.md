# Del juicio a la condición

## Para qué se escribe el informe

Después de un incidente conviene escribir qué pasó. En los equipos que mantienen sistemas, ese texto se llama *postmortem*. El libro de Google sobre ese trabajo le pone tres metas: que el hecho quede documentado, que se entiendan sus causas y que se hagan cambios para que no se repita o haga menos daño. También dice que escribirlo no es un castigo, y que a las personas no se las «arregla»: se arreglan los sistemas y los procesos con los que trabajan.

Un informe que busca un culpable falla en las tres. Si la causa es «Julia es distraída», no hay nada que cambiar, salvo a Julia. Y quien lo lee aprende que no conviene contar.

## Tres clases de frases

- **Hecho:** tiene una hora, un registro o alguien que lo vio.
- **Juicio:** opina sobre la persona o le adivina la intención. «Sin pensar», «recién», «se dignó», «confesó».
- **Condición:** algo del lugar, del programa o de la regla que hizo fácil el error, o lo agrandó, y que **se puede cambiar**.

Reescribir es conservar los hechos, sacar los juicios y salir a buscar las condiciones, que casi nunca están en el primer informe.

## Un caso para completar

Caso ficticio. Una cooperativa reparte verdura a domicilio. El informe dice:

> «Por distraída, Julia mandó los precios de costo a los 340 clientes. Ni miró a quién le escribía. Recién lo contó una hora después.»

Alguien le preguntó a Julia y miró el programa. Al escribir «clie», el programa ofrece dos listas, una debajo de la otra: «Clientes» y «Clientes internos». Julia eligió la primera creyendo que era la segunda. Pasó esa hora buscando cómo anular el envío, porque nadie le había dicho que no se puede.

| En el informe | Qué es | En el nuevo |
| --- | --- | --- |
| «Por distraída» | Juicio | Sale |
| «mandó los precios de costo a los 340 clientes» | Hecho | «Una persona de Reparto mandó los precios de costo a los 340 clientes» |
| «Ni miró a quién le escribía» | Juicio: nadie lo vio, y ella cuenta otra cosa | Entra la condición: «Las dos listas tienen casi el mismo nombre y aparecen juntas» |
| «Recién lo contó una hora después» | Un hecho con un juicio pegado | ___ |

Completá la última fila: qué parte se queda, qué palabra sale y qué condición aparece. Lo vas a contestar en el chequeo.

## Dos cuidados

**No se pierde ningún hecho, tampoco los incómodos.** Que se mandaron los precios, que fueron 340 y que pasó una hora se tiene que poder leer. Un informe amable que esconde la hora no sirve. Antes de reescribir, numerá los hechos; al terminar, buscalos uno por uno.

**El nombre casi nunca hace falta.** Para entender qué falló alcanza con la tarea: «una persona de Reparto». En un equipo chico, quizás todos sepan quién fue. Igual cambia algo: el informe deja de tratar sobre ella. En las acciones sí van nombres, porque ahí dicen quién se ocupa.

## Una acción que se pueda comprobar

«Tener más cuidado» no se puede comprobar, y depende de que nadie esté cansado. Una acción dice **qué cambia, quién lo hace, para qué fecha y cómo se ve que quedó hecho**. Una prueba rápida: si el lunes alguien trabaja apurado, ¿el cambio ayuda igual?

- «Julia va a revisar dos veces»: no ayuda si se olvida.
- «Omar cambia el nombre de la lista interna por “Equipo: precios de costo”, antes del viernes»: ayuda aunque nadie se acuerde.

> **Fuente:** las metas del informe y la idea de arreglar sistemas en lugar de personas están resumidas de [Postmortem Culture: Learning from Failure](https://sre.google/sre-book/postmortem-culture/), de John Lunney y Sue Lueder, Google, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es) (solo enlace). Las tres clases de frases, el caso y la prueba rápida son propios.
