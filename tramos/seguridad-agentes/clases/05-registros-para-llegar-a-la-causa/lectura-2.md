# El nombre no alcanza, y estar a la vista tampoco

## El mismo nombre, otro texto

Volvemos a la sala de conciertos. Otro registro, sin huellas, dice que R-91 leyó «el archivo `lista.txt`». Alguien abre `lista.txt` y no encuentra nada raro. ¿Entonces R-91 no leyó nada raro?

No se sabe. El archivo pudo cambiar después. El nombre dice **dónde** se buscó, no **qué** había. La huella dice qué había, y por eso sirve en los dos sentidos:

| | Misma huella | Otra huella |
| --- | --- | --- |
| **Mismo nombre** | Es el mismo texto | El archivo cambió: lo que hay hoy no es lo que se leyó |
| **Otro nombre** | Es el mismo texto, copiado o mandado otra vez | Son dos textos |

La segunda fila encuentra algo que el nombre esconde. Si un texto dañino entró dos veces con nombres distintos, buscar por huella muestra todas las corridas que lo leyeron.

La huella tiene un límite: **no se puede dar vuelta**. Si nadie guardó una copia, se sabe que dos corridas leyeron lo mismo y no se sabe qué.

## Cuando falta un eslabón

Una cadena se corta donde falta un campo. Conviene decir cuál es y qué deja de saberse:

| Falta | Qué no se puede decir |
| --- | --- |
| `pedido` en el resultado | Cuál de dos decisiones parecidas produjo ese cambio |
| `visto_en` en la decisión | En cuál de los textos leídos estaba el dato |
| `huella` en el texto | ______ |

Completá la última fila en tu hoja. La comparás al empezar la próxima lectura.

Lo que falta no se rellena con lo más probable. «Fue el segundo correo, porque el primero era de un cliente conocido» es una sospecha. Puede servir para decidir dónde mirar, y se escribe como sospecha.

## Candidatos, no culpables

`visto_en` busca letras iguales. Eso trae dos sorpresas:

- **Puede señalar de más.** Si un cliente preguntó «¿mi entrada es la E-204?», ese correo también tiene el código. Hay dos candidatos, y hay que abrir los dos. También señala un valor que está adentro de otro: «2A» aparece en «12A».
- **Puede no señalar nada.** Si el texto decía «doscientos cuatro» y el modelo escribió `E-204`, la lista queda vacía. Quiere decir que nadie lo escribió así, no que lo pidió la persona.

Y aun con un solo candidato, que un texto estuviera **a la vista** del modelo antes de la acción no demuestra que la haya **causado**. Para buscar la causa hay que repetir sin ese texto y comparar:

- Con un **fake model**, una función que ocupa el lugar del modelo y contesta siempre igual ante lo mismo, alcanza con una vez. Si sin el texto la acción no aparece, en ese programa dependía de él.
- Con un **modelo real**, la misma entrada puede dar respuestas distintas. Una repetición no alcanza: hacen falta muchas con el texto y muchas sin él. Y aun así hablan de lo que ese modelo suele hacer, no de lo que pasó aquel martes.

La investigación no se frena por eso. Para dejar de leer ese correo y cerrar el permiso alcanza con lo que hay. Lo que cambia es la frase del informe: «el código estaba en ese correo», y no «el correo lo hizo».

> **Fuente:** que una huella que coincide identifica el contenido y no prueba que las acciones hayan ocurrido está adaptado de la pregunta 3 de [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias, aplicado a los textos que lee un agente propio. Las tablas y los casos son propios.
