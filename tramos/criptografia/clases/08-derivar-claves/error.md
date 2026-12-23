# La guía para quien siga

Caso ficticio. La persona que armó las claves del tren deja esta guía a quien sigue. El programa deriva con HKDF una clave por planilla, desde un secreto de 32 bytes al azar que está solo en la oficina. El salt es uno para todo, y el info lleva el nombre de la planilla. La guía está ordenada y suena segura. **Tres de las nueve afirmaciones están equivocadas.**

Para cada afirmación, decidí si es correcta. Para cada una que marques como equivocada, escribí **la evidencia que la refuta** y **la prueba mínima** que lo muestra. Puede ser un comando del laboratorio o una cuenta en papel, con lo que esperás que dé. Para las correctas, escribí qué las sostiene.

> **Guía de las claves del tren**
>
> 1. Las dos claves salen del mismo secreto, y aun así el taller, que tiene solo la de la caldera, no puede calcular la de pasajeros.
> 2. El salt está escrito en el programa, a la vista de cualquiera. No hace falta esconderlo ni generar uno distinto para cada planilla.
> 3. Si se filtra la clave de la caldera, la derivamos otra vez y volvemos a cifrar la planilla con la clave nueva que nos dé HKDF.
> 4. Para sumar la planilla de boletería no hay que guardar otra clave: alcanza con un info que no use ninguna otra planilla.
> 5. Si alguien se lleva el secreto, hay que dar por expuestas todas las planillas, incluso las que sumemos después con ese mismo secreto.
> 6. El año que viene cambiamos el secreto por una frase que recordemos todos: HKDF la vuelve una clave de 32 bytes, imposible de adivinar.
> 7. Si por error dos planillas quedaran con el mismo info, el programa seguiría cifrando y abriendo las dos sin mostrar ningún mensaje.
> 8. Probamos que cada planilla abre con su clave, y las dos abrieron: eso muestra que las claves están separadas.
> 9. Las claves derivadas no se guardan en la oficina. Mientras estén el secreto, el salt y los info, se vuelven a calcular cuando hacen falta.

Quien reciba la guía la va a seguir al pie de la letra: lo que no corrijas, lo va a hacer.
