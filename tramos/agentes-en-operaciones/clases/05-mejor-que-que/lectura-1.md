# El 90 % que no encuentra nada

## Con qué se compara

Un **agente** es un programa donde un modelo de lenguaje elige los pasos: pide leer algo, mira qué volvió y con eso decide qué pedir después. En esta clase ayuda a una persona a decidir, ante cada alerta de seguridad, si la **cierra** o la **escala**, es decir, si la pasa a una investigación más larga.

«El agente acertó 9 de cada 10» no dice si ayuda. Falta con qué compararlo. Eso es la **línea de base** (*baseline*): el resultado de las otras formas de hacer lo mismo. Conviene tener por lo menos tres:

- **no hacer nada**, que acá es cerrar todo;
- **algo simple**, como una regla fija;
- **lo que se hace hoy**, que suele ser una persona sola.

La comparación vale si todas deciden **las mismas alertas** y se corrigen contra **la misma respuesta**, averiguada aparte. Si el agente vio las de noviembre y la persona las de octubre, la diferencia puede venir del mes.

## Un caso resuelto

Caso ficticio. Un astillero de botes de madera tiene 50 alertas. Después de investigarlas todas, se sabe que 5 eran un problema. Una regla fija escala las que suman más puntos.

| | Aciertos | Perdidos | Encontrados | De más |
| --- | --- | --- | --- | --- |
| Cerrar todo | 45 de 50, el 90 % | 5 | 0 | 0 |
| Regla fija | 41 de 50, el 82 % | 1 | 4 | 8 |

- **Perdido:** había un problema y se cerró.
- **Encontrado:** había un problema y se escaló.
- **De más:** no había nada y se escaló igual.
- **Acierto:** un problema escalado, o una alerta sin problema cerrada. En la regla, 4 + 37 = 41.

Cerrar todo tiene más aciertos y no sirve para nada. Gana porque casi todas las alertas son inofensivas: acierta las 45 sin mirar ninguna. **Cuando los problemas son pocos, contar aciertos premia a quien no los busca.**

Por eso se cuentan aparte los dos errores. No valen lo mismo: uno de más gasta minutos, y uno perdido puede quedar meses adentro. Y hay una cuenta que siempre tiene que cerrar: perdidos más encontrados da el total de problemas.

## Qué clase de problema

Los perdidos tampoco son todos iguales. Si el astillero pierde un aviso de la impresora, no es lo mismo que perder un cambio en la cuenta donde cobra. Un total de «1 perdido» no dice cuál. Se cuenta **por tipo de alerta**.

## El criterio, antes de mirar

Con cuatro formas y tres números para cada una, siempre se puede encontrar una cuenta donde gane la que ya nos gustaba. Se evita escribiendo antes tres renglones:

1. cuántos perdidos se aceptan, como mucho;
2. de qué tipo no se acepta ninguno;
3. cuántas escaladas de más se pueden atender.

El astillero escribió: «hasta 1 perdido, ninguno de pagos y hasta 10 de más». La regla fija cumple los números, y falta mirar de qué tipo fue el que perdió. Otro lugar puede escribir otros números y tener razón. Lo que no vale es cambiarlos después de ver quién ganó.

Antes del chequeo, tapá la tabla y calculá cuántos aciertos tendría cerrar todo si hubiera 2 problemas en 50.

> **Fuente:** que las formas se comparen con las mismas alertas, y que se separe qué parte de los ataques se escaló, se apoya en el §4 de [Benchmarking LLM Agents for SOC Alert Triage](https://arxiv.org/abs/2612.08243), de Tsegai y Gao, [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.es). Cambios: traducción y resumen. El caso, las cuentas y el criterio de tres renglones son propios.
