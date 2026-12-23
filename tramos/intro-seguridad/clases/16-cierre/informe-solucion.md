# Referencia: el informe

## Para comprobar cualquier informe

| Pregunta | Si la respuesta es no |
|---|---|
| ¿Dice qué se hizo para comprobar, y no solo «revisé todo»? | Nombrá el control y lo que encontraste |
| ¿Separa lo probado de lo que alguien contó? | Pasá cada «me dijeron» a la segunda parte |
| ¿Lo que no se sabe tiene a quién preguntarle? | Agregá la persona o el lugar |
| ¿El límite es concreto? | «Puede haber errores» no alcanza. Decí qué lugares no recorriste |
| ¿Evita prometer que están todas las amenazas? | Sacá esa frase |
| ¿Dice qué ayuda hubo y cómo se comprobó? | Agregalo, también si fue ninguna |
| ¿Se puede leer entero sin saber qué lugar o qué persona es? | Volvé a las dos preguntas |
| ¿La lista de constancias va con el modelo? | Agregala: sin ella, los códigos no se pueden seguir |
| ¿Dice cómo lo validaste y qué quedó en «todavía no»? | Agregá con qué lo hiciste, qué cambió y qué falta |

## El ejemplo completo: Cordel Azul

**Caso ficticio.** Este informe supone que lo hizo una sola persona.

> **1. Qué comprobé y cómo.** Comparé los 12 flujos con R1 a R15: todas las constancias están en el diagrama, en la lista, en el árbol o en las preguntas. Cada una de las nueve filas nombra un dato que pasa por su lugar. Subí los estados del árbol dos veces, en días distintos. En la primera había dejado la rama 2 como posible: 2.2 no consta, así que la rama tampoco.
>
> **2. Qué me contaron y nadie probó.** Que Consulta y Carga usan TLS (R15). R7, R8, R9, R12 y R13 dicen que se probaron o se usaron. No vi las pruebas.
>
> **3. Qué no se sabe.** Qué hacen las empleadas sin el código (R11): se lo preguntaría a las dos por separado. Si cambia la contraseña de «envíos» (R3): a la empresa. Quién puede escribir en la lista sin los programas: a la técnica. La primera respuesta puede cambiar qué va primero.
>
> **4. Qué no demuestra.** No recorrí Tampering ni Denial of service en F1 a F5, ni las preguntas propias de P4 y D2. El árbol mira a alguien de afuera, no a quien trabaja ahí. Las pruebas de M1 a M6 están escritas y no hechas. El modelo no dice que haya faltado un paquete ni que ya estén todas las amenazas.
>
> **5. Qué ayuda usé.** Ninguna persona ni asistente. Usé el sistema preparado. Después de ver la referencia agregué la fila 9: no había notado que la hoja también ayuda.
>
> **Validación:** la hice con la lista corta, un día después. Corregí la rama 2. No quedó ninguna casilla vacía. Como es el sistema preparado, me falta hacer el proyecto con uno mío.

**El hilo, para comprobar la decisión.** M1 → hoja 1.1.1 → filas 5 y 2 → F8 → R9 y R10. Hacia adelante también cierra: R10 dice que la hoja está a la vista, F8 dice qué lleva, la fila 5 dice qué se pierde, la 2, para qué serviría, y M1 la guarda sin sacarla.

**Si este sistema existiera,** no saldría así. La fila 5 y la rama 1 cuentan una falla abierta. Primero se le avisa a la dueña y se guarda la hoja. Después habría que cambiar el rubro: una papelería que entrega paquetes con un código de seis cifras puede ser la única del barrio.

## Una observación que sirve aunque sea tuya

*M4.* Avisa por correo que se retiró el paquete. Si alguien ya lee el correo de esa persona (1.1.2), el aviso puede no llegar a verse. *Hay que corregir:* dejar escrito ese límite al lado de M4, para no contarlo como una segunda defensa de esa hoja.

Dice dónde, qué, por qué y qué pide. «Mejorar los controles» no dice nada de eso.
