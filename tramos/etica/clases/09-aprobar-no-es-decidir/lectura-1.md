# Qué le hace falta a quien revisa

Una aprobación muestra que alguien tocó un botón. Para saber si esa persona **podía frenar un error**, hay que mirar otra cosa: con qué contaba cuando lo tocó.

En esta clase, un **agente** es un programa que decide pasos y propone o hace cambios en un sistema. Una persona que revisa puede frenarlo si tiene tres cosas:

| Condición | Se cumple si… |
|---|---|
| **Información** | Antes de contestar, ve el dato que permite notar el error |
| **Tiempo** | Tiene lo que lleva mirar ese dato y decidir |
| **Poder** | Puede decir que no, y entonces la acción no se hace |

Si falta una, llamamos **firma** a esa aprobación (en inglés, *rubber stamp*): el nombre de la persona queda en el registro, pero esa aprobación no muestra que pudiera notar el error y frenarlo.

Dos cuidados:

- **Que haya salido bien no prueba que alguien haya revisado.** Pudo acertar el agente.
- **Tener las tres no asegura que el error se note.** Las personas tendemos a confiar de más en lo que propone un sistema automático. Eso se llama **sesgo de automatización** (*automation bias*). Las tres condiciones dicen que se *podía* frenar, no que se iba a frenar.

Es un criterio armado para la clase con ideas de varias fuentes. No es la ley de ningún país, y nada de esto es asesoramiento legal.

## Un caso resuelto

Caso ficticio. Un teatro usa un agente que propone devolver el dinero de una entrada. Omar aprueba o rechaza. Esto es todo lo que se sabe:

1. El sábado aprobó 60 devoluciones en una hora.
2. Revisar bien una lleva dos minutos.
3. La pantalla muestra el nombre y el monto. No muestra si esa persona ya entró a la sala, que es lo que decide si corresponde devolver. Omar no tiene dónde verlo.
4. «Rechazar» funciona siempre, y entonces el dinero no sale.

**La cuenta del tiempo.** Son tres divisiones o multiplicaciones cortas:

- *Cuánto tuvo para cada una, en promedio:* 60 minutos ÷ 60 devoluciones = **1 minuto**.
- *Cuánto haría falta para todas:* 60 devoluciones × 2 minutos = 120 minutos = **2 horas**.
- *Cuántas revisiones completas entran:* 60 minutos ÷ 2 minutos = **30**.

**Las tres condiciones:**

- **Información: no.** Falta si la persona entró a la sala.
- **Tiempo: no alcanza para todas.** Entran 30 revisiones y aprobó 60. Cuidado con el promedio: no dice cuánto tuvo una devolución en particular. Para eso hay que mirar cuánto estuvo abierta *esa*. Pasa con cualquier promedio: si en cinco turnos se revisaron 100 pedidos, eso no prueba que el martes se revisaron 20. Para afirmarlo hay que mirar el martes.
- **Poder: sí.** Puede rechazar, y el rechazo vale.

Es una firma. Ahora la prueba que importa: **¿alcanza con arreglar una sola cosa?** Si le dan dos horas, Omar mira con calma un nombre y un monto. Sigue sin ver lo que delata el error. Si solo le muestran quién entró, puede notarlo en las que llegue a mirar, y no llega a todas. Hacen falta los dos arreglos.

> **Fuente:** las condiciones reúnen ideas de dos textos. Entender lo que hace el sistema, saber que se tiende a confiar de más y poder descartar o frenar: artículo 14, apartado 4, del [Reglamento (UE) 2024/1689](https://www.boe.es/buscar/doc.php?id=DOUE-L-2024-81079), BOE; el artículo 26, apartado 2, pide además que quien supervisa tenga competencia, formación y autoridad. Operadores que no tenían información o autoridad suficientes para corregir una falla: página 51 de [Moral Crumple Zones](https://estsjournal.org/index.php/ests/article/view/260), de Madeleine Clare Elish, en inglés, [CC BY-NC-ND 4.0](https://creativecommons.org/licenses/by-nc-nd/4.0/deed.es): solo enlace. El artículo 14 no nombra el tiempo: esa condición, la tabla y el caso son propios.
