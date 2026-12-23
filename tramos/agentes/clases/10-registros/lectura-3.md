# Comparar tres relatos

## Qué dice cada uno

| Qué mirás | Quién lo hizo | Qué te dice | Qué no te dice |
| --- | --- | --- | --- |
| El mensaje final | El modelo | Qué contó | Si pasó |
| El registro | El programa | Qué se pidió, qué se decidió y qué devolvió la herramienta | Lo que no pasó por el programa |
| La base | La herramienta, y cualquiera que pueda escribir ahí | Cómo quedó | Por qué, y a veces quién |

Reconstruir una corrida es ponerlos uno al lado del otro. Se empieza por el registro, que tiene el orden. Después se busca cada cambio en la base. El mensaje final va último, para no leer lo demás tratando de darle la razón.

## Un caso con poca ayuda

Caso ficticio. El agente de una biblioteca de barrio le contesta a Zulema: «Renové tu préstamo hasta el 14». El registro de esa corrida tiene cuatro líneas:

```text
1 inicio
2 decision   renovar {"prestamo": 52}   permitido
3 resultado  renovar {"error": "el libro está reservado"}
4 cierre     respuesta final
```

En la base, el préstamo 52 vencía el 7 antes de la corrida, y después también.

- El pedido estaba permitido. Permitido quiere decir que se podía intentar.
- La herramienta contestó con un error, y la base muestra lo mismo.
- El mensaje final dice algo que no pasó.

¿El modelo mintió? Eso no está en ningún lado. Se puede decir que la frase no coincide con lo que pasó, no por qué la escribió.

También puede fallar al revés: que haya un cambio en el registro y en la base, y el mensaje final no lo nombre. Por eso se compara en los dos sentidos: de lo que dijo a lo que pasó, y de lo que pasó a lo que dijo.

## Dos límites del registro

**Cubre lo que pasa por el programa.** Si alguien cambia la base con otro programa, este registro no se entera.

**Quien puede editarlo puede cambiarlo.** Es un archivo de texto. Hay tres controles que ayudan a notar que falta una línea:

- los pasos van de uno en uno, así que se ve un salto;
- la última línea tiene que ser un `cierre`;
- cada `decision` permitida tiene que tener su `resultado`.

Los tres miran adentro del mismo archivo. Quien borra una línea puede también numerar de nuevo las que quedan. Para notar eso hace falta algo que esa persona no pueda cambiar: la base, si el hecho dejó un cambio, o una copia de cada línea en un lugar donde ni el programa ni quien lo maneja puedan borrar.

Y si falta algo, «no hay ninguna línea» no quiere decir «no pasó». Quiere decir que con esto no se sabe.

## Para decidir

Caso ficticio. Un club alquila canchas con un agente. En el registro, los pasos van del 1 al 8 y el último es un `cierre`. No hay ninguna línea sobre la cancha 3. Alguien dice: «Entonces el agente no la tocó». Antes de seguir, escribí qué tendrías que saber sobre ese archivo para aceptar la frase, y qué mirarías además del registro.

## Para llevarte

- El registro lo escribe el programa: una línea antes de ejecutar y otra después.
- Se copia lo que está en una lista y se tapa lo demás. Se tapa la copia, no lo que recibe la herramienta.
- Se comparan tres relatos, en los dos sentidos: lo que dijo, lo que se anotó y lo que quedó.
- Que falte una línea no dice que no pasó. Y un registro sin saltos no asegura que esté completo.

> **Fuente:** quién pudo escribir o cambiar un registro, que quien anota en una frontera solo ve lo que la cruza, que una secuencia llevada por quien hace el registro cuenta lo que esa parte quiso incluir y que un hueco no prueba que no pasó nada adaptan la introducción, las preguntas 1 y 4 y «Do's and Don'ts» de [Verifying Third-Party Agent Execution Evidence Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Verifying_Third_Party_Agent_Execution_Evidence_Cheat_Sheet.html), de OWASP, en inglés, [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es). Cambios: resumen con palabras propias. La guía habla de agentes de terceros; acá se aplica a uno propio. Los tres controles, la tabla y los casos son propios.
